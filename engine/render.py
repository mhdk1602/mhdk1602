"""Raster renders for the profile: the hero zoom layers and the per-repo Julia sigils.

Runs on a workstation, not in CI. Needs a C compiler and Pillow.

    python3 engine/render.py hero      # writes engine/cache/hero-layer-*.webp + hero.json
    python3 engine/render.py sigils    # writes engine/cache/sigil-<repo>.webp + sigils.json
    python3 engine/render.py check     # numeric seam test for the hero loop
"""
from __future__ import annotations

import cmath
import ctypes as C
import hashlib
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / 'cache'
LIB = None


class View(C.Structure):
    _fields_ = [
        ('c0re', C.c_double), ('c0im', C.c_double),
        ('ure', C.c_double), ('uim', C.c_double),
        ('ox', C.c_double), ('oy', C.c_double),
        ('w', C.c_int), ('h', C.c_int), ('ss', C.c_int), ('maxiter', C.c_int),
        ('julia', C.c_int), ('jre', C.c_double), ('jim', C.c_double),
        ('period', C.c_double), ('phase', C.c_double), ('ambient', C.c_double),
        ('glow_px', C.c_double), ('glow_gain', C.c_double),
        ('halo_px', C.c_double), ('halo_gain', C.c_double),
        ('line_q', C.c_double), ('line_px', C.c_double), ('line_gain', C.c_double),
        ('rays', C.c_int), ('ray_px', C.c_double), ('ray_gain', C.c_double),
        ('interior', C.c_double * 3), ('exposure', C.c_double), ('fade_px', C.c_double),
    ]


def lib():
    """Compile fractal.c on first use and load it."""
    global LIB
    if LIB is not None:
        return LIB
    CACHE.mkdir(exist_ok=True)
    src = HERE / 'fractal.c'
    out = CACHE / ('libfractal.dylib' if sys.platform == 'darwin' else 'libfractal.so')
    if not out.exists() or out.stat().st_mtime < src.stat().st_mtime:
        subprocess.run(['cc', '-O3', '-shared', '-fPIC', '-o', str(out), str(src), '-lm'], check=True)
    LIB = C.CDLL(str(out))
    LIB.shade_rows.argtypes = [C.POINTER(View), C.POINTER(C.c_float), C.c_int, C.POINTER(C.c_float), C.c_int, C.c_int, C.POINTER(C.c_float)]
    LIB.sample_planes.argtypes = [C.POINTER(View), C.POINTER(C.c_float), C.POINTER(C.c_float)]
    LIB.encode_srgb8.argtypes = [C.POINTER(C.c_float), C.POINTER(C.c_float), C.c_int, C.POINTER(C.c_uint8)]
    return LIB


def srgb_to_linear(v: float) -> float:
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def hex_linear(h: str) -> tuple[float, float, float]:
    h = h.lstrip('#')
    return tuple(srgb_to_linear(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))


def palette(stops: list[tuple[float, str, float]], n: int = 1024):
    """Cyclic palette. stops = [(position 0..1, '#rrggbb', gain)], interpolated in linear light."""
    pts = sorted(stops)
    pts = pts + [(pts[0][0] + 1.0, pts[0][1], pts[0][2])]
    arr = (C.c_float * (3 * n))()
    for i in range(n):
        t = i / n
        if t < pts[0][0]:
            t += 1.0
        for (p0, c0, g0), (p1, c1, g1) in zip(pts, pts[1:]):
            if p0 <= t <= p1:
                a = 0.0 if p1 == p0 else (t - p0) / (p1 - p0)
                a = a * a * (3 - 2 * a)
                l0, l1 = hex_linear(c0), hex_linear(c1)
                for k in range(3):
                    arr[3 * i + k] = (l0[k] * g0) * (1 - a) + (l1[k] * g1) * a
                break
    return arr


