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
SHORTS = re.compile(r'^https://www\.youtube\.com/shorts/[A-Za-z0-9_-]{11}$')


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


def catalog_problems(name, old, new):
    """Problems in a catalog change: anything but a chapter videoURL, or a bad link."""
    if strip_chapter_links(old) != strip_chapter_links(new):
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
            elif not SHORTS.match(after):
                problems.append(f'{where}: {after} is not a YouTube Shorts link')
            elif 'videoURL' not in oc:
                problems.append(f'{where}: videoURL key added')
    return problems


def links_problems(old, new):
    problems = [f'{LINKS}: {k} removed' for k in sorted(set(old) - set(new))]
    problems += [f'{LINKS}: {k} = {v!r} is not a YouTube Shorts link'
                 for k, v in sorted(new.items()) if not (isinstance(v, str) and SHORTS.match(v))]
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
