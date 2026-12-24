#!/usr/bin/env python3
"""Validate the Rappelia deck and collection files (syntax, schema, references).

Usage: python3 scripts/validate.py [decks.json collections.json]
Defaults to rappelia/sample_decks.json and rappelia/collections.json, resolved
from the repo root. Exits 0 on success, 1 on any error.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_DECK = {'stableId', 'name', 'description', 'color', 'category', 'language',
                 'difficulty', 'tags', 'cards', 'sampleIdeas'}
# `hint` is optional: the app's SampleCard model treats it as optional.
REQUIRED_CARD = {'front', 'back'}
REQUIRED_IDEA = {'name', 'textDescription', 'linkedCardIndices'}
ALLOWED_LANG = {'en', 'fr'}
ALLOWED_DIFF = {'Beginner', 'Intermediate', 'Advanced', 'Débutant', 'Intermédiaire', 'Avancé'}
REQUIRED_CHAPTER = {'id', 'order', 'title', 'summary'}
# Editorial contract for a video chapter (one with a `videoId`), see README section 3.3.
CHAPTER_CARDS = (10, 20)
CHAPTER_IDEAS = (2, 4)
# A chapter with no video (a part of a merged topic deck, README section 3.5) holds 5 to 25 cards.
PLAIN_CHAPTER_CARDS = (5, 25)
VERSION = re.compile(r'^\d+(\.\d+)*$')
# Video courses built from courses/<name>/build.py: every chapter keeps `videoId` and `videoURL`, except the
# chapters listed in COURSE_PLAIN_CHAPTERS (the essentials recap added by scripts/build_v2.py).
COURSE_PLAIN_CHAPTERS = {'essentials_recap'}


def course_decks():
    """stableIds of the decks built from courses/: a `"stableId": "..."` or an `..._ID = '...'` line of each build.py."""
    out = set()
    for build in (ROOT / 'courses').glob('*/build.py'):
        for line in build.read_text(encoding='utf-8').splitlines():
            out |= set(re.findall(r'"stableId"\s*:\s*"(\w+)"', line))
            if re.match(r'\s*[A-Z_]*_ID\b[^=]*=', line):
                out |= set(re.findall(r"'(\w+)'", line))
    return out


COURSES = course_decks()


def version_key(v, default):
    """A dotted version as a tuple of ints, padded so '2.5' == '2.5.0'; `default` when absent."""
    if not isinstance(v, str) or not VERSION.match(v):
        return default
    parts = [int(x) for x in v.split('.')]
    return tuple(parts + [0] * (4 - len(parts)))


def version_range(d):
    return version_key(d.get('minAppVersion'), (0, 0, 0, 0)), version_key(d.get('maxAppVersion'), (10 ** 9,) * 4)
# Optional card `tier` (README section 3.1): "core" (the plain set) or "deeper" (go-deeper, tied to notes).
ALLOWED_TIER = {'core', 'deeper'}
CHAPTER_CORE = (6, 8)
ALLOWED_COLOR = {'blue', 'green', 'orange', 'pink', 'purple', 'red', 'yellow', 'indigo',
                 'teal', 'mint', 'cyan', 'brown'}


def load(path):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        print(f'{path}: cannot load JSON: {e}')
        sys.exit(1)


def is_url_or_none(v):
    return v is None or (isinstance(v, str) and v.startswith('https://'))


def check_chapters(d, sid, errors):
    """Optional `chapters` array: one chapter per video, every card and idea tagged."""
    cards = d.get('cards', [])
    ideas = d.get('sampleIdeas', [])
    if 'chapters' not in d:
        for j, c in enumerate(cards):
            if 'chapterId' in c:
                errors.append(f'{sid} card[{j}]: chapterId on a deck without chapters')
        for j, s in enumerate(ideas):
            if 'chapterId' in s:
                errors.append(f'{sid} idea[{j}]: chapterId on a deck without chapters')
        return
    chapters = d['chapters']
    if not isinstance(chapters, list) or not chapters:
        errors.append(f'{sid}: chapters must be a non-empty array')
        return
    ids, orders, video = set(), set(), set()
    for k, ch in enumerate(chapters):
        miss = REQUIRED_CHAPTER - ch.keys()
        if miss:
            errors.append(f'{sid} chapter[{k}]: missing {miss}')
        cid = ch.get('id')
        if not isinstance(cid, str) or not cid or not cid.isascii() or cid in ids:
            errors.append(f'{sid} chapter[{k}]: id must be a unique ASCII string, got {cid!r}')
        ids.add(cid)
        order = ch.get('order')
        if not isinstance(order, int) or isinstance(order, bool) or order in orders:
            errors.append(f'{sid} chapter[{k}]: order must be a unique integer, got {order!r}')
        orders.add(order)
        if sid in COURSES and cid not in COURSE_PLAIN_CHAPTERS:
            for key in ('videoId', 'videoURL'):
                if key not in ch:
                    errors.append(f'{sid} chapter[{k}]: a video course chapter must have {key}')
        if 'videoId' in ch:
            video.add(cid)
            if 'videoURL' not in ch:
                errors.append(f'{sid} chapter[{k}]: a chapter with a videoId has a videoURL key (null until published)')
        for key in ('title', 'summary') + (('videoId',) if 'videoId' in ch else ()):
            if not isinstance(ch.get(key), str) or not ch.get(key):
                errors.append(f'{sid} chapter[{k}]: {key} must be a non-empty string')
        if not is_url_or_none(ch.get('videoURL')):
            errors.append(f'{sid} chapter[{k}]: videoURL must be null or an https URL')
        dur = ch.get('durationSeconds')
        if dur is not None and (not isinstance(dur, int) or isinstance(dur, bool) or dur <= 0):
            errors.append(f'{sid} chapter[{k}]: durationSeconds must be a positive integer, got {dur!r}')
    for j, c in enumerate(cards):
        if c.get('chapterId') not in ids:
            errors.append(f'{sid} card[{j}]: chapterId {c.get("chapterId")!r} is not a chapter id')
    for j, s in enumerate(ideas):
        cid = s.get('chapterId')
        if cid not in ids:
            errors.append(f'{sid} idea[{j}]: chapterId {cid!r} is not a chapter id')
        for k in s.get('linkedCardIndices', []):
            if isinstance(k, int) and 0 <= k < len(cards) and cards[k].get('chapterId') != cid:
                errors.append(f'{sid} idea[{j}]: links card {k} from another chapter')
    tiered = any('tier' in c for c in cards)
    if tiered:
        for j, c in enumerate(cards):
            if 'tier' not in c:
                errors.append(f'{sid} card[{j}]: missing tier (every card of a tiered deck has one)')
    for cid in ids:
        if cid not in video:
            nc = sum(1 for c in cards if c.get('chapterId') == cid)
            if not PLAIN_CHAPTER_CARDS[0] <= nc <= PLAIN_CHAPTER_CARDS[1]:
                errors.append(f'{sid} chapter {cid}: {nc} cards (want {PLAIN_CHAPTER_CARDS[0]}-{PLAIN_CHAPTER_CARDS[1]})')
            continue
        if tiered:
            core = sum(1 for c in cards if c.get('chapterId') == cid and c.get('tier') == 'core')
            deeper = sum(1 for c in cards if c.get('chapterId') == cid and c.get('tier') == 'deeper')
            if not CHAPTER_CORE[0] <= core <= CHAPTER_CORE[1]:
                errors.append(f'{sid} chapter {cid}: {core} core cards (want {CHAPTER_CORE[0]}-{CHAPTER_CORE[1]})')
            if deeper < 1:
                errors.append(f'{sid} chapter {cid}: no deeper cards')
        nc = sum(1 for c in cards if c.get('chapterId') == cid)
        ni = sum(1 for s in ideas if s.get('chapterId') == cid)
        if not CHAPTER_CARDS[0] <= nc <= CHAPTER_CARDS[1]:
            errors.append(f'{sid} chapter {cid}: {nc} cards (want {CHAPTER_CARDS[0]}-{CHAPTER_CARDS[1]})')
        if not CHAPTER_IDEAS[0] <= ni <= CHAPTER_IDEAS[1]:
            errors.append(f'{sid} chapter {cid}: {ni} ideas (want {CHAPTER_IDEAS[0]}-{CHAPTER_IDEAS[1]})')


def main(argv):
    decks_path = Path(argv[1]) if len(argv) > 2 else ROOT / 'rappelia' / 'sample_decks.json'
    cols_path = Path(argv[2]) if len(argv) > 2 else ROOT / 'rappelia' / 'collections.json'
    decks = load(decks_path)
    cols = load(cols_path)
    errors = []
    ids = set()
    ranges = {}
    for i, d in enumerate(decks):
        miss = REQUIRED_DECK - d.keys()
        if miss:
            errors.append(f'deck[{i}] {d.get("stableId", "?")}: missing {miss}')
        sid = d.get('stableId', '')
        # One stableId may appear twice only for disjoint app version ranges (an app sees one entry).
        lo, hi = version_range(d)
        for olo, ohi in ranges.get(sid, []):
            if lo <= ohi and olo <= hi:
                errors.append(f'duplicate stableId: {sid} (app version ranges overlap)')
        ranges.setdefault(sid, []).append((lo, hi))
        if lo > hi:
            errors.append(f'{sid}: minAppVersion is above maxAppVersion')
        ids.add(sid)
        if d.get('language') not in ALLOWED_LANG:
            errors.append(f'{sid}: bad language {d.get("language")}')
        if d.get('difficulty') not in ALLOWED_DIFF:
            errors.append(f'{sid}: bad difficulty {d.get("difficulty")}')
        if d.get('color') not in ALLOWED_COLOR:
            errors.append(f'{sid}: bad color {d.get("color")}')
        n = len(d.get('cards', []))
        if n < 5:
            errors.append(f'{sid}: only {n} cards (min 5)')
        for j, c in enumerate(d.get('cards', [])):
            if REQUIRED_CARD - c.keys():
                errors.append(f'{sid} card[{j}]: missing {REQUIRED_CARD - c.keys()}')
            if 'hint' in c and not isinstance(c['hint'], str):
                errors.append(f'{sid} card[{j}]: hint must be a string')
            if 'referenceLink' in c and not is_url_or_none(c['referenceLink']):
                errors.append(f'{sid} card[{j}]: referenceLink must be null or an https URL')
            if 'tier' in c and c['tier'] not in ALLOWED_TIER:
                errors.append(f'{sid} card[{j}]: tier must be one of {sorted(ALLOWED_TIER)}, got {c["tier"]!r}')
        for j, s in enumerate(d.get('sampleIdeas', [])):
            if REQUIRED_IDEA - s.keys():
                errors.append(f'{sid} idea[{j}]: missing {REQUIRED_IDEA - s.keys()}')
            for k in s.get('linkedCardIndices', []):
                if not isinstance(k, int) or k < 0 or k >= n:
                    errors.append(f'{sid} idea[{j}]: linkedCardIndices {k} out of range (0..{n - 1})')
            for key in ('videoURL', 'externalLinkURL'):
                if not is_url_or_none(s.get(key)):
                    errors.append(f'{sid} idea[{j}]: {key} must be null or an https URL')
        for key in ('minAppVersion', 'maxAppVersion'):
            if key in d and not (isinstance(d[key], str) and VERSION.match(d[key])):
                errors.append(f'{sid}: {key} must be a dotted version string, got {d[key]!r}')
        check_chapters(d, sid, errors)

    all_deck_ids = {d.get('stableId') for d in decks}
    # collections.json is shared by both catalogs: an id may name a deck that exists only in the other
    # catalog, for newer apps (it carries minAppVersion). Older apps skip an id they do not know.
    for other in (ROOT / 'rappelia' / 'sample_decks.json', ROOT / 'rappelia' / 'sample_decks_v2.json'):
        if other.resolve() != decks_path.resolve() and other.exists():
            all_deck_ids |= {d.get('stableId') for d in load(other) if d.get('minAppVersion')}
    col_ids = set()
    for c in cols:
        if c['id'] in col_ids:
            errors.append(f'duplicate collection id: {c["id"]}')
        col_ids.add(c['id'])
        for sid in c.get('stableDeckIds', []):
            if sid not in all_deck_ids:
                errors.append(f'collection {c["id"]}: unknown stableDeckId {sid}')

    if errors:
        print('\n'.join(errors))
        return 1
    print(f'OK: {len(decks)} decks, {sum(len(d["cards"]) for d in decks)} cards, {len(cols)} collections')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
