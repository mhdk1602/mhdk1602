"""SVG builders for the profile. Standard library only, so the same code runs locally and in CI.

Every panel is one self-contained SVG: fonts and rasters are embedded, nothing is fetched at view
time. GitHub serves these through <img>, where scripts and external loads are disabled, so all
motion is CSS and every panel still reads with motion off.
"""
from __future__ import annotations

import base64
import html
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
METRICS = json.loads((HERE / 'fonts' / 'metrics.json').read_text())

BG, PANEL, EDGE = '#04060d', '#070b17', '#97a3c4'
TEXT, SOFT, DIM, MUTE = '#e9edfb', '#c7d0ec', '#8f9bbd', '#5b6886'
CYAN, VIOLET, DEEP, PINK, AMBER = '#62e6ff', '#a78bfa', '#7c5cff', '#f471b5', '#ffc46b'
FAMILY = "CP,'Segoe UI',Helvetica,Arial,sans-serif"


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def text_width(s: str, size: float, weight: int = 500, tracking: float = 0.0) -> float:
    table = METRICS[str(weight)]
    return sum(table.get(ch, 600) for ch in s) / 1000 * size + tracking * len(s)


def font_css(*weights: int) -> str:
    files = {500: 'ChakraPetch-Medium.latin.woff2', 700: 'ChakraPetch-Bold.latin.woff2'}
    out = []
    for w in weights:
        b64 = base64.b64encode((HERE / 'fonts' / files[w]).read_bytes()).decode()
        out.append(f"@font-face{{font-family:CP;font-weight:{w};src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
    return ''.join(out)


def brand_gradient(gid: str, x1: float, x2: float, y: float = 0) -> str:
    return (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y}" x2="{x2}" y2="{y}">'
            f'<stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>')


def brackets(x: float, y: float, w: float, h: float, arm: float = 18, color: str = CYAN, opacity: float = 0.55) -> str:
    """Four corner ticks, the frame marks of a head-up display."""
    x2, y2 = x + w, y + h
    d = (f'M{x} {y + arm}V{y}H{x + arm}M{x2 - arm} {y}H{x2}V{y + arm}'
         f'M{x2} {y2 - arm}V{y2}H{x2 - arm}M{x + arm} {y2}H{x}V{y2 - arm}')
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{opacity}" stroke-width="1.5"/>'


# ------------------------------------------------------------------------------------------------
# Hero
# ------------------------------------------------------------------------------------------------

