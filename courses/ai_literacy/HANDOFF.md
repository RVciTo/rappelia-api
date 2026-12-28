# AI Literacy course: handoff

Order: https://github.com/RVciTo/rappelia-api/issues/11 (Hervé, 15 Dec 2026).
**The deck is published: any merge to `main` publishes to every user.** A PR is the preview: **never merge it**
before Hervé validates the public words.

## State (refreshed 22 Dec 2026)

The source check and the panel read of 22 Dec 2026 are applied to chapters 19 to 35 (SOURCES.md, last sections).
`build.py` writes `sample_decks.json` only: then run `python3 scripts/build_v2.py`, which writes `sample_decks_v2.json`.
`build.py` now asks 100 words or more of a note (was 150), needs no "what to do" card where the Short gives no tip
(20, 22, 23, 24, 27, 31), and allows years in chapters 23 and 27, whose Shorts state a trend over years.
In the table below, chapters 20, 23, 27 and 31 now follow the C scripts (content-factory `dc707a9`).

Chapters 19 to 35 (English) are built from the B scripts of content-factory `main` at `590d655468ac206ad03e4799cd4884d5c2ada1e5`
(https://github.com/RVciTo/Rappelia/issues/266). Chapters 1 to 18: content-factory `1fa007d`, with 3, 4, 6, 10, 11, 16 and 18
aligned with content-factory PR 145 (see SOURCES.md). The French deck is its own story (rappelia-api issue 17).

Course order follows the chapter map: content-factory `courses/ai-literacy/CHAPTERS.md` on branch
`feat/137-ai-literacy-chapters` (commit `8190a42`, https://github.com/RVciTo/content-factory/issues/137).
Files are numbered in production order (`chNN`), the deck order comes from each chapter's `order`.

| Order | File | Chapter id | Video | Status |
| --: | --- | --- | --- | --- |
| 1 | ch01 | `next_word` | 201-nextWord-EN | written, video rendered |
| 2 | ch03 | `strawberry` | 203-strawberry-EN | written, video rendered |
| 3 | ch07 | `fifteen_trillion` | 207-fifteenTrillionB-EN | written, aligned with PR 145 (B version; A or B pick open, issue 146) |
| 4 | ch08 | `smaller_model_won` | 208-hundredTimesSmallerB-EN | written, aligned with PR 145 (B version; A or B pick open, issue 146) |
| 5 | ch02 | `six_cases` | 202-sixCases-EN | written, video rendered |
| 6 | ch09 | `flattery_update` | 209-tooFlattering-EN | written, aligned with content-factory PR 145 |
| 7 | ch10 | `lost_in_middle` | 210-lostInTheMiddle-EN | written, reconciled with script.json |
| 8 | ch04 | `stop_sign` | 204-stopSign-EN | written, video rendered |
| 9 | ch05 | `two_numbers` | 205-twoNumbers-EN | written, video rendered |
| 10 | ch11 | `five_words` | 211-stepByStep-EN | written, aligned with content-factory PR 145 |
| 11 | ch12 | `web_page_orders` | 212-hiddenOrders-EN | written, aligned with content-factory PR 145 |
| 12 | ch13 | `fake_president_call` | 213-notThePresident-EN | written, reconciled with script.json |
| 13 | ch14 | `detectors_human_essays` | 214-humanEssays-EN | written, reconciled with script.json |
| 14 | ch15 | `jackrabbits` | 215-jackrabbits-EN | written, reconciled with script.json |
| 15 | ch16 | `who_gains_most` | 216-newestGainedMost-EN | written, reconciled with script.json |
| 16 | ch17 | `race_without_finishing` | 217-neverFinishedB-EN | written, aligned with PR 145 (B version; A or B pick open, issue 146) |
| 17 | ch06 | `grown_not_built` | 206-grownNotBuilt-EN | written, video rendered (Golden Gate material moved to 218) |
| 18 | ch18 | `bridge_inside` | 218-bridgeInsideB-EN | written, aligned with PR 145 (B version; A or B pick open, issue 146) |
| 19 | ch19 | `think_longer` | 219-thinkLongerB-EN | written from the B script at content-factory `590d655` |
| 20 | ch20 | `shown_thoughts` | 220-shownThoughtsC-EN | written from the B script at content-factory `590d655` |
| 21 | ch21 | `agent_email_orders` | 221-emailOrdersB-EN | written from the B script at content-factory `590d655` |
| 22 | ch22 | `poison_250` | 222-poison250B-EN | written from the B script at content-factory `590d655` |
| 23 | ch23 | `half_new_articles` | 223-halfNewArticlesC-EN | written from the B script at content-factory `590d655` |
| 24 | ch24 | `collapse_not_destiny` | 224-collapseNotB-EN | written from the B script at content-factory `590d655` |
| 25 | ch25 | `spot_the_deepfake` | 225-deepfakeBlindB-EN | written from the B script at content-factory `590d655` |
| 26 | ch26 | `family_code_word` | 226-codeWordB-EN | written from the B script at content-factory `590d655` |
| 27 | ch27 | `agent_task_length` | 227-agentLengthC-EN | written from the B script at content-factory `590d655` |
| 28 | ch28 | `feel_faster` | 228-feelFasterB-EN | written from the B script at content-factory `590d655` |
| 29 | ch29 | `ai_watermarks` | 229-synthIdMissingB-EN | written from the B script at content-factory `590d655` |
| 30 | ch30 | `ai_search_sources` | 230-wrongSourceB-EN | written from the B script at content-factory `590d655` |
| 31 | ch31 | `ai_energy_per_prompt` | 231-nineSecondsC-EN | written from the B script at content-factory `590d655` |
| 32 | ch32 | `teens_ai_companions` | 232-talkAboutItB-EN | written from the B script at content-factory `590d655` |
| 33 | ch33 | `ai_chats_privacy` | 233-chatsTrainB-EN | written from the B script at content-factory `590d655` |
| 34 | ch34 | `ai_safety_testing` | 234-testedAIB-EN | written from the B script at content-factory `590d655` |
| 35 | ch35 | `ai_agent_shop` | 235-aiShopB-EN | written from the B script at content-factory `590d655` |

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
4. `python3 courses/ai_literacy/build.py && python3 scripts/build_v2.py && python3 scripts/validate.py && bash scripts/app_decode_check.sh`
5. Update the table above, commit, push.

## How to change a published chapter

The app derives a catalog card's id from its position in the deck, so a published card never moves.

- A go-deeper card added to a published chapter goes in that chapter's `added` list, never in `core` or `deeper`,
  as `(position, front, back, hint, link)`. The position is the next free one (the card count `build.py` prints)
  and never changes after the merge. `build.py` puts the card exactly there; later chapters come after it, and
  the build fails on a gap or a clash.
- What this guarantees: in `sample_decks.json` and in the 2.4.x course entry of `sample_decks_v2.json`, every
  published card keeps its position. In the 2.5.0 course entry, positions 0 to 451 and the recap cards (452 to
  468, `at` in `RECAPS` of `scripts/build_v2.py`) stay put; a card at position 452 or more in
  `sample_decks.json` sits 17 places later there.
- What it does not guarantee: nothing stops an edit that adds, removes or reorders cards inside `core` or
  `deeper`, so do not do that on a published chapter.
- A reworded card keeps its position; a copy already on a phone keeps the old words and its progress. If
  `RECAPS` names the old front, update it there.

## Open points for the PR review

- The YouTube descriptions and `script.json` now name the deck "AI Literacy" (content-factory `5f71f0d`).
- The deck is in no collection yet (Explore lists it by category). Adding it to a collection is a
  separate public-words change.
- Chapter `videoURL` stays `null` until each Short is published.
- Chapter 3 (207): "seven times larger" and "four times more code" are confirmed on Meta's Llama 3 blog by QA
  in a browser (PR 12 review); `SOURCES.md` section 7 quotes the sentence.
- Three links refuse scripted checks but open in a browser: the OUP page of the QJE paper (403), the CourtListener
  docket (403 at the end of the run, 200 earlier) and the Meta blog (400).
