# AI Literacy course: handoff

Order: https://github.com/RVciTo/rappelia-api/issues/11 (Hervé, 15 Dec 2026).
Branch `feat/11-ai-literacy-course`. The PR is the deck's preview: **never merge it**
before Hervé validates the public words (merging `main` publishes to every user).

## State (refreshed 15 Dec 2026)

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
| 12 | ch13 | `fake_president_call` | 213 | written, video pending |
| 13 | ch14 | `detectors_human_essays` | 214 | written, video pending |
| 14 | ch15 | `jackrabbits` | 215 | written, video pending |
| 15 | ch16 | `who_gains_most` | 216 | written, video pending |
| 16 | ch17 | `race_without_finishing` | 217 | written, video pending |
| 17 | ch06 | `grown_not_built` | 206-grownNotBuilt-EN | written, video rendered (Golden Gate material moved to 218) |
| 18 | ch18 | `bridge_inside` | 218 | written, video pending |

Card and note counts: run `python3 courses/ai_literacy/build.py` (it prints them per chapter).

"Video pending": the deck follows the map's hook, example and goes-deeper facts. When
`motion-factory/projects/<id>/script.json` lands on `feat/137-ai-literacy-chapters`, reconcile the chapter's
wording and numbers with it, and set `videoId` to the project folder name (for example `207-...-EN`).

## How to add a chapter

1. Read the video's final text: `motion-factory/projects/<videoId>/index.html` (captions and on-screen
   text) and its script JSON (`script.json` next to it, or `motion-factory/scripts/ai-literacy/<videoId>.json`
   for 201 to 206). The video is the source of truth: reuse its words and numbers.
2. Read every primary source it cites; log each number in `SOURCES.md`.
3. Add `chapters/chNN_<id>.py` (next free NN; never insert in the middle). 10 to 20 cards, 2 to 4 notes of
   150 to 400 words, one `externalLinkURL` per note, unique in the deck.
4. `python3 courses/ai_literacy/build.py && python3 scripts/validate.py && bash scripts/app_decode_check.sh`
5. Update the table above, commit, push.

## Open points for the PR review

- The YouTube descriptions (content-factory) call the deck "AI Literacy Essentials", the name of the
  older deck `ai_literacy_essentials`. This deck is "AI Literacy" (`ai_literacy_course`), as ordered. The
  descriptions need the new name before the videos go out.
- The deck is in no collection yet (Explore lists it by category). Adding it to a collection is a
  separate public-words change.
- Chapter `videoURL` stays `null` until each Short is published.
- Chapter 3 (207): "seven times larger" and "four times more code" come from Meta's Llama 3 blog, which this
  session could not open (scripts get HTTP 400). They are in the rendered video, so the deck keeps them,
  attributed to Meta; a reviewer can confirm them at https://ai.meta.com/blog/meta-llama-3/ in a browser.
- Three links refuse scripted checks but open in a browser: the OUP page of the QJE paper (403), the CourtListener
  docket (403 at the end of the run, 200 earlier) and the Meta blog (400).
