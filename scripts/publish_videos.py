#!/usr/bin/env python3
"""Link each published Short to its course chapter, then rebuild both catalogs.

Usage: python3 scripts/publish_videos.py [--dry-run | --overdue]

Public means: YouTube's public oEmbed endpoint answers HTTP 200 with a JSON body whose
`author_name` is exactly that language's channel (`channels` in courses/video_ids.json).
Only then is https://www.youtube.com/shorts/<id> set in courses/published_videos.json.

Order of a run:
1. Canary: one already-linked Short per language must answer as public, else the run
   fails ("YouTube is not answering this runner, nothing checked").
2. Every mapped id is asked. 401, 403 or 404 on an unlinked id prints "not public yet".
   A 429, a 5xx, a network error, a 200 that is not JSON (a consent page) or a 200 from
   another channel fails the run, and NOTHING is written or committed that day.
3. A link already set is never removed: if its video stops being public, a warning.
4. Chapters with no mapped id are listed. When a link changed, the catalogs are rebuilt
   through the repo's own generators.
5. `--overdue` (the workflow's last step, after the commit) fails when a chapter is still
   unmapped 7 days after its `planned` date in courses/video_ids.json, so an overdue Short
   alerts without stopping the linking of the others.

Exit code: 0 when the run worked, 1 otherwise (the workflow then commits nothing).
"""
import datetime as dt
import json
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
IDS = REPO / 'courses' / 'video_ids.json'
PUBLISHED = REPO / 'courses' / 'published_videos.json'
CATALOGS = [REPO / 'rappelia' / 'sample_decks.json', REPO / 'rappelia' / 'sample_decks_v2.json']
YOUTUBE_ID = re.compile(r'[A-Za-z0-9_-]{11}')
KEY = re.compile(r'\d{3}-(EN|FR)')
COURSE_LANG = {'ai_literacy_course': 'EN', 'ai_literacy_course_fr': 'FR'}
GRACE_DAYS = 7
NOT_PUBLIC = (401, 403, 404)

sys.path.insert(0, str(REPO / 'courses'))
from videos import key as chapter_key  # noqa: E402


def link(youtube_id):
    return f'https://www.youtube.com/shorts/{youtube_id}'


