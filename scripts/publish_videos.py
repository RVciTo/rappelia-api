#!/usr/bin/env python3
"""Link each published Short to its course chapter, then rebuild both catalogs.

Usage: python3 scripts/publish_videos.py [--dry-run]

For every entry of courses/video_ids.json, ask YouTube's public oEmbed endpoint
whether the video is public. Only an HTTP 200 sets the link
(https://www.youtube.com/shorts/<id>) in courses/published_videos.json; a 401, 403
or 404 means private, scheduled or gone, so nothing is set. A network error or any
other answer changes nothing. A link already set is never removed: if its video
stops being public, the run prints a warning and keeps the link.

When a link changed, the catalogs are rebuilt through the repo's own generators
(courses/ai_literacy/build.py, courses/ai_literacy_fr/build.py --partial,
scripts/build_v2.py), which read courses/published_videos.json through
courses/videos.py. No LLM, no API key.

Exit code: 0 when the run worked (links changed or not), 1 when the map is wrong
or a generator failed. Warnings use the GitHub Actions `::warning::` form.
"""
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
YOUTUBE_ID = re.compile(r'^[A-Za-z0-9_-]{11}$')
KEY = re.compile(r'^\d{3}-(EN|FR)$')
COURSE_LANG = {'ai_literacy_course': 'EN', 'ai_literacy_course_fr': 'FR'}

sys.path.insert(0, str(REPO / 'courses'))
from videos import key as chapter_key  # noqa: E402


def link(youtube_id):
    return f'https://www.youtube.com/shorts/{youtube_id}'


def oembed_status(youtube_id, timeout=15):
    """HTTP status of YouTube's oEmbed answer for the video, or None on a network error."""
    url = 'https://www.youtube.com/oembed?' + urllib.parse.urlencode({'url': link(youtube_id), 'format': 'json'})
    req = urllib.request.Request(url, headers={'User-Agent': 'rappelia-api-publish-videos'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except (urllib.error.URLError, TimeoutError, OSError):
        return None


def chapter_keys():
    """Every `<number>-<LANG>` key a course chapter of either catalog can take."""
    keys = set()
    for path in CATALOGS:
        for deck in json.loads(path.read_text(encoding='utf-8')):
            lang = COURSE_LANG.get(deck.get('stableId'))
            if not lang:
                continue
            for ch in deck.get('chapters', []):
                k = chapter_key(ch.get('videoId'), lang)
                if k:
                    keys.add(k)
    return keys


def decide(videos, published, status_of):
    """Pure rule. Returns (new_published, added, warnings).

    videos: key -> YouTube id; published: key -> link; status_of: YouTube id -> status or None.
    """
    new = dict(published)
    added, warnings = [], []
    for k, yid in videos.items():
        status = status_of(yid)
        want = link(yid)
        if status == 200:
            if new.get(k) != want:
                new[k] = want
                added.append(k)
        elif status in (401, 403, 404):
            if new.get(k) == want:
                warnings.append(f'{k}: {want} is no longer public (HTTP {status}); link kept')
        else:
            warnings.append(f'{k}: YouTube did not answer ({status or "network error"}); nothing changed')
    return new, added, warnings


def main():
    dry = '--dry-run' in sys.argv
    data = json.loads(IDS.read_text(encoding='utf-8'))
    videos = data['videos']
    published = json.loads(PUBLISHED.read_text(encoding='utf-8')) if PUBLISHED.exists() else {}
    known = chapter_keys()
    bad = [f'{k}: key is not <number>-<EN|FR>' for k in videos if not KEY.match(k)]
    bad += [f'{k}: {v} is not a YouTube id' for k, v in videos.items() if not YOUTUBE_ID.match(v)]
    bad += [f'{k}: no course chapter has this video' for k in videos if KEY.match(k) and k not in known]
    bad += [f'{k}: id {v} is listed as replaced' for k, v in videos.items() if v in data.get('replaced', {})]
    if bad:
        print('video_ids.json is wrong:\n  ' + '\n  '.join(bad))
        return 1

    cache = {}

    def status_of(yid):
        if yid not in cache:
            cache[yid] = oembed_status(yid)
        return cache[yid]

    new, added, warnings = decide(videos, published, status_of)
    for w in warnings:
        print(f'::warning::{w}')
    public = sorted(k for k in videos if cache.get(videos[k]) == 200)
    print(f'public now: {len(public)} of {len(videos)} mapped ({", ".join(public) or "none"})')
    print(f'newly linked: {", ".join(sorted(added)) or "none"}')
    if not added or dry:
        return 0

    PUBLISHED.write_text(json.dumps(dict(sorted(new.items())), indent=2) + '\n', encoding='utf-8')
    for cmd in (['courses/ai_literacy/build.py'], ['courses/ai_literacy_fr/build.py', '--partial'],
                ['scripts/build_v2.py']):
        r = subprocess.run([sys.executable, *cmd], cwd=REPO, capture_output=True, text=True)
        if r.returncode != 0:
            print(f'{" ".join(cmd)} failed:\n{r.stdout}{r.stderr}')
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