def hero(meta: dict, layers_b64: list[str], profile: dict, narrow: bool = False, seconds: int = 20) -> str:
    """Endless zoom into the Mandelbrot set, with the identity block over it.

    The three rasters are one loop of the zoom. They are stacked at scales loop_scale^(-j/3), and the
    whole stack is scaled by loop_scale over one cycle. Because the set is self-similar about the
    anchor point, the frame at the end of a cycle equals the frame at the start.
    """
    S, turn, K, D = meta['loop_scale'], meta['loop_turn_deg'], meta['layers'], meta['depth']
    rw, rh = meta['frame']
    rax, ray = meta['anchor']
    fw, fh, ax, ay = (640, 480, 400, 250) if narrow else (rw, rh, rax, ray)
    x0, y0 = -ax, -ay                                  # the zoom centre is the user-space origin
    steps = 24                                         # piecewise-linear stand-in for an exponential zoom
    frames = ''.join(f'{100 * i / steps:.5g}%{{transform:scale({S ** (i / steps):.5f}) rotate({turn * i / steps:.4f}deg)}}'
                     for i in range(steps + 1))
    uses = []
    for j in range(-1, K * D):
        e = -j / K
        deep = ' class="deep"' if j >= K * (D - 1) else ''
        uses.append(f'<use href="#L{j % K}"{deep} transform="scale({S ** e:.6f}) rotate({turn * e:.4f})"/>')
    images = ''.join(f'<image id="L{j}" x="{-rax}" y="{-ray}" width="{rw}" height="{rh}" preserveAspectRatio="none" '
                     f'href="data:image/webp;base64,{b}"/>' for j, b in enumerate(layers_b64))
    c0 = meta['c0']
    coord = f"c = {c0[0]:+.6f} {'+' if c0[1] >= 0 else '−'} {abs(c0[1]):.6f} i".replace('-', '−')
    name, kicker, roles, tagline = profile['name'], profile['kicker'], profile['roles'], profile['tagline']

    if narrow:
        scrim = (f'<linearGradient id="scrim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/>'
                 f'<stop offset=".42" stop-color="{BG}" stop-opacity=".12"/><stop offset=".70" stop-color="{BG}" stop-opacity=".88"/>'
                 f'<stop offset="1" stop-color="{BG}" stop-opacity=".97"/></linearGradient>')
        tx = x0 + 34
        name_size = 64
        ty = y0 + 276
        lines = (f'<text x="{tx}" y="{ty}" font-size="15" font-weight="500" letter-spacing="5" fill="{CYAN}">{esc(kicker)}</text>'
                 f'<text x="{tx}" y="{ty + 68}" font-size="{name_size}" font-weight="700" fill="{TEXT}">{esc(name)}</text>'
                 f'<rect x="{tx + 2}" y="{ty + 84}" width="{text_width(name, name_size, 700) - 6:.0f}" height="4" rx="2" fill="url(#brand)"/>'
                 + ''.join(f'<text x="{tx}" y="{ty + 122 + 30 * i}" font-size="{22 if len(r) < 34 else 18.5}" font-weight="500" fill="{SOFT}">{esc(r)}</text>'
                           for i, r in enumerate(roles)))
        hud = ''
    else:
        scrim = (f'<linearGradient id="scrim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{BG}" stop-opacity=".95"/>'
                 f'<stop offset=".40" stop-color="{BG}" stop-opacity=".84"/><stop offset=".60" stop-color="{BG}" stop-opacity=".30"/>'
                 f'<stop offset=".74" stop-color="{BG}" stop-opacity="0"/></linearGradient>')
        tx = x0 + 66
        name_size = 78
        ty = y0 + 124
        lines = (f'<text x="{tx}" y="{ty}" font-size="16" font-weight="500" letter-spacing="6" fill="{CYAN}">{esc(kicker)}</text>'
                 f'<text x="{tx}" y="{ty + 82}" font-size="{name_size}" font-weight="700" fill="{TEXT}">{esc(name)}</text>'
                 f'<rect x="{tx + 3}" y="{ty + 102}" width="{text_width(name, name_size, 700) - 8:.0f}" height="5" rx="2.5" fill="url(#brand)"/>'
                 + ''.join(f'<text x="{tx}" y="{ty + 150 + 33 * i}" font-size="23" font-weight="500" fill="{SOFT}">{esc(r)}</text>'
                           for i, r in enumerate(roles))
                 + f'<text x="{tx}" y="{ty + 150 + 33 * len(roles) + 8}" font-size="17" font-weight="500" fill="{DIM}">{esc(tagline)}</text>')
        rx, by = x0 + fw - 34, y0 + fh - 30
        hud_lines = ['MISIUREWICZ POINT M(4,1)', coord, f'SELF-SIMILAR UNDER ×{S:.4f}']
        hw = max(text_width(t, 12.5, 500, 2.2) for t in hud_lines)
        hud = (f'<rect x="{rx - hw - 16:.0f}" y="{by - 58}" width="{hw + 30:.0f}" height="72" rx="10" fill="{BG}" fill-opacity=".74" stroke="{EDGE}" stroke-opacity=".22"/>'
               f'<g font-size="12.5" font-weight="500" letter-spacing="2.2" text-anchor="end">'
               f'<text x="{rx}" y="{by - 38}" fill="{CYAN}">MISIUREWICZ POINT M(4,1)</text>'
               f'<text x="{rx}" y="{by - 19}" fill="{SOFT}">{esc(coord)}</text>'
               f'<text x="{rx}" y="{by}" fill="{DIM}">SELF-SIMILAR UNDER ×{S:.4f}</text></g>'
               f'<g fill="none" stroke="{CYAN}" stroke-width="1.2"><circle r="30" stroke-opacity=".55"/>'
               f'<circle class="ping" r="30" stroke-opacity=".5"/>'
               f'<path d="M-46 0H-36M36 0H46M0 -46V-36M0 36V46" stroke-opacity=".8"/></g>')

    style = (font_css(500, 700)
             + 'text{font-family:' + FAMILY + '}'
             + f'.z{{transform-origin:0 0;animation:z {seconds}s linear infinite}}@keyframes z{{{frames}}}'
             + f'.deep{{animation:d {seconds}s linear infinite}}@keyframes d{{from{{opacity:0}}to{{opacity:1}}}}'
             + '.ping{transform-origin:0 0;animation:p 5s ease-out infinite}@keyframes p{from{transform:scale(1);opacity:.9}to{transform:scale(2.4);opacity:0}}'
             + '@media (prefers-reduced-motion:reduce){.z,.deep,.ping{animation:none}}')
    label = f"{name}. {'. '.join(roles)}. The background is an endless zoom into the Mandelbrot set."
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {fw} {fh}" width="{fw}" height="{fh}" role="img" aria-label="{esc(label)}">'
        f'<defs><style>{style}</style>{images}{scrim}{brand_gradient("brand", tx, tx + text_width(name, name_size, 700))}'
        f'<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset=".62" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}" stop-opacity=".7"/></radialGradient>'
        f'<clipPath id="frame"><rect x="{x0}" y="{y0}" width="{fw}" height="{fh}" rx="26"/></clipPath></defs>'
        f'<g clip-path="url(#frame)"><rect x="{x0}" y="{y0}" width="{fw}" height="{fh}" fill="{BG}"/>'
        f'<g class="z">{"".join(uses)}</g>'
        f'<rect x="{x0}" y="{y0}" width="{fw}" height="{fh}" fill="url(#vig)"/>'
        f'<rect x="{x0}" y="{y0}" width="{fw}" height="{fh}" fill="url(#scrim)"/>'
        f'{hud}{lines}{brackets(x0 + 20, y0 + 20, fw - 40, fh - 40)}'
        f'<rect x="{x0 + 1}" y="{y0 + 1}" width="{fw - 2}" height="{fh - 2}" rx="25" fill="none" stroke="{EDGE}" stroke-opacity=".22"/></g></svg>'
    )


