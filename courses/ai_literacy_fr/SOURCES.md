# French AI Literacy deck: source log

Facts shared with the English deck are logged in `courses/ai_literacy/SOURCES.md`. This file lists only what the
French chapters add or leave out. "Script" is `motion-factory/scripts/ai-literacy/<video>-FR.json` on content-factory
`main`, read on 17 Dec 2026. The quotes were opened by that script's author the same day (its `facts` block);
copywriter-fr did not reopen them, except where noted.

## Added

| Chapter | Fact | Source |
|---|---|---|
| stop_sign | "Exemple contradictoire" is the CNIL's term | https://www.cnil.fr/fr/definition/attaque-par-exemples-contradictoires-adversarial-examples-attack (found by search, 17 Dec 2026) |
| flattery_update | Contested, newer AIs change answer in 58.19% of cases: 43.52% towards a right answer, 14.66% towards a wrong one (43.52 / 58.19 = about three in four) | SycEval, https://arxiv.org/abs/2502.08177, script 209 |
| lost_in_middle | The middle effect is found in all models tested in 2025, strongest up to half the window; LongPiBench is more favourable | https://arxiv.org/abs/2508.07479, script 210 |
| five_words | Small average gain for classic models, marginal or none for reasoning models; many reason by steps unasked | https://arxiv.org/abs/2506.07142, script 211 |
| five_words | Claude 3.7 Sonnet mentions the hint 25% of the time, DeepSeek R1 39%; made-up rationales for wrong answers | https://www.anthropic.com/research/reasoning-models-dont-say-think, script 211 |
| web_page_orders | Prompt injection "unlikely to ever be fully solved", compared with scams | https://openai.com/index/hardening-atlas-against-prompt-injection/, script 212 |
| fake_president_call | Clone heard as the same person about 80% of the time; AI voice identified about 60% of the time; 220 speakers | https://arxiv.org/abs/2410.03791, script 213 |
| detectors_human_essays | 13 public detectors, false positives from 0 to 100%; preprint, no commercial tool | https://arxiv.org/abs/2608.26710, script 214 |
| jackrabbits | 49.9% of new English articles mostly AI-written, Q1 2026 (49.6% a year earlier); 55.4k URLs, three detectors | https://graphite.io/research/ai-now-writes-as-many-online-articles-as-humans-do, script 215 |
| who_gains_most | Novices gain more on simple tasks, mixed evidence on complex ones; lower demand for novice jobs in some studies | https://arxiv.org/abs/2509.15265, script 216 |

## Left out on purpose (in the English deck, dropped or narrowed by the French scripts)

- five_words: "better at math" in general (it is one test), "five words" (false in French), and the advice to type the
  phrase (it adds little on recent models).
- web_page_orders: the chatbot pushing a link, and the name sent out through a link.
- fake_president_call: the voice made "in minutes"; the name of the person fined.
- jackrabbits: "no new human writing" for the printed example (the paper does not say which setting produced it).
- who_gains_most: "use AI to learn from the best" (that assistant was trained on the firm's best agents, a public
  chatbot is not).

Compared with https://github.com/RVciTo/content-factory/pull/145 on 17 Dec 2026 (web-developer): for 209, 211 and 212 the fix1 notes (GPT-4 not ChatGPT-4, thumbs data as a possible cause, rice as one example; the math gain true for one test; OWASP rank instead of the unsourced line, softened detection claim) agree with chapters ch06, ch08 and ch09. PR 145 also fixes 207B, 208B, 217B, 218B: those chapters are not written yet and must be checked against `fix1/` when they are.

## Chapters 14 to 18 (22 Dec 2026, ios-developer)

Scripts read on content-factory `main` on 22 Dec 2026: 206C, and the `fix1` files of 207B, 208B and 217B. Their `facts`
blocks carry the quotes; the sources were not reopened. Other facts come from the English chapters and their log.

| Chapter | Differs from the English deck | Source |
|---|---|---|
| fifteen_trillion | Llama 4, more than 30,000 billion tokens of text, images and video (English: Llama 3, over 15 trillion) | https://ai.meta.com/blog/llama-4-multimodal-intelligence/, script 207 fix1 |
| smaller_model_won | "Preferred", tied to the one test; GPT-4o flattery added | https://openai.com/index/sycophancy-in-gpt-4o/, script 208 fix1 |
| race_without_finishing | Opens on the 2025 chess test (o3: no fair win, board rewritten in 74% of 50 runs) | https://arxiv.org/abs/2502.13295, script 217 fix1 |
| grown_not_built | The flattery pattern is left out, as version C of the video removed it | script 206C |
| bridge_inside | French text of the English chapter; no video | `courses/ai_literacy/chapters/ch18_bridge_inside.py` |
