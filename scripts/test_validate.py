#!/usr/bin/env python3
"""Negative tests for scripts/validate.py: each broken copy of the v2 catalog must be refused.

Usage: python3 scripts/test_validate.py   (run by CI; exits 1 if a broken catalog passes)
"""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V2 = json.loads((ROOT / 'rappelia' / 'sample_decks_v2.json').read_text(encoding='utf-8'))
COLS = ROOT / 'rappelia' / 'collections.json'


def first(decks, sid, merged=False):
    return next(d for d in decks if d['stableId'] == sid and (d.get('minAppVersion') == '2.5.0') == merged)


def drop_video_id(decks):
    del first(decks, 'ai_literacy_course')['chapters'][0]['videoId']


def drop_video_keys_in_merged_course(decks):
    ch = first(decks, 'ai_literacy_course_fr', merged=True)['chapters'][0]
    del ch['videoId'], ch['videoURL']


def overlapping_course_entries(decks):
    del first(decks, 'ai_literacy_course')['maxAppVersion']


def plain_duplicate(decks):
    decks.append(copy.deepcopy(first(decks, 'web3', merged=True)))


def bad_max_version(decks):
    first(decks, 'web3_blockchain_basics')['maxAppVersion'] = 'two'


def small_plain_chapter(decks):
    d = first(decks, 'web3', merged=True)
    for c in d['cards'][:5]:
        c['chapterId'] = d['chapters'][1]['id']


CASES = [drop_video_id, drop_video_keys_in_merged_course, overlapping_course_entries, plain_duplicate,
         bad_max_version, small_plain_chapter]


def run(decks):
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as f:
        json.dump(decks, f, ensure_ascii=False)
    r = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'validate.py'), f.name, str(COLS)],
                       capture_output=True, text=True)
    Path(f.name).unlink()
    return r


def main():
    failed = 0
    if run(V2).returncode != 0:
        print('the real v2 catalog is refused'); failed += 1
    for case in CASES:
        decks = copy.deepcopy(V2)
        case(decks)
        r = run(decks)
        ok = r.returncode != 0
        print(f"{'refused' if ok else 'PASSED (bad)'}: {case.__name__}: {r.stdout.strip().splitlines()[0] if r.stdout.strip() else ''}")
        failed += not ok
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