# ------------------------------------------------------------------------------------------------
# Classic fractals as line art, each with its Hausdorff dimension
# ------------------------------------------------------------------------------------------------

def _fit(points: list[tuple[float, float]], bw: float, bh: float) -> tuple[list[tuple[float, float]], float, float]:
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    w, h = (max(xs) - min(xs)) or 1, (max(ys) - min(ys)) or 1
    k = min(bw / w, bh / h)
    return [((x - min(xs)) * k, (y - min(ys)) * k) for x, y in points], w * k, h * k


def _poly(points: list[tuple[float, float]]) -> str:
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in points)


def koch(order: int = 4) -> list[tuple[float, float]]:
    pts = [(0.0, 0.0), (1.0, 0.0)]
    c, s = math.cos(-math.pi / 3), math.sin(-math.pi / 3)
    for _ in range(order):
        out = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = (x1 - x0) / 3, (y1 - y0) / 3
            a, b = (x0 + dx, y0 + dy), (x0 + 2 * dx, y0 + 2 * dy)
            out += [a, (a[0] + dx * c - dy * s, a[1] + dx * s + dy * c), b, (x1, y1)]
        pts = out
    return pts


def dragon(order: int = 10) -> list[tuple[float, float]]:
    x = y = 0
    dx, dy = 1, 0
    pts = [(0.0, 0.0)]
    for n in range(1, 2 ** order + 1):
        x, y = x + dx, y + dy
        pts.append((float(x), float(y)))
        dx, dy = (-dy, dx) if (((n & -n) << 1) & n) else (dy, -dx)
    return pts


def hilbert(order: int = 4) -> list[tuple[float, float]]:
    n = 2 ** order
    pts = []
    for d in range(n * n):
        rx = ry = 0
        x = y = 0
        t, s = d, 1
        while s < n:
            rx, ry = 1 & (t // 2), 1 & (t ^ (1 & (t // 2)))
            if ry == 0:
                if rx == 1:
                    x, y = s - 1 - x, s - 1 - y
                x, y = y, x
            x, y = x + s * rx, y + s * ry
            t //= 4
            s *= 2
        pts.append((float(x), float(y)))
    return pts


def sierpinski(depth: int = 5) -> list[list[tuple[float, float]]]:
    tris = [[(0.0, 0.0), (1.0, 0.0), (0.5, -math.sqrt(3) / 2)]]
    for _ in range(depth):
        nxt = []
        for a, b, c in tris:
            ab, bc, ca = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2), ((c[0] + a[0]) / 2, (c[1] + a[1]) / 2)
            nxt += [[a, ab, ca], [ab, b, bc], [ca, bc, c]]
        tris = nxt
    return tris


