/*
 * fractal.c — escape-time sampler for the Mandelbrot set and for Julia sets.
 *
 * For every sub-sample it computes three scalars:
 *   nu   smooth iteration count, continuous across iteration bands (negative = interior)
 *   de   exterior distance estimate, in pixels of the raster being rendered
 *   arg  argument of the orbit at the escape iteration (binary-decomposition angle)
 * and shades them into linear RGB. Every shading term is written in pixel units
 * or as a periodic function of nu, so that two rasters related by the
 * self-similarity of the set shade identically. That is what lets the hero loop.
 *
 * Build:  cc -O3 -shared -fPIC -o libfractal.dylib fractal.c   (driven by render.py)
 */
#include <math.h>
#include <stdint.h>

#define BAIL 256.0
#define LN_BAIL 5.545177444479562
#define LN2 0.6931471805599453
#define TAU 6.283185307179586

typedef struct {
    /* geometry: c = c0 + u * (dx - i*dy), dx/dy in pixels from the anchor (ox, oy) */
    double c0re, c0im;
    double ure, uim;
    double ox, oy;
    int w, h, ss, maxiter;
    int julia;            /* 0 = Mandelbrot (c varies), 1 = Julia (z0 varies, c fixed) */
    double jre, jim;
    /* shading */
    double period;        /* palette period in iterations */
    double phase;         /* palette phase in [0,1) */
    double ambient;       /* strength of the palette wash away from the set */
    double glow_px;       /* e-folding distance of the boundary glow, pixels */
    double glow_gain;
    double halo_px;       /* wider, fainter second glow */
    double halo_gain;
    double line_q;        /* equipotential lines every line_q iterations (0 = off) */
    double line_px;       /* half-width of those lines, pixels */
    double line_gain;
    int rays;             /* ray lines per iteration band (0 = off) */
    double ray_px;
    double ray_gain;
    double interior[3];   /* linear RGB inside the set */
    double exposure;      /* final gain before tone mapping */
    double fade_px;       /* lines fade out where the estimate says the set is closer than this */
} view_t;

static inline double smoothstep(double a, double b, double x) {
    double t = (x - a) / (b - a);
    if (t < 0) t = 0; else if (t > 1) t = 1;
    return t * t * (3 - 2 * t);
}

/* periodic lookup into a palette of n linear-RGB entries */
static inline void pal(const float *lut, int n, double t, double *rgb) {
    t -= floor(t);
    double f = t * n;
    int i = (int)f;
    double a = f - i;
    int j = (i + 1) % n;
    i %= n;
    rgb[0] = lut[3 * i] * (1 - a) + lut[3 * j] * a;
    rgb[1] = lut[3 * i + 1] * (1 - a) + lut[3 * j + 1] * a;
    rgb[2] = lut[3 * i + 2] * (1 - a) + lut[3 * j + 2] * a;
}

/* one sample: returns 1 if it escaped */
static inline int orbit(const view_t *v, double cre, double cim, double *nu, double *de, double *ang, double *lnz) {
    double zr, zi, dr, di, kr, ki;
    if (v->julia) { zr = cre; zi = cim; kr = v->jre; ki = v->jim; dr = 1; di = 0; }
    else { zr = 0; zi = 0; kr = cre; ki = cim; dr = 0; di = 0; }
    const double b2 = BAIL * BAIL;
    for (int n = 0; n < v->maxiter; n++) {
        double r2 = zr * zr + zi * zi;
        if (r2 > b2) {
            double lz = 0.5 * log(r2);
            *lnz = lz;
            *nu = n - log2(lz / LN_BAIL);
            double dmag = sqrt(dr * dr + di * di);
            *de = dmag > 0 ? 2.0 * sqrt(r2) * lz / dmag : 1e30;
            *ang = atan2(zi, zr);
            return 1;
        }
        /* derivative first (uses the old z) */
        double ndr = 2 * (zr * dr - zi * di) + (v->julia ? 0.0 : 1.0);
        double ndi = 2 * (zr * di + zi * dr);
        dr = ndr; di = ndi;
        double nzr = zr * zr - zi * zi + kr;
        zi = 2 * zr * zi + ki;
        zr = nzr;
    }
    return 0;
}

