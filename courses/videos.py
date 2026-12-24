"""Published video links of the video courses, read by courses/*/build.py.

courses/published_videos.json maps a Short's key (`<number>-<EN|FR>`, e.g. `201-EN`) to the https link of
that Short, once YouTube says it is public. scripts/publish_videos.py writes it; nobody edits it by hand.
A chapter's `videoURL` is the link for its `videoId` (same number, course language), or null.
"""
import json
import re
from pathlib import Path

PUBLISHED = Path(__file__).resolve().parent / 'published_videos.json'


def key(video_id, lang):
    """`201-nextWord-EN` or `218` with lang `FR` -> `201-EN` / `218-FR`; None without a leading number."""
    m = re.match(r'(\d+)', video_id or '')
    return f'{m.group(1)}-{lang.upper()}' if m else None


def published():
    return json.loads(PUBLISHED.read_text(encoding='utf-8')) if PUBLISHED.exists() else {}


def video_url(video_id, lang):
    return published().get(key(video_id, lang))