def cantor(levels: int = 6) -> list[list[tuple[float, float]]]:
    """Rows of intervals, each row the middle-third removal of the one above."""
    rows, segs = [], [(0.0, 1.0)]
    for _ in range(levels):
        rows.append(segs)
        segs = [p for a, b in segs for p in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    return rows


ORNAMENTS = {
    'cantor': ('CANTOR SET', math.log(2) / math.log(3)),
    'koch': ('KOCH CURVE', math.log(4) / math.log(3)),
    'dragon': ('DRAGON BOUNDARY', 1.5236270862),          # 2*log2 of the real root of x^3 - x^2 - 2 = 0
    'sierpinski': ('SIERPINSKI GASKET', math.log(3) / math.log(2)),
    'hilbert': ('HILBERT CURVE', 2.0),
}


def ornament(kind: str, bw: float, bh: float, gid: str = 'orn') -> tuple[str, float, float]:
    """Line art for one fractal, fitted into bw x bh. Returns (svg fragment, width, height)."""
    if kind == 'cantor':
        rows = cantor(6)
        gap = bh / len(rows)
        d = ''.join(f'M{a * bw:.1f} {i * gap + gap / 2:.1f}H{b * bw:.1f}' for i, row in enumerate(rows) for a, b in row)
        return f'<path d="{d}" fill="none" stroke="url(#{gid})" stroke-width="{gap * 0.46:.1f}"/>', bw, bh
    stroke = f'fill="none" stroke="url(#{gid})" stroke-linejoin="round" stroke-linecap="round"'
    if kind == 'sierpinski':
        tris = sierpinski(5)
        flat, w, h = _fit([p for t in tris for p in t], bw, bh)
        d = ''.join(_poly(flat[i:i + 3]) + 'Z' for i in range(0, len(flat), 3))
        return f'<path d="{d}" {stroke} stroke-width="0.8"/>', w, h
    pts = {'koch': lambda: koch(4), 'dragon': lambda: dragon(10), 'hilbert': lambda: hilbert(4)}[kind]()
    fit, w, h = _fit(pts, bw, bh)
    width = {'koch': 1.3, 'dragon': 1.0, 'hilbert': 1.2}[kind]
    return f'<path d="{_poly(fit)}" {stroke} stroke-width="{width}"/>', w, h


def plate(index: int, title: str, kind: str, narrow: bool = False) -> str:
    """Section header. Plates are ordered so that the Hausdorff dimension of the ornament rises down the page.

    The narrow variant is half as wide in user units, so its type is twice as large on a phone.
    """
    fname, dim = ORNAMENTS[kind]
    dim_txt = f'D = {dim:.4f}' if dim != 2 else 'D = 2'
    head = f'<defs><style>{font_css(500, 700)}text{{font-family:{FAMILY}}}</style>'
    if narrow:
        W, H = 640, 100
        art, aw, ah = ornament(kind, 170 if kind in ('koch', 'cantor') else 120, 60)
        ax = W - 30 - aw
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(title.title())}">'
            f'{head}{brand_gradient("orn", ax, ax + aw)}</defs>'
            f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{PANEL}" stroke="{EDGE}" stroke-opacity=".2"/>'
            f'<text x="30" y="61" font-size="20" font-weight="500" letter-spacing="3" fill="{CYAN}">{index:02d}</text>'
            f'<text x="80" y="62" font-size="32" font-weight="700" letter-spacing="5" fill="{TEXT}">{esc(title)}</text>'
            f'<g transform="translate({ax:.1f} {(H - ah) / 2:.1f})">{art}</g></svg>'
        )
    W, H = 1280, 88
    label_w = max(text_width(fname, 12, 500, 2.2), text_width(dim_txt, 16, 500, 1.5))
    art, aw, ah = ornament(kind, 210 if kind in ('koch', 'cantor') else 150, 56)
    ax = W - 40 - label_w - 26 - aw
    title_x = 96
    title_w = text_width(title, 28, 700, 6)
    rule_x1, rule_x2 = title_x + title_w + 30, ax - 30
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(title.title())}">'
        f'{head}{brand_gradient("orn", ax, ax + aw)}'
        f'<linearGradient id="rule" gradientUnits="userSpaceOnUse" x1="{rule_x1:.0f}" y1="0" x2="{rule_x2:.0f}" y2="0">'
        f'<stop offset="0" stop-color="{CYAN}" stop-opacity=".55"/><stop offset="1" stop-color="{DEEP}" stop-opacity=".08"/></linearGradient></defs>'
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="{PANEL}" stroke="{EDGE}" stroke-opacity=".2"/>'
        f'<text x="40" y="54" font-size="17" font-weight="500" letter-spacing="3" fill="{CYAN}">{index:02d}</text>'
        f'<text x="{title_x}" y="55" font-size="28" font-weight="700" letter-spacing="6" fill="{TEXT}">{esc(title)}</text>'
        f'<path d="M{rule_x1:.0f} 44.5H{rule_x2:.0f}" stroke="url(#rule)" stroke-width="1.5"/>'
        f'<g transform="translate({ax:.1f} {(H - ah) / 2:.1f})">{art}</g>'
        f'<text x="{W - 40}" y="40" text-anchor="end" font-size="12" font-weight="500" letter-spacing="2.2" fill="{DIM}">{esc(fname)}</text>'
        f'<text x="{W - 40}" y="62" text-anchor="end" font-size="16" font-weight="500" letter-spacing="1.5" fill="{CYAN}">{esc(dim_txt)}</text></svg>'
    )