def make_view(c0: complex, u: complex, anchor: tuple[float, float], size: tuple[int, int], look: dict, ss: int = 2,
              maxiter: int = 600, julia: complex | None = None) -> View:
    v = View()
    v.c0re, v.c0im = c0.real, c0.imag
    v.ure, v.uim = u.real, u.imag
    v.ox, v.oy = anchor
    v.w, v.h = size
    v.ss, v.maxiter = ss, maxiter
    if julia is not None:
        v.julia, v.jre, v.jim = 1, julia.real, julia.imag
    for key in ('period', 'phase', 'ambient', 'glow_px', 'glow_gain', 'halo_px', 'halo_gain', 'line_q', 'line_px',
                'line_gain', 'rays', 'ray_px', 'ray_gain', 'exposure', 'fade_px'):
        setattr(v, key, look.get(key, 0))
    v.interior = (C.c_double * 3)(*look.get('interior', (0.0, 0.0, 0.0)))
    return v


def shade(v: View, lut, lut2, threads: int | None = None):
    """Returns a ctypes float array of w*h*3 linear RGB values."""
    L = lib()
    n = len(lut) // 3
    out = (C.c_float * (v.w * v.h * 3))()
    threads = threads or max(1, (os.cpu_count() or 4) - 1)
    bands = [(v.h * i // threads, v.h * (i + 1) // threads) for i in range(threads)]
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(lambda b: L.shade_rows(C.byref(v), lut, n, lut2, b[0], b[1], out), bands))
    return out


def to_image(lin, w: int, h: int, alpha=None):
    from PIL import Image
    ch = 4 if alpha is not None else 3
    buf = (C.c_uint8 * (w * h * ch))()
    lib().encode_srgb8(lin, alpha, w * h, buf)
    return Image.frombuffer('RGBA' if ch == 4 else 'RGB', (w, h), bytes(buf), 'raw', 'RGBA' if ch == 4 else 'RGB', 0, 1)


def feather(w: int, h: int, px: float):
    """Alpha plane that ramps from 0 at the raster edge to 1 at `px` pixels inside it."""
    arr = (C.c_float * (w * h))()
    row = [min(1.0, (min(x, w - 1 - x) + 0.5) / px) for x in range(w)]
    for y in range(h):
        ey = min(1.0, (min(y, h - 1 - y) + 0.5) / px)
        base = y * w
        for x in range(w):
            a = row[x] if row[x] < ey else ey
            arr[base + x] = a * a * (3 - 2 * a)
    return arr


def planes(v: View):
    L = lib()
    nu = (C.c_float * (v.w * v.h))()
    de = (C.c_float * (v.w * v.h))()
    L.sample_planes(C.byref(v), nu, de)
    return nu, de


# ----------------------------------------------------------------------------------------------
# Hero: an endless zoom into the Mandelbrot set at the Misiurewicz point M(4,1)
# ----------------------------------------------------------------------------------------------
# The critical orbit of c0 lands on a repelling fixed point after four steps. Tan Lei (1990) showed
# that the Mandelbrot set is asymptotically self-similar about such a point under multiplication by
# the multiplier lambda of the cycle. Here lambda^3 is a magnification of 2.3438 with a residual
# turn of 1.34 degrees, so a zoom by that factor returns the same picture and the loop closes.

def misiurewicz(seed: complex, k: int, n: int) -> tuple[complex, complex]:
    """Newton iteration on f^(k+n)(0) = f^k(0). Returns (c0, multiplier of the cycle)."""
    c = seed
    for _ in range(100):
        z = d = 0j
        zk = dk = 0j
        for j in range(1, k + n + 1):
            d = 2 * z * d + 1
            z = z * z + c
            if j == k:
                zk, dk = z, d
        step = (z - zk) / (d - dk)
        c -= step
        if abs(step) < 1e-17:
            break
    z, lam = 0j, 1 + 0j
    for j in range(1, k + n):
        z = z * z + c
        if j >= k:
            lam *= 2 * z
    return c, lam


HERO = dict(
    seed=complex(-0.1011, 0.9563), preperiod=4, period=1, power=3,   # self-similarity used: lambda^3
    frame=(1280, 480),        # SVG user units
    anchor=(905, 250),        # zoom centre inside the frame
    density=1.25,             # raster pixels per user unit
    upx=2.0e-7,               # plane units per user unit, before the deepening below
    deep_loops=8,             # start this many loops further in, where the self-similarity error is negligible
    layers=3,                 # distinct rasters per loop
    depth=6,                  # loops of nesting drawn
    feather=44,               # user units of alpha ramp at each raster edge
    maxiter=600, ss=3,
)
HERO_LOOK = dict(
    ambient=0.012, exposure=1.5, fade_px=2.5, cycles=1,
    glow_px=0.45, glow_gain=1.5, halo_px=2.6, halo_gain=0.22,
    lines=12, line_px=0.5, line_gain=0.62, rays=4, ray_px=0.5, ray_gain=0.62,
)
HERO_LINES = [(0.00, '#62e6ff', 1.0), (0.34, '#7c5cff', 1.15), (0.67, '#f471b5', 1.0)]
HERO_HOT = [(0.00, '#c8f6ff', 1.0), (0.34, '#b9a6ff', 1.0), (0.67, '#ffb3d9', 1.0)]


def hero_constants():
    c0, lam = misiurewicz(HERO['seed'], HERO['preperiod'], HERO['period'])
    big = lam ** HERO['power']                      # Lambda: one loop of the zoom
    shift = HERO['power'] * HERO['period']          # iterations gained per loop
    root = cmath.exp(cmath.log(big) / HERO['layers'])   # principal root: one layer step
    return c0, lam, big, shift, root


def hero_view(scale: complex, density: float | None = None, ss: int | None = None, size=None, anchor=None, look=None) -> View:
    """View whose plane step per user unit is HERO['upx'] / scale."""
    c0, lam, big, shift, root = hero_constants()
    d = density or HERO['density']
    fw, fh = size or HERO['frame']
    ax, ay = anchor or HERO['anchor']
    look = dict(look or HERO_LOOK)
    look['period'] = shift / look.pop('cycles', 1)
    look['line_q'] = shift / look.pop('lines') if look.get('lines') else 0
    # pixel-space widths are defined at density 1.0 and scale with the raster density
    for key in ('glow_px', 'halo_px', 'line_px', 'ray_px', 'fade_px'):
        look[key] = look.get(key, 0) * d
    u = HERO['upx'] / big ** HERO['deep_loops'] / scale / d
    return make_view(c0, u, (ax * d, ay * d), (round(fw * d), round(fh * d)), look, ss=ss or HERO['ss'], maxiter=HERO['maxiter'])


def hero_layers(look=None):
    """The distinct rasters of one loop, as RGBA images with a feathered edge."""
    c0, lam, big, shift, root = hero_constants()
    lut, lut2 = palette(HERO_LINES), palette(HERO_HOT)
    d = HERO['density']
    w, h = round(HERO['frame'][0] * d), round(HERO['frame'][1] * d)
    alpha = feather(w, h, HERO['feather'] * d)
    return [to_image(shade(hero_view(root ** j, look=look), lut, lut2), w, h, alpha) for j in range(HERO['layers'])]


def hero_meta():
    c0, lam, big, shift, root = hero_constants()
    d = HERO['density']
    return dict(
        c0=[c0.real, c0.imag], multiplier=[lam.real, lam.imag], power=HERO['power'],
        loop_scale=abs(big), loop_turn_deg=-math.degrees(cmath.phase(big)),   # SVG rotation over one loop
        layers=HERO['layers'], depth=HERO['depth'], frame=list(HERO['frame']), anchor=list(HERO['anchor']),
        raster=[round(HERO['frame'][0] * d), round(HERO['frame'][1] * d)], iteration_shift=shift,
    )


def render_hero(quality: int = 62):
    CACHE.mkdir(exist_ok=True)
    meta = hero_meta()
    meta['files'] = []
    for j, im in enumerate(hero_layers()):
        path = CACHE / f'hero-L{j}.webp'
        # sharp YUV keeps thin coloured lines saturated through chroma subsampling
        im.save(path, 'WEBP', quality=quality, method=6, alpha_quality=90, use_sharp_yuv=True)
        meta['files'].append(path.name)
        print(f'layer {j}: {path.name} {path.stat().st_size / 1024:.0f} KB')
    (CACHE / 'hero.json').write_text(json.dumps(meta, indent=2))
    print(json.dumps({k: meta[k] for k in ('c0', 'loop_scale', 'loop_turn_deg', 'iteration_shift')}))
    return meta


def compose_hero(t: float, out_density: float = 1.0, rasters=None):
    """Software version of what the SVG does at loop phase t. Used by the seam test."""
    from PIL import Image
    meta = hero_meta()
    fw, fh = meta['frame']
    ax, ay = meta['anchor']
    K, D = meta['layers'], meta['depth']
    S, turn = meta['loop_scale'], meta['loop_turn_deg']
    d = meta['raster'][0] / fw
    q = out_density
    if rasters is None:
        files = json.loads((CACHE / 'hero.json').read_text())['files']
        rasters = [Image.open(CACHE / f).convert('RGBA') for f in files]
    canvas = Image.new('RGBA', (round(fw * q), round(fh * q)), (4, 6, 13, 255))
    for j in range(-1, K * D):
        e = t - j / K
        s = S ** e
        a = math.radians(turn * e)                 # SVG rotate(angle) with y pointing down
        # forward: screen = anchor + s * Rot(a) * (raster/d - anchor). PIL wants output -> input.
        ca, sa = math.cos(a), math.sin(a)
        # inverse linear part: (1/s) * Rot(-a), then scale to raster pixels
        m00, m01 = ca / s, sa / s
        m10, m11 = -sa / s, ca / s
        coef = (
            d * m00 / q, d * m01 / q, d * (ax - m00 * ax - m01 * ay),
            d * m10 / q, d * m11 / q, d * (ay - m10 * ax - m11 * ay),
        )
        layer = rasters[j % K].transform(canvas.size, Image.AFFINE, coef, resample=Image.BICUBIC)
        if j >= K * (D - 1):                       # the deepest loop fades in across the cycle
            layer.putalpha(layer.getchannel('A').point(lambda v, t=t: int(v * t)))
        canvas.alpha_composite(layer)
    return canvas.convert('RGB')


def check_hero():
    """K003. Two tests.

    Seam: the composed frame at phase 1 must equal the composed frame at phase 0.
    Truth: with a look that depends on the fractal alone (the palette wash, no pixel-width terms),
    a composed frame must match a direct render of the same view. This tests the layer geometry
    and the self-similarity of the set together. It is scored away from the set, where the colour
    field is smooth, because next to the filaments the two differ only by how they average detail.
    """
    from PIL import Image, ImageChops, ImageStat
    c0, lam, big, shift, root = hero_constants()
    f0, f1 = compose_hero(0.0), compose_hero(1.0)
    seam = ImageStat.Stat(ImageChops.difference(f0, f1))
    print(f'seam   phase 0 vs phase 1: mean abs diff {[round(m, 3) for m in seam.mean]} max {[e[1] for e in seam.extrema]}')
    wash = dict(ambient=1.0, exposure=1.2, cycles=1)
    rasters = hero_layers(look=wash)
    lut, lut2 = palette(HERO_LINES), palette(HERO_HOT)
    worst = 0.0
    for t in (0.0, 0.25, 0.5, 0.9):
        v = hero_view(big ** t, density=1.0, look=wash)
        direct = to_image(shade(v, lut, lut2), v.w, v.h)
        comp = compose_hero(t, rasters=rasters)
        diff = ImageChops.difference(direct, comp)
        nu, de = planes(v)
        smooth = Image.frombytes('L', (v.w, v.h), bytes(255 if (de[i] > 6 and nu[i] >= 0) else 0 for i in range(v.w * v.h)))
        st, st_all = ImageStat.Stat(diff, smooth), ImageStat.Stat(diff)
        worst = max(worst, max(st.mean))
        print(f'truth  phase {t:4}: smooth field {[round(m, 3) for m in st.mean]}  whole frame {[round(m, 3) for m in st_all.mean]}  (mean abs diff of 255)')
        direct.save(CACHE / f'check-direct-{t}.png'); comp.save(CACHE / f'check-composed-{t}.png'); diff.point(lambda x: min(255, x * 8)).save(CACHE / f'check-diff8x-{t}.png')
    ok = max(seam.mean) < 0.01 and worst < 1.0   # two independently rounded 8-bit frames differ by about 0.7
    print('K003', 'PASS' if ok else 'FAIL', f'(worst smooth-field error {worst:.3f} grey levels)')
    return ok


# ----------------------------------------------------------------------------------------------
# Sigils: one Julia set per repository, parameter derived from the repository name
# ----------------------------------------------------------------------------------------------
# The name is hashed to an angle. That angle picks a point on the boundary of the main cardioid of
# the Mandelbrot set (or of the period-2 disc), and the parameter is pushed a little way outside it.
# Parameters just outside the boundary give Julia sets with the most filigree.

SIGIL_LINES = [(0.00, '#62e6ff', 1.0), (0.34, '#7c5cff', 1.15), (0.67, '#f471b5', 1.0)]
SIGIL_HOT = [(0.00, '#d6f8ff', 1.0), (0.34, '#cabcff', 1.0), (0.67, '#ffc2e0', 1.0)]


def escape_time(c: complex, limit: int = 900):
    """Iterations for the critical orbit of c to leave radius 2, or None if it stays (c is in the set)."""
    z = 0j
    for n in range(limit):
        z = z * z + c
        if abs(z) > 2:
            return n
    return None


def sigil_parameter(name: str) -> dict:
    h = hashlib.sha256(name.encode()).digest()
    theta = 2 * math.pi * int.from_bytes(h[0:4], 'big') / 2 ** 32
    push = 0.010 + 0.030 * h[4] / 255
    if h[5] % 3 == 0:                                   # period-2 disc, centre -1, radius 1/4
        theta = math.pi / 3 + theta * 2 / 3             # keep clear of the side that touches the cardioid
        edge = -1 + 0.25 * cmath.exp(1j * theta)
        normal = cmath.exp(1j * theta)
    else:                                               # main cardioid
        e = cmath.exp(1j * theta)
        edge = e / 2 - e * e / 4
        tangent = 1j * e / 2 - 1j * e * e / 2
        normal = -1j * tangent / abs(tangent) if abs(tangent) > 1e-9 else 1 + 0j
    # Walk along the normal until the parameter sits just outside the set: it must escape, but slowly.
    # Inside the set the Julia set is a filled blob, far outside it is sparse dust.
    for _ in range(60):
        n = escape_time(edge + push * normal)
        if n is None:
            push += 0.006
        elif n < 28:
            push *= 0.72
        elif n > 80:
            push += 0.003
        else:
            break
    c = edge + push * normal
    return dict(c=c, turn=2 * math.pi * h[6] / 255, phase=h[7] / 255, accent=('cyan', 'violet', 'pink', 'amber')[h[8] % 4])


def render_sigils(names: list[str], size: int = 320, quality: int = 84) -> dict:
    CACHE.mkdir(exist_ok=True)
    lut, lut2 = palette(SIGIL_LINES), palette(SIGIL_HOT)
    meta = {}
    for name in names:
        prm = sigil_parameter(name)
        look = dict(period=14.0, phase=prm['phase'], ambient=0.02, exposure=1.3, fade_px=2.0,
                    glow_px=0.6, glow_gain=1.05, halo_px=3.0, halo_gain=0.13,
                    line_q=1.0, line_px=0.45, line_gain=0.5)
        u = (3.3 / size) * cmath.exp(1j * prm['turn'])
        v = make_view(0j, u, (size / 2, size / 2), (size, size), look, ss=3, maxiter=1500, julia=prm['c'])
        im = to_image(shade(v, lut, lut2), size, size)
        im.save(CACHE / f'sigil-{name}.webp', 'WEBP', quality=quality, method=6)
        meta[name] = dict(c=[prm['c'].real, prm['c'].imag], accent=prm['accent'])
    (CACHE / 'sigils.json').write_text(json.dumps(meta, indent=2))
    return meta


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'hero':
        render_hero()
    elif cmd == 'check':
        check_hero()
    elif cmd == 'sigils':
        names = json.loads((HERE / 'profile.json').read_text())['sigils']
        for n, m in render_sigils(names).items():
            print(f"{n:36s} c = {m['c'][0]:+.5f} {m['c'][1]:+.5f}i  {m['accent']}")
    else:
        print(__doc__)
