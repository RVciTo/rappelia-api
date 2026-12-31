# AI Literacy in French: handoff

Order: https://github.com/RVciTo/rappelia-api/issues/17. The PR is the deck's preview: **never merge it** before Hervé
validates (a merge to `main` publishes to every user).

## State

All 18 chapters are written (236 cards, 54 notes); build (no `--partial` needed), `validate.py` and the app decode check
pass. `ch14` to `ch18` were added on 22 Dec 2026, appended so card positions do not move. `typographie.py` stays beside
`build.py`: every chapter imports it. Still to do: independent review, panel read, Hervé's validation.
The builder takes `id`, `order` and `minAppVersion` from the English deck. Each chapter file gives its own
`durationSeconds`, the French render's length in whole seconds (content-factory `PRODUCTION-LOG.md`, last row for the
uploaded render); the build fails without it. It checks counts
(10 to 18 cards, 6 to 8 core, 2 to 4 notes, closing `Sources : ` paragraph with the note link), and writes both
`sample_decks.json` and `sample_decks_v2.json`. The English course is only read.
A chapter with no rendered video gives a bare-number `videoId` (README 3.3) and gets no `durationSeconds`.

## What the French copywriter writes

One file per chapter in `chapters/chNN_<id>.py`, same shape as `courses/ai_literacy/chapters` (`CHAPTER` with
`meta` title and summary, `core`, `deeper`, `notes`), in French, from the French video script
(`content-factory/motion-factory/scripts/ai-literacy/<video>-FR.json`), not translated from the English file. Every card keeps
a source link. A claim the corrected English Shorts dropped (https://github.com/RVciTo/content-factory/pull/145: 209, 211, 212, plus
207B, 208B, 217B, 218B) stays out: read the `fix1` scripts before writing those chapters.

| File | Order | Chapter id | FR video | State |
| --- | --: | --- | --- | --- |
| ch01 | 1 | next_word | 201 | written |
| ch02 | 2 | strawberry | 203 | written |
| ch03 | 5 | six_cases | 202 | written |
| ch04 | 8 | stop_sign | 204 | written |
| ch05 | 9 | two_numbers | 205 | written |
| ch06 | 6 | flattery_update | 209 | written |
| ch07 | 7 | lost_in_middle | 210 | written |
| ch08 | 10 | five_words (titled "Étape par étape") | 211 | written |
| ch09 | 11 | web_page_orders | 212 | written |
| ch10 | 12 | fake_president_call | 213 | written |
| ch11 | 13 | detectors_human_essays | 214 | written |
| ch12 | 14 | jackrabbits | 215 | written |
| ch13 | 15 | who_gains_most | 216 | written |
| ch14 | 3 | fifteen_trillion | 207B, fix1 | written |
| ch15 | 4 | smaller_model_won | 208B, fix1 | written |
| ch16 | 16 | race_without_finishing | 217B, fix1 | written |
| ch17 | 17 | grown_not_built | 206C | written |
| ch18 | 18 | bridge_inside | none: video 218 dropped | written from the English chapter's text |

Picks: https://github.com/RVciTo/content-factory/issues/146 (closed 22 Dec 2026).

## Then

1. `python3 courses/ai_literacy_fr/build.py`, `python3 scripts/validate.py`, `bash scripts/app_decode_check.sh`.
2. Independent review, panel read, one Validation issue. The deck description says one short video at a time; chapter 18 has none. Links of the five first descriptions move to `ai_literacy_course_fr` in content-factory once the deck is live.
3. The deck page route `/fr/heva-pulse/rappelia/deck/ai_literacy_course_fr?chapter=next_word` is checked on the preview after the chapters exist (same chapter ids as English).