def divider() -> str:
    """Closing ornament: seven levels of the Cantor set across the full width."""
    W, H = 1280, 64
    rows = cantor(7)
    gap = (H - 8) / len(rows)
    d = ''.join(f'M{a * W:.1f} {4 + i * gap + gap / 2:.1f}H{b * W:.1f}' for i, row in enumerate(rows) for a, b in row)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Cantor set">'
            f'<defs>{brand_gradient("orn", 0, W)}</defs><path d="{d}" fill="none" stroke="url(#orn)" stroke-width="{gap * 0.5:.1f}" stroke-opacity=".85"/></svg>')


# ------------------------------------------------------------------------------------------------
# Link pills, sigil tiles, stack
# ------------------------------------------------------------------------------------------------

def pill(label: str, detail: str = '', accent: str = CYAN) -> str:
    H = 44
    lw = text_width(label, 15, 700, 2.6)
    dw = text_width(detail, 14, 500, 1.2) if detail else 0
    W = round(24 + lw + (14 + dw if detail else 0) + 16 + 14 + 22)
    ax = W - 34
    detail_svg = f'<text x="{24 + lw + 14:.1f}" y="28" font-size="14" font-weight="500" letter-spacing="1.2" fill="{SOFT}">{esc(detail)}</text>' if detail else ''
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc((label + " " + detail).strip())}">'
        f'<defs><style>{font_css(500, 700)}text{{font-family:{FAMILY}}}</style></defs>'
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="21" fill="{PANEL}" stroke="{accent}" stroke-opacity=".6" stroke-width="1.5"/>'
        f'<text x="24" y="28" font-size="15" font-weight="700" letter-spacing="2.6" fill="{accent}">{esc(label)}</text>{detail_svg}'
        f'<path d="M{ax} 28L{ax + 10} 18M{ax + 3} 18H{ax + 10}V25" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def sigil(name: str, webp_b64: str, accent: str = CYAN) -> str:
    S = 300
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}" role="img" aria-label="Julia set sigil for {esc(name)}">'
        f'<defs><clipPath id="c"><rect width="{S}" height="{S}" rx="44"/></clipPath></defs>'
        f'<g clip-path="url(#c)"><rect width="{S}" height="{S}" fill="{BG}"/>'
        f'<image width="{S}" height="{S}" href="data:image/webp;base64,{webp_b64}"/></g>'
        f'{brackets(20, 20, S - 40, S - 40, 20, accent, 0.75)}'
        f'<rect x="1.5" y="1.5" width="{S - 3}" height="{S - 3}" rx="42.5" fill="none" stroke="{EDGE}" stroke-opacity=".28" stroke-width="2"/></svg>'
    )


