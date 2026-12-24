#!/usr/bin/env python3
"""Refuse any change other than published video links, against a git ref.

Usage: python3 scripts/check_video_only_diff.py [base-ref]   (default HEAD)

Allowed: the working tree may differ from base-ref only in
  - rappelia/sample_decks.json and rappelia/sample_decks_v2.json, and there only in a
    course chapter's `videoURL`, which may go from null (or a link) to a Shorts link,
    never back to null;
  - courses/published_videos.json, where links may be added or changed, never removed.
Anything else (another file, a card, a note's videoURL, a chapter title, a duration)
makes it exit 1. Run by the publish-videos workflow before it commits to main.
"""
import copy
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CATALOGS = ('rappelia/sample_decks.json', 'rappelia/sample_decks_v2.json')
LINKS = 'courses/published_videos.json'
ALLOWED = set(CATALOGS) | {LINKS}
SHORTS = re.compile(r'https://www\.youtube\.com/shorts/([A-Za-z0-9_-]{11})')
COURSE_LANG = {'ai_literacy_course': 'EN', 'ai_literacy_course_fr': 'FR'}
sys.path.insert(0, str(REPO / 'courses'))
from videos import key as chapter_key  # noqa: E402


def mapped_ids():
    return json.loads((REPO / 'courses' / 'video_ids.json').read_text(encoding='utf-8'))['videos']


def same(a, b):
    """Equality that also compares types, so 1 is not True and 0 is not False."""
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b


def link_problem(url, k, ids):
    """None when url is exactly the Shorts link of the id mapped to key k."""
    m = SHORTS.fullmatch(url) if isinstance(url, str) else None
    if not m:
        return f'{url!r} is not a YouTube Shorts link'
    if ids.get(k) != m.group(1):
        return f'{m.group(1)} is not the id mapped to {k} in courses/video_ids.json'
    return None


def changed_files(base):
    out = subprocess.run(['git', 'status', '--porcelain', '--untracked-files=all'], cwd=REPO,
                         capture_output=True, text=True, check=True).stdout.splitlines()
    files = {line[3:].split(' -> ')[-1] for line in out if line.strip()}
    diff = subprocess.run(['git', 'diff', '--name-only', base], cwd=REPO,
                          capture_output=True, text=True, check=True).stdout.split()
    return files | set(diff)


def file_problems(files):
    return [f'{f}: only video links may change' for f in sorted(files - ALLOWED)]


def strip_chapter_links(decks):
    out = copy.deepcopy(decks)
    for deck in out:
        for ch in deck.get('chapters', []) or []:
            ch.pop('videoURL', None)
    return out


def catalog_problems(name, old, new, ids=None):
    """Problems in a catalog change: anything but a chapter videoURL, or a bad link."""
    ids = mapped_ids() if ids is None else ids
    if not same(strip_chapter_links(old), strip_chapter_links(new)):
        return [f'{name}: something other than a chapter videoURL changed']
    problems = []
    for od, nd in zip(old, new):
        for oc, nc in zip(od.get('chapters', []) or [], nd.get('chapters', []) or []):
            before, after = oc.get('videoURL'), nc.get('videoURL')
            if before == after:
                continue
            where = f'{name}: {nd.get("stableId")} chapter {nc.get("id")}'
            if after is None:
                problems.append(f'{where}: link removed')
            elif bad := link_problem(after, chapter_key(nc.get('videoId'), COURSE_LANG.get(nd.get('stableId'), '?')), ids):
                problems.append(f'{where}: {bad}')
            elif 'videoURL' not in oc:
                problems.append(f'{where}: videoURL key added')
    return problems


def links_problems(old, new, ids=None):
    ids = mapped_ids() if ids is None else ids
    problems = [f'{LINKS}: {k} removed' for k in sorted(set(old) - set(new))]
    for k, v in sorted(new.items()):
        if not same(old.get(k), v) and (bad := link_problem(v, k, ids)):
            problems.append(f'{LINKS}: {k}: {bad}')
    return problems


def at_ref(base, path):
    r = subprocess.run(['git', 'show', f'{base}:{path}'], cwd=REPO, capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else None


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
    files = changed_files(base)
    problems = file_problems(files)
    for path in CATALOGS:
        if path in files:
            old = at_ref(base, path)
            new = json.loads((REPO / path).read_text(encoding='utf-8'))
            problems += catalog_problems(path, old or [], new)
    if LINKS in files:
        new = json.loads((REPO / LINKS).read_text(encoding='utf-8'))
        problems += links_problems(at_ref(base, LINKS) or {}, new)
    if problems:
        print('Refused, the change is not only video links:\n  ' + '\n  '.join(problems))
        return 1
    print(f'OK: only video links changed ({", ".join(sorted(files)) or "nothing"})')
    return 0


if __name__ == '__main__':
    sys.exit(main())