def fetch_oembed(youtube_id, timeout=15):
    """(HTTP status or None on a network error, body text or '')."""
    url = 'https://www.youtube.com/oembed?' + urllib.parse.urlencode({'url': link(youtube_id), 'format': 'json'})
    req = urllib.request.Request(url, headers={'User-Agent': 'rappelia-api-publish-videos'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, ''
    except (urllib.error.URLError, TimeoutError, OSError):
        return None, ''


def classify(status, body, channel):
    """'public', 'not_public' or 'error: <why>' for one oEmbed answer."""
    if status in NOT_PUBLIC:
        return 'not_public'
    if status != 200:
        return f'error: {"network error" if status is None else f"HTTP {status}"}'
    try:
        data = json.loads(body)
    except ValueError:
        return 'error: HTTP 200 but not JSON (consent or error page)'
    author = data.get('author_name') if isinstance(data, dict) else None
    if author != channel:
        return f'error: channel is {author!r}, expected {channel!r}'
    return 'public'


def lang_of(k):
    return k.rsplit('-', 1)[1]


def decide(videos, published, verdict_of):
    """Pure rule. verdict_of(key, youtube_id) -> classify() result.

    Returns (new_published, added, notes, errors). With any error, callers write nothing.
    """
    new = dict(published)
    added, notes, errors = [], [], []
    for k, yid in videos.items():
        v = verdict_of(k, yid)
        want = link(yid)
        if v == 'public':
            if new.get(k) != want:
                new[k] = want
                added.append(k)
        elif v == 'not_public':
            if new.get(k) == want:
                notes.append(f'::warning::{k}: {want} is no longer public; link kept')
            else:
                notes.append(f'not public yet: {k} {yid}')
        else:
            errors.append(f'{k} {yid}: {v[len("error: "):]}')
    return new, added, notes, errors


def canaries(published, videos):
    """Per language, every already-linked key whose link is still the mapped id, in order.

    The runner counts as working when any one of them answers as public.
    """
    picks = {}
    for k in sorted(published):
        if videos.get(k) and published[k] == link(videos[k]):
            picks.setdefault(lang_of(k), []).append(k)
    return picks


def rebuild():
    for cmd in (['courses/ai_literacy/build.py'], ['courses/ai_literacy_fr/build.py', '--partial'],
                ['scripts/build_v2.py']):
        r = subprocess.run([sys.executable, *cmd], cwd=REPO, capture_output=True, text=True)
        if r.returncode != 0:
            print(f'{" ".join(cmd)} failed:\n{r.stdout}{r.stderr}')
            return False
    return True


def overdue_main():
    """--overdue: fail when a chapter still has no id GRACE_DAYS after its planned date."""
    data = json.loads(IDS.read_text(encoding='utf-8'))
    unmapped = sorted(chapter_keys() - set(data['videos']))
    late = overdue(unmapped, data.get('planned', {}), dt.date.today())
    if late:
        print(f'::error::still no YouTube id {GRACE_DAYS} days after the planned date: {", ".join(late)}')
        return 1
    print(f'no chapter overdue ({len(unmapped)} without an id, none past its planned date + {GRACE_DAYS} days)')
    return 0


def chapter_keys():
    keys = set()
    for path in CATALOGS:
        for deck in json.loads(path.read_text(encoding='utf-8')):
            lang = COURSE_LANG.get(deck.get('stableId'))
            for ch in (deck.get('chapters') or []) if lang else []:
                k = chapter_key(ch.get('videoId'), lang)
                if k:
                    keys.add(k)
    return keys


def overdue(unmapped, planned, today):
    """Unmapped keys whose planned date is more than GRACE_DAYS ago."""
    late = []
    for k in sorted(unmapped):
        day = planned.get(k)
        if day and today > dt.date.fromisoformat(day) + dt.timedelta(days=GRACE_DAYS):
            late.append(f'{k} (planned {day})')
    return late


def map_problems(data, known):
    videos, channels = data['videos'], data.get('channels', {})
    bad = [f'{k}: key is not <number>-<EN|FR>' for k in list(videos) + list(data.get('planned', {}))
           if not KEY.fullmatch(k)]
    bad += [f'{k}: {v!r} is not a YouTube id' for k, v in videos.items()
            if not (isinstance(v, str) and YOUTUBE_ID.fullmatch(v))]
    bad += [f'{k}: no course chapter has this video' for k in videos if KEY.fullmatch(k) and k not in known]
    bad += [f'{k}: id {v} is listed as replaced' for k, v in videos.items() if v in data.get('replaced', {})]
    bad += [f'{k}: no channel for its language' for k in videos if KEY.fullmatch(k) and lang_of(k) not in channels]
    return bad


def main():
    dry = '--dry-run' in sys.argv
    data = json.loads(IDS.read_text(encoding='utf-8'))
    videos, channels = data['videos'], data['channels']
    published = json.loads(PUBLISHED.read_text(encoding='utf-8')) if PUBLISHED.exists() else {}
    known = chapter_keys()
    bad = map_problems(data, known)
    if bad:
        print('video_ids.json is wrong:\n  ' + '\n  '.join(bad))
        return 1

    cache = {}

    def verdict_of(k, yid):
        if yid not in cache:
            cache[yid] = classify(*fetch_oembed(yid), channels[lang_of(k)])
        return cache[yid]

    for lang, keys in sorted(canaries(published, videos).items()):
        tried = []
        for k in keys:
            v = verdict_of(k, videos[k])
            if v == 'public':
                break
            tried.append(f'{k} {videos[k]}: {v}')
        else:
            print(f'::error::YouTube is not answering this runner, nothing checked ({lang}: {"; ".join(tried)})')
            return 1
        for t in tried:
            print(f'::warning::linked Short no longer answers as public: {t}')

    new, added, notes, errors = decide(videos, published, verdict_of)
    for n in notes:
        print(n)
    unmapped = sorted(known - set(videos))
    print(f'chapters with no mapped id ({len(unmapped)}): {", ".join(unmapped) or "none"}')
    late = overdue(unmapped, data.get('planned', {}), dt.date.today())
    if late:
        print(f'::warning::overdue (the --overdue step ends the run red after the commit): {", ".join(late)}')
    public = sorted(k for k in videos if cache.get(videos[k]) == 'public')
    print(f'public now: {len(public)} of {len(videos)} mapped')
    if errors:
        print('::error::YouTube could not be read for every id, nothing written:\n  ' + '\n  '.join(errors))
        return 1
    print(f'newly linked: {", ".join(sorted(added)) or "none"}')
    if not added or dry:
        return 0
    PUBLISHED.write_text(json.dumps(dict(sorted(new.items())), indent=2) + '\n', encoding='utf-8')
    return 0 if rebuild() else 1


if __name__ == '__main__':
    sys.exit(overdue_main() if '--overdue' in sys.argv else main())