def stack(groups: list[tuple[str, list[str]]], narrow: bool = False) -> str:
    """Chips by group. The narrow variant puts each group label on its own line and doubles the type."""
    if narrow:
        W, pad, left, row_h, chip_h, gap, size, lab = 640, 34, 34, 52, 42, 10, 20, 16
    else:
        W, pad, left, row_h, chip_h, gap, size, lab = 1280, 36, 236, 44, 34, 10, 15, 13
    accents = [CYAN, VIOLET, PINK, AMBER]
    body, y = [], pad
    for gi, (label, items) in enumerate(groups):
        accent = accents[gi % len(accents)]
        if narrow:
            body.append(f'<text x="{left}" y="{y + 16}" font-size="{lab}" font-weight="700" letter-spacing="3" fill="{accent}">{esc(label.upper())}</text>')
            y += 34
        else:
            body.append(f'<text x="40" y="{y + 23}" font-size="{lab}" font-weight="700" letter-spacing="3" fill="{accent}">{esc(label.upper())}</text>')
        x = left
        for item in items:
            w = text_width(item, size, 500, 0.6) + (36 if narrow else 30)
            if x + w > W - (34 if narrow else 40):
                x, y = left, y + row_h
            body.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{chip_h}" rx="{chip_h / 2}" fill="none" stroke="{accent}" stroke-opacity=".42" stroke-width="1.2"/>'
                        f'<text x="{x + w / 2:.1f}" y="{y + chip_h / 2 + size * 0.36:.1f}" text-anchor="middle" font-size="{size}" font-weight="500" letter-spacing=".6" fill="{SOFT}">{esc(item)}</text>')
            x += w + gap
        y += row_h + (14 if narrow else 6)
    H = y + pad - (20 if narrow else 16)
    label = 'Stack. ' + ' '.join(f"{g}: {', '.join(items)}." for g, items in groups)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(label)}">'
        f'<defs><style>{font_css(500, 700)}text{{font-family:{FAMILY}}}</style></defs>'
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{PANEL}" stroke="{EDGE}" stroke-opacity=".2"/>'
        f'{"".join(body)}{brackets(14, 14, W - 28, H - 28, 14, EDGE, 0.35)}</svg>'
    )


# ------------------------------------------------------------------------------------------------
# Signal: contribution counts threaded along a Hilbert curve, at two time scales
# ------------------------------------------------------------------------------------------------
# One hue, lightness rising with the count, and node size as a second channel so the reading does
# not rest on colour alone. Empty days recede. Numbers and labels stay in text ink.

RAMP = ['#1b6f8c', '#1f9cc0', '#52d0ee', '#c2f6ff']      # OKLab lightness 0.51, 0.65, 0.80, 0.94
EMPTY, TRACK = '#313c5c', '#232d48'
RADII = [3.0, 4.2, 5.4, 6.6]


def bucket(value: int, edges: list[int]) -> int:
    """-1 for zero, else the index of the last edge the value reaches."""
    return sum(1 for e in edges if value >= e) - 1


def _hilbert_block(ox: float, oy: float, pitch: float, series: list[int], edges: list[int]) -> str:
    cells = hilbert(4)                                   # 256 cells, oldest first
    pos = [(ox + x * pitch, oy + (15 - y) * pitch) for x, y in cells]
    out = [f'<path d="{_poly(pos)}" fill="none" stroke="{TRACK}" stroke-width="1.4" stroke-linejoin="round"/>']
    empty = ''.join(f'M{x:.1f} {y:.1f}h.01' for (x, y), v in zip(pos, series) if v <= 0)
    if empty:
        out.append(f'<path d="{empty}" stroke="{EMPTY}" stroke-width="3.4" stroke-linecap="round"/>')
    for k in range(len(RAMP)):
        dots = ''.join(f'M{x:.1f} {y:.1f}h.01' for (x, y), v in zip(pos, series) if v > 0 and bucket(v, edges) == k)
        if dots:
            out.append(f'<path d="{dots}" stroke="{RAMP[k]}" stroke-width="{2 * RADII[k]:.1f}" stroke-linecap="round"/>')
    lx, ly = pos[-1]
    out.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="10.5" fill="none" stroke="{TEXT}" stroke-width="1.3"/>')
    return ''.join(out)


def _legend(x: float, y: float, labels: list[str], size: float = 12.5) -> str:
    out, cx = [], x
    for k, lab in enumerate(labels):
        out.append(f'<circle cx="{cx + 7:.1f}" cy="{y - size * 0.36:.1f}" r="{RADII[k]}" fill="{RAMP[k]}"/>'
                   f'<text x="{cx + 18:.1f}" y="{y}" font-size="{size}" font-weight="500" fill="{DIM}">{esc(lab)}</text>')
        cx += 18 + text_width(lab, size) + 16
    return ''.join(out)


