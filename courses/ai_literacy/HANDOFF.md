# AI Literacy course: handoff

Order: https://github.com/RVciTo/rappelia-api/issues/11 (Hervé, 15 Dec 2026).
Branch `feat/11-ai-literacy-course`. The PR is the deck's preview: **never merge it**
before Hervé validates the public words (merging `main` publishes to every user).

## State (refreshed 15 Dec 2026, content-factory `1fa007d`)

Course order follows the chapter map: content-factory `courses/ai-literacy/CHAPTERS.md` on branch
`feat/137-ai-literacy-chapters` (commit `8190a42`, https://github.com/RVciTo/content-factory/issues/137).
Files are numbered in production order (`chNN`), the deck order comes from each chapter's `order`.

| Order | File | Chapter id | Video | Status |
| --: | --- | --- | --- | --- |
| 1 | ch01 | `next_word` | 201-nextWord-EN | written, video rendered |
| 2 | ch03 | `strawberry` | 203-strawberry-EN | written, video rendered |
| 3 | ch07 | `fifteen_trillion` | 207-fifteenTrillion-EN | written, reconciled with script.json |
| 4 | ch08 | `smaller_model_won` | 208-hundredTimesSmaller-EN | written, reconciled with script.json |
| 5 | ch02 | `six_cases` | 202-sixCases-EN | written, video rendered |
| 6 | ch09 | `flattery_update` | 209-tooFlattering-EN | written, reconciled with script.json |
| 7 | ch10 | `lost_in_middle` | 210-lostInTheMiddle-EN | written, reconciled with script.json |
| 8 | ch04 | `stop_sign` | 204-stopSign-EN | written, video rendered |
| 9 | ch05 | `two_numbers` | 205-twoNumbers-EN | written, video rendered |
| 10 | ch11 | `five_words` | 211-stepByStep-EN | written, reconciled with script.json |
| 11 | ch12 | `web_page_orders` | 212-hiddenOrders-EN | written, reconciled with script.json |
| 12 | ch13 | `fake_president_call` | 213-notThePresident-EN | written, reconciled with script.json |
| 13 | ch14 | `detectors_human_essays` | 214-humanEssays-EN | written, reconciled with script.json |
| 14 | ch15 | `jackrabbits` | 215-jackrabbits-EN | written, reconciled with script.json |
| 15 | ch16 | `who_gains_most` | 216-newestGainedMost-EN | written, reconciled with script.json |
| 16 | ch17 | `race_without_finishing` | 217-neverFinished-EN | written, reconciled with script.json |
| 17 | ch06 | `grown_not_built` | 206-grownNotBuilt-EN | written, video rendered (Golden Gate material moved to 218) |
| 18 | ch18 | `bridge_inside` | 218-bridgeInside-EN | written, reconciled with script.json |

Card and note counts: run `python3 courses/ai_literacy/build.py` (it prints them per chapter).

Each chapter has a **core** set of 6 to 8 plain cards (the video's idea, its key example and what to do) and a
**go-deeper** set drawn from the notes. Every card carries `"tier": "core"` or `"tier": "deeper"` (README §3.1,
checked by `scripts/validate.py`). `build.py` also enforces the card and note hygiene of the panel read of
15 Dec 2026 (`reads/2026-12-15-deck-words/READ.md`): it fails on yes/no fronts, list-shaped backs, hints that
repeat a word of the answer, "the video" or a chapter reference in the text, "sycophancy", jargon as an answer,
"check it" more than once per chapter, and notes over 4 paragraphs or with a first paragraph over 70 words.

Round 3 (15 Dec 2026, the round 2 re-read and QA in `reads/2026-12-15-deck-words/READ.md`), also enforced by
`build.py`: each core set opens with the video's example, then the idea, with the "what to do" card third at
most; no core card recalls a quote, a speaker or a year; the generic "find and open the source" card is in the
core of `six_cases` only; a hint shares no word (by stem) with its back and holds no number, number word or
quantifier; chunks are pictured, then named "token", and the strawberry split is always `"st", "raw", "berry"`;
a note body names no person, year or paper title: those go in a closing `Sources: ` paragraph with the links.
Near-duplicates were merged (token, fluent and sure-but-wrong, the score-pick-repeat loop, bridge and plant).

All 18 videos are rendered. Chapters 207 to 218 match `motion-factory/projects/<videoId>/script.json` at
content-factory `1fa007d`: every number and example a viewer hears or reads on screen is in the chapter's cards or
notes, in the same words. When a script changes, reconcile the chapter again and refresh `durationSeconds`.

## How to add a chapter

1. Read the video's final text: `motion-factory/projects/<videoId>/index.html` (captions and on-screen
   text) and its script JSON (`script.json` next to it, or `motion-factory/scripts/ai-literacy/<videoId>.json`
   for 201 to 206). The video is the source of truth: reuse its words and numbers.
2. Read every primary source it cites; log each number in `SOURCES.md`.
3. Add `chapters/chNN_<id>.py` (next free NN; never insert in the middle). `core` (6 to 8) and `deeper` card lists,
   10 to 20 cards in all; notes link cards by key (`c0`, `d3`). 2 to 4 notes of
   150 to 400 words, one `externalLinkURL` per note, unique in the deck.
   Set `durationSeconds` to the video's length in whole seconds (rounded), from the last row for that video
   in content-factory `motion-factory/PRODUCTION-LOG.md`.
4. `python3 courses/ai_literacy/build.py && python3 scripts/validate.py && bash scripts/app_decode_check.sh`
5. Update the table above, commit, push.

## Open points for the PR review

- The YouTube descriptions and `script.json` now name the deck "AI Literacy" (content-factory `5f71f0d`).
- The deck is in no collection yet (Explore lists it by category). Adding it to a collection is a
  separate public-words change.
- Chapter `videoURL` stays `null` until each Short is published.
- Chapter 3 (207): "seven times larger" and "four times more code" are confirmed on Meta's Llama 3 blog by QA
  in a browser (PR 12 review); `SOURCES.md` section 7 quotes the sentence.
- Three links refuse scripted checks but open in a browser: the OUP page of the QJE paper (403), the CourtListener
  docket (403 at the end of the run, 200 earlier) and the Meta blog (400).
