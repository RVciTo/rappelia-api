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

content-factory PR 145 could not be opened by copywriter-fr (no GitHub access in the run). The list above comes from
the fact-check notes inside the French scripts: compare it with the PR before the deck is reviewed.
