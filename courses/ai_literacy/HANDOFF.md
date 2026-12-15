# AI Literacy course: handoff

Order: https://github.com/RVciTo/rappelia-api/issues/11 (Hervé, 15 Dec 2026).
Branch `feat/11-ai-literacy-course`. The PR is the deck's preview: **never merge it**
before Hervé validates the public words (merging `main` publishes to every user).

## State (refreshed 15 Dec 2026)

| # | Chapter id | Video | Cards | Notes | Status |
| - | --- | --- | --: | --: | --- |
| 1 | `next_word` | 201-nextWord-EN | 16 | 3 | written, sources checked |
| 2 | `six_cases` | 202-sixCases-EN | 15 | 3 | written, sources checked |
| 3 | `strawberry` | 203-strawberry-EN | 14 | 3 | written, sources checked |
| 4 | `stop_sign` | 204-stopSign-EN | 14 | 3 | written, sources checked |
| 5 | `two_numbers` | 205-twoNumbers-EN | 15 | 3 | written, sources checked |
| 6 | `grown_not_built` | 206-grownNotBuilt-EN | 16 | 4 | written, sources checked |
|   | **Total** | | **90** | **19** | all 20 links return HTTP 200 (15 Dec 2026) |

Chapters 7 to 18 wait on content-factory `courses/ai-literacy/CHAPTERS.md` and
`motion-factory/projects/<id>/script.json`
(https://github.com/RVciTo/content-factory/issues/137). Not pushed as of 06:44 +04 on 15 Dec 2026.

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