def signal(stats: dict, days: list[int], weeks: list[int], narrow: bool = False) -> str:
    """stats: synced, day_start, week_start, tiles=[(number, label)], day_edges, week_edges.

    Wide: tiles on the left, the two Hilbert blocks on the right. Narrow: tiles on top, blocks beneath.
    """
    if narrow:
        W, pitch, ax, bx, top = 640, 16.5, 50, 348, 446
        tile = dict(x=40, dx=300, y=128, dy=98, num=46, lab=17)
        f = dict(head=18, sub=14, cap=14, leg=15, title=16)
    else:
        W, pitch, ax, bx, top = 1280, 15.5, 566, 926, 96
        tile = dict(x=44, dx=236, y=114, dy=86, num=40, lab=13)
        f = dict(head=15, sub=12.5, cap=12, leg=12.5, title=13)
    span = 15 * pitch
    H = round(top + span + (128 if narrow else 76))
    tiles = []
    for i, (num, label) in enumerate(stats['tiles']):
        tx, ty = tile['x'] + (i % 2) * tile['dx'], tile['y'] + (i // 2) * tile['dy']
        tiles.append(f'<text x="{tx}" y="{ty}" font-size="{tile["num"]}" font-weight="700" fill="{TEXT}">{esc(num)}</text>'
                     f'<text x="{tx}" y="{ty + tile["lab"] + 11}" font-size="{tile["lab"]}" font-weight="500" letter-spacing=".8" fill="{DIM}">{esc(label)}</text>')

    def block(x: float, title: str, sub: str, start: str, end: str, series: list[int], edges: list[int]) -> str:
        labels = [f'{a}–{b - 1}' if b else f'{a}+' for a, b in zip(edges, edges[1:] + [0])]
        head_y = top - 38
        return (f'<text x="{x - 7}" y="{head_y}" font-size="{f["head"]}" font-weight="700" letter-spacing="3" fill="{TEXT}">{esc(title)}</text>'
                f'<text x="{x + span + 7:.1f}" y="{head_y}" text-anchor="end" font-size="{f["sub"]}" font-weight="500" letter-spacing=".8" fill="{DIM}">{esc(sub)}</text>'
                f'{_hilbert_block(x, top, pitch, series, edges)}'
                f'<text x="{x - 7}" y="{top + span + 30:.1f}" font-size="{f["cap"]}" font-weight="500" letter-spacing="1.6" fill="{DIM}">{esc(start)}</text>'
                f'<text x="{x + span + 7:.1f}" y="{top + span + 30:.1f}" text-anchor="end" font-size="{f["cap"]}" font-weight="500" letter-spacing="1.6" fill="{SOFT}">{esc(end)}</text>'
                f'{_legend(x - 7, top + span + (60 if narrow else 56), labels, f["leg"])}')

    label = (f"Public activity, synced {stats['synced']}. " + ' '.join(f'{n} {l}.' for n, l in stats['tiles'])
             + ' Each node is one day or one week, in time order along a Hilbert curve, brighter and larger for more contributions.')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(label)}">'
        f'<defs><style>{font_css(500, 700)}text{{font-family:{FAMILY}}}</style></defs>'
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{PANEL}" stroke="{EDGE}" stroke-opacity=".2"/>'
        f'<text x="{tile["x"]}" y="58" font-size="{f["title"]}" font-weight="700" letter-spacing="3" fill="{DIM}">PUBLIC ACTIVITY</text>'
        f'{"".join(tiles)}'
        f'<text x="{tile["x"]}" y="{H - 34}" font-size="{f["cap"]}" font-weight="500" letter-spacing="1.6" fill="{DIM}">SYNCED {esc(stats["synced"])} UTC · REDRAWN DAILY</text>'
        f'{block(ax, "256 DAYS", "" if narrow else "one node per day", stats["day_start"], "TODAY", days, stats["day_edges"])}'
        f'{block(bx, "256 WEEKS", "" if narrow else "one node per week", stats["week_start"], "THIS WEEK", weeks, stats["week_edges"])}'
        f'{brackets(14, 14, W - 28, H - 28, 14, EDGE, 0.35)}</svg>'
    )
