"""Build the static panels into assets/.

    python3 engine/build.py            # everything
    python3 engine/build.py hero       # one group: hero, plates, pills, sigils, stack

The hero and the sigils embed rasters from engine/cache/. If those are missing this calls
render.py, which needs a C compiler and Pillow. Everything else is standard library.
"""
from __future__ import annotations

import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ASSETS = ROOT / 'assets'
CACHE = HERE / 'cache'
sys.path.insert(0, str(HERE))

import panels  # noqa: E402

ACCENTS = {'cyan': panels.CYAN, 'violet': panels.VIOLET, 'pink': panels.PINK, 'amber': panels.AMBER}


def write(name: str, svg: str) -> None:
    ASSETS.mkdir(exist_ok=True)
    path = ASSETS / name
    path.write_text(svg, encoding='utf-8')
    print(f'{name:44s} {len(svg.encode()) / 1024:8.1f} KB')


def b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode()


def build_hero(profile: dict) -> None:
    if not (CACHE / 'hero.json').exists():
        import render
        render.render_hero()
    meta = json.loads((CACHE / 'hero.json').read_text())
    layers = [b64(CACHE / f) for f in meta['files']]
    write('hero.svg', panels.hero(meta, layers, profile))
    write('hero-narrow.svg', panels.hero(meta, layers, profile, narrow=True))


def build_plates(profile: dict) -> None:
    for i, (slug, title, kind) in enumerate(profile['plates'], 1):
        write(f'plate-{i:02d}-{slug}.svg', panels.plate(i, title, kind))
        write(f'plate-{i:02d}-{slug}-narrow.svg', panels.plate(i, title, kind, narrow=True))
    write('divider.svg', panels.divider())


def build_pills(profile: dict) -> None:
    for slug, label, detail, accent in profile['links']:
        write(f'link-{slug}.svg', panels.pill(label, detail, ACCENTS[accent]))


def build_sigils(profile: dict) -> None:
    import render
    meta = render.render_sigils(profile['sigils'])
    for name in profile['sigils']:
        write(f'sigil-{name}.svg', panels.sigil(name, b64(CACHE / f'sigil-{name}.webp'), ACCENTS[meta[name]['accent']]))


def build_stack(profile: dict) -> None:
    groups = [(g, items) for g, items in profile['stack']]
    write('stack.svg', panels.stack(groups))
    write('stack-narrow.svg', panels.stack(groups, narrow=True))


GROUPS = {'hero': build_hero, 'plates': build_plates, 'pills': build_pills, 'sigils': build_sigils, 'stack': build_stack}

if __name__ == '__main__':
    profile = json.loads((HERE / 'profile.json').read_text())
    wanted = sys.argv[1:] or list(GROUPS)
    for g in wanted:
        GROUPS[g](profile)
