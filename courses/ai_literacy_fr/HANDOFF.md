# AI Literacy in French: handoff

Order: https://github.com/RVciTo/rappelia-api/issues/17. The PR is the deck's preview: **never merge it** before Hervé
validates (a merge to `main` publishes to every user).

## State

Builder ready (`build.py`, run with `--partial` until all 18 chapters exist). No chapter written yet.
The builder takes `id`, `order`, `durationSeconds` and `minAppVersion` from the English deck, checks counts
(10 to 18 cards, 6 to 8 core, 2 to 4 notes, closing `Sources : ` paragraph with the note link), and writes both
`sample_decks.json` and `sample_decks_v2.json`. The English course is only read.

## What the French copywriter writes

One file per chapter in `chapters/chNN_<id>.py`, same shape as `courses/ai_literacy/chapters` (`CHAPTER` with
`meta` title and summary, `core`, `deeper`, `notes`), in French, from the French video script
(`content-factory/motion-factory/scripts/ai-literacy/<video>-FR.json`), not translated from the English file. Every card keeps
a source link. A claim the corrected English Shorts dropped (https://github.com/RVciTo/content-factory/pull/145: 209, 211, 212, plus
207B, 208B, 217B, 218B) stays out: read the `fix1` scripts before writing those chapters.

| Order | Chapter id | FR video | Starts now |
| --: | --- | --- | --- |
| 1 | next_word | 201 | yes (first five Shorts go public 18 to 22 Dec) |
| 2 | strawberry | 203 | yes |
| 5 | six_cases | 202 | yes |
| 8 | stop_sign | 204 | yes |
| 9 | two_numbers | 205 | yes |
| 6, 7, 10 to 15 | flattery_update, lost_in_middle, five_words, web_page_orders, fake_president_call, detectors_human_essays, jackrabbits, who_gains_most | 209 to 216 | yes |
| 3, 4, 16, 17, 18 | fifteen_trillion, smaller_model_won, race_without_finishing, grown_not_built, bridge_inside | 207, 208, 217, 206, 218 | after the pick on https://github.com/RVciTo/content-factory/issues/146 |

Order 17 (`grown_not_built`, video 206) is in the English deck too: the issue lists "1 to 18", so it is built with the wait group.

## Then

1. `python3 courses/ai_literacy_fr/build.py`, `python3 scripts/validate.py`, `bash scripts/app_decode_check.sh`.
2. Independent review, panel read, one Validation issue. Links of the five first descriptions move to `ai_literacy_course_fr` in content-factory once the deck is live.
3. The deck page route `/fr/heva-pulse/rappelia/deck/ai_literacy_course_fr?chapter=next_word` is checked on the preview after the chapters exist (same chapter ids as English).