/* raw planes for analysis (one sample per pixel centre) */
void sample_planes(const view_t *v, float *nu_out, float *de_out) {
    double upx = sqrt(v->ure * v->ure + v->uim * v->uim);
    for (int y = 0; y < v->h; y++) for (int x = 0; x < v->w; x++) {
        double dx = x + 0.5 - v->ox, dy = y + 0.5 - v->oy;
        double cre = v->c0re + v->ure * dx + v->uim * dy;
        double cim = v->c0im + v->uim * dx - v->ure * dy;
        double nu, de, ang, lnz;
        if (orbit(v, cre, cim, &nu, &de, &ang, &lnz)) { nu_out[y * v->w + x] = (float)nu; de_out[y * v->w + x] = (float)(de / upx); }
        else { nu_out[y * v->w + x] = -1.0f; de_out[y * v->w + x] = 0.0f; }
    }
}

/* shade rows [y0, y1) into out (w*h*3 floats, linear RGB) */
void shade_rows(const view_t *v, const float *lut, int nlut, const float *lut2, int y0, int y1, float *out) {
    double upx = sqrt(v->ure * v->ure + v->uim * v->uim);
    int ss = v->ss < 1 ? 1 : v->ss;
    double inv = 1.0 / (ss * ss);
    for (int y = y0; y < y1; y++) for (int x = 0; x < v->w; x++) {
        double acc[3] = {0, 0, 0};
        for (int sy = 0; sy < ss; sy++) for (int sx = 0; sx < ss; sx++) {
            double dx = x + (sx + 0.5) / ss - v->ox, dy = y + (sy + 0.5) / ss - v->oy;
            double cre = v->c0re + v->ure * dx + v->uim * dy;
            double cim = v->c0im + v->uim * dx - v->ure * dy;
            double nu, de, ang, lnz;
            if (!orbit(v, cre, cim, &nu, &de, &ang, &lnz)) {
                acc[0] += v->interior[0]; acc[1] += v->interior[1]; acc[2] += v->interior[2];
                continue;
            }
            double dpx = de / upx;                 /* distance to the set, pixels */
            double base[3], hot[3];
            pal(lut, nlut, nu / v->period + v->phase, base);
            pal(lut2, nlut, nu / v->period + v->phase, hot);
            double glow = v->glow_gain * exp(-dpx / v->glow_px) + v->halo_gain * exp(-dpx / v->halo_px);
            double keep = v->fade_px > 0 ? smoothstep(0.25 * v->fade_px, v->fade_px, dpx) : 1.0;
            double line = 0;
            if (v->line_q > 0) {
                double t = nu / v->line_q;
                double dn = fabs(t - floor(t + 0.5)) * v->line_q;   /* iterations to nearest line */
                double dist = dn * dpx * LN2 * 0.5;                  /* pixels to nearest line */
                line = v->line_gain * (1.0 - smoothstep(v->line_px - 0.5, v->line_px + 0.5, dist)) * keep;
            }
            double ray = 0;
            if (v->rays > 0) {
                double t = ang / TAU * v->rays;
                double da = fabs(t - floor(t + 0.5)) * TAU / v->rays;   /* radians to nearest ray */
                double dist = da * dpx / (2.0 * lnz);                    /* pixels to nearest ray */
                ray = v->ray_gain * (1.0 - smoothstep(v->ray_px - 0.5, v->ray_px + 0.5, dist)) * keep;
            }
            double s = v->ambient + line + ray;
            acc[0] += base[0] * s + hot[0] * glow;
            acc[1] += base[1] * s + hot[1] * glow;
            acc[2] += base[2] * s + hot[2] * glow;
        }
        float *o = out + 3 * (y * v->w + x);
        for (int k = 0; k < 3; k++) {
            double c = acc[k] * inv * v->exposure;
            o[k] = (float)(1.0 - exp(-c));          /* soft shoulder, keeps hue in the highlights */
        }
    }
}

/* linear float RGB -> sRGB bytes, with an optional alpha plane (0..1 floats) appended as a 4th channel */
void encode_srgb8(const float *lin, const float *alpha, int n, uint8_t *out) {
    int ch = alpha ? 4 : 3;
    for (int i = 0; i < n; i++) {
        for (int k = 0; k < 3; k++) {
            double c = lin[3 * i + k];
            if (c < 0) c = 0; else if (c > 1) c = 1;
            double s = c <= 0.0031308 ? 12.92 * c : 1.055 * pow(c, 1.0 / 2.4) - 0.055;
            out[ch * i + k] = (uint8_t)(s * 255.0 + 0.5);
        }
        if (alpha) {
            double a = alpha[i];
            if (a < 0) a = 0; else if (a > 1) a = 1;
            out[4 * i + 3] = (uint8_t)(a * 255.0 + 0.5);
        }
    }
}
