"""Rebuild the live signal panel from the public GitHub record.

    python3 engine/live.py --out out/signal.svg     # also writes out/signal-narrow.svg

Run daily by .github/workflows/live.yml. Standard library only. The token is read from GH_TOKEN or
GITHUB_TOKEN and is used for read-only GraphQL calls. If the API cannot be reached or returns
something unexpected, nothing is written and the exit code is still 0, so the panel already
published stays in place and the schedule does not raise an alarm for a passing outage.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
import xml.dom.minidom
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import panels  # noqa: E402

API = 'https://api.github.com/graphql'
DAY_EDGES, WEEK_EDGES = [1, 3, 6, 11], [1, 5, 15, 30]
CALENDAR = '''query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC) { totalCount }
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}'''


def graphql(query: str, variables: dict, token: str) -> dict:
    body = json.dumps({'query': query, 'variables': variables}).encode()
    req = urllib.request.Request(API, data=body, headers={
        'Authorization': f'bearer {token}', 'Content-Type': 'application/json', 'User-Agent': 'profile-signal'})
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read())
    if payload.get('errors'):
        raise RuntimeError(payload['errors'][0].get('message', 'GraphQL error'))
    return payload['data']


def fetch(login: str, token: str, today: dt.date, years: int = 6) -> tuple[dict[str, int], int]:
    """Daily counts for the last `years` windows of 365 days, and the public repository count."""
    counts: dict[str, int] = {}
    repos, end = 0, today
    for _ in range(years):
        start = end - dt.timedelta(days=364)
        data = graphql(CALENDAR, {'login': login, 'from': f'{start}T00:00:00Z', 'to': f'{end}T23:59:59Z'}, token)
        user = data['user']
        repos = user['repositories']['totalCount']
        for week in user['contributionsCollection']['contributionCalendar']['weeks']:
            for day in week['contributionDays']:
                counts[day['date']] = int(day['contributionCount'])
        end = start - dt.timedelta(days=1)
    return counts, repos


def series(counts: dict[str, int], today: dt.date) -> tuple[list[int], list[int]]:
    """256 days ending today, and 256 rolling seven-day bins ending today. Oldest first."""
    day = [counts.get(str(today - dt.timedelta(days=255 - i)), 0) for i in range(256)]
    week = []
    for i in range(256):
        last = today - dt.timedelta(days=7 * (255 - i))
        week.append(sum(counts.get(str(last - dt.timedelta(days=d)), 0) for d in range(7)))
    return day, week


def build(counts: dict[str, int], repos: int, today: dt.date, facts: dict) -> dict[str, str]:
    """Returns {file suffix: svg} for the wide and the narrow panel."""
    day, week = series(counts, today)
    if len(day) != 256 or len(week) != 256 or min(day + week) < 0:
        raise ValueError('series failed validation')
    stats = dict(
        synced=str(today),
        day_start=(today - dt.timedelta(days=255)).strftime('%b %-d, %Y').upper(),
        week_start=(today - dt.timedelta(days=7 * 255 + 6)).strftime('%b %Y').upper(),
        day_edges=DAY_EDGES, week_edges=WEEK_EDGES,
        tiles=[
            (f'{sum(day):,}', 'contributions in 256 days'),
            (f'{sum(1 for v in day if v):,}', 'active days of 256'),
            (f'{sum(week):,}', 'contributions in 256 weeks'),
            (f'{repos:,}', 'public repositories'),
            (str(facts['zenodo_dois']), 'Zenodo DOIs'),
            (str(facts['live_labs']), 'browser labs live'),
        ],
    )
    out = {'': panels.signal(stats, day, week), '-narrow': panels.signal(stats, day, week, narrow=True)}
    for svg in out.values():
        xml.dom.minidom.parseString(svg)      # never publish a panel that does not parse
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='out/signal.svg')
    ap.add_argument('--fixture', help='JSON file {"YYYY-MM-DD": count} to use instead of the API')
    ap.add_argument('--today', help='YYYY-MM-DD, defaults to the current UTC date')
    ap.add_argument('--strict', action='store_true', help='exit non-zero on failure')
    args = ap.parse_args()
    profile = json.loads((HERE / 'profile.json').read_text())
    today = dt.date.fromisoformat(args.today) if args.today else dt.datetime.now(dt.timezone.utc).date()
    try:
        if args.fixture:
            fx = json.loads(Path(args.fixture).read_text())
            counts, repos = fx.get('counts', fx), int(fx.get('repos', 0)) if 'counts' in fx else 0
        else:
            token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
            if not token:
                raise RuntimeError('no token in GH_TOKEN or GITHUB_TOKEN')
            counts, repos = fetch(profile['login'], token, today)
        panels_out = build(counts, repos, today, profile['facts'])
    except Exception as exc:                  # outage, rate limit, schema change, bad data
        print(f'::warning::signal panel not refreshed ({type(exc).__name__}: {exc})')
        return 1 if args.strict else 0
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    for suffix, svg in panels_out.items():
        path = out.with_name(out.stem + suffix + out.suffix)
        path.write_text(svg, encoding='utf-8')
        print(f'wrote {path} ({len(svg.encode()) / 1024:.1f} KB) for {today}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
