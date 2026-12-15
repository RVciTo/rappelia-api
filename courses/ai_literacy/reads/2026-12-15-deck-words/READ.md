# Panel read: AI Literacy deck, chapters next_word and grown_not_built, 2026-12-15, Rappelia panel v1, draft words check (text, no verdict)

Text-only read of the notes and cards of two chapters as a learner meets them after the link under a Short. A draft words check: no BETTER/SAME/WORSE verdict.

| Persona | Would come back tomorrow? | Top blocker |
|---|---|---|
| Isla (core) | Probably no | Jargon before it is explained ("word piece", "token", "sycophantic", "interpretability") and trivia cards (200,000; 300 billion; 4 characters; names, years) |
| Grant (sceptic) | Rebuild in Anki, keep 6 to 8 cards | Card hygiene (multi-fact backs, list card, yes/no, hints that give the answer, near-duplicates) and a thin, partly self-contradicting core explanation (strawberry) |
| Nora (edge) | Probably no | The core words are the hard ones; trivia she fails and feels stupid; walls of numbers and names |

**Must fix (shared by two or three readers):**
- Card count and kind (3 of 3): split each chapter into a core set of 6 to 8 plain cards on the idea and the action, and a go-deeper set tied to the notes. Cut number, year, name and quote-recital trivia from the core set.
- Card hygiene (3 of 3): one fact per back; no list cards; no yes/no cards; no hint that gives the answer; no card about a video prop ("the bars on screen", "the small print", "the video's hook"); merge near-duplicates (fluent / fluently wrong / polish; score-pick-repeat; could-not-will).
- Jargon (3 of 3): define "word piece" before using it; "flattery" not "sycophancy"; "a pattern inside the AI" before "feature"; "interpretability" only after its plain meaning, never as an answer to recall.
- Notes (3 of 3): plain first paragraph, 3 short paragraphs at most before any citation; no "the video says", no internal references ("the blog post behind this chapter", "see the chapter ..."); "check it" once per chapter, not five times; cut generic "why this matters" paragraphs.
- Accuracy (Grant, Isla): strawberry explanation must not contradict itself (" strawberry" as one token); say tokenization is the likely cause, not the settled one; "usually" gets one plain line on sampling; the opacity card ("grown, not built suggests you check") is a non sequitur: you check because errors happen.

**Sceptic and edge blockers (information, no vote):** Grant: single-vendor sources per chapter (OpenAI, Anthropic), no independent view; 2020 to 2024 evidence in a 2026 course; check the 60 Minutes interviewer credit against the CBS transcript. Nora: wants a Dutch option.


## Round 2 re-read (head 566ec67), same three readers, text, no verdict

| Persona | Back tomorrow? | Top blocker now |
|---|---|---|
| Isla (core) | Maybe, 40/60 against (was: probably no) | Card 1 is a definition quiz on "word piece"; chapter 2 core is CEO quote recall |
| Grant (sceptic) | Keep about 10 of 32 (was 6 to 8) | Chapter 2 overstates the metaphor; a third of hints give the answer; near-duplicates |
| Nora (edge) | Probably not | "Word piece" is the foundation and never pictured; the useful card comes last |

QA on the same head: 8 of 30 sampled hints give the answer (https://github.com/RVciTo/rappelia-api/pull/12#issuecomment-7725485213).

**Round 3 must fix (shared):**
- Core order (Isla, Nora): open each chapter's core set with the concrete example the viewer remembers (strawberry has three r's, the chatbot said two; Paris), then the idea, and put the "what to do" card third at most.
- Chapter 2 core and any chapter built on a quote (3 of 3): no "according to X" or "who said" core cards; test the idea, not the quote. Quote cards go to deeper or are cut.
- Hints (Grant, QA): no hint may contain the answer or a paraphrase of it (examples in QA's comment). Scan the whole deck; build.py rejects a hint that shares a content word or number with the back.
- Near-duplicates (3 of 3): word piece / token as one card; fluent / sure-but-wrong as one; the score-pick-repeat loop as one or two; bridge / plant as one; the "check it" card once in the course core, not in every chapter.
- Core term (Isla, Nora; Grant notes "WordPiece" is a real tokenizer name): picture it before naming it ("chatbots read text in chunks, not letters: 'strawberry' can be 'st', 'raw', 'berry'"), then name it "token" once; one spelling of the strawberry split everywhere.
- Notes (3 of 3): names, years and paper titles move to a "Sources" line at the end of each note, with links; the body stays plain.
- Overstatement (Grant; Isla on chapter 2): "doesn't look up" becomes "on its own, it doesn't look up" (tools and search exist); "says nothing about accuracy" becomes "is not proof"; the bridge card keeps the CEO's comparison but says the architecture and training are designed and the learned part is grown; "no one can point to the part" is softened to match the circuit-tracing work cited.

**Still stands (information):** Grant wants logits, sampling names, RLHF and sparse autoencoders named (kept out of the core on purpose, may go in deeper notes); more independent and sceptical sources on interpretability; model-specific facts will date. Nora wants Dutch.
