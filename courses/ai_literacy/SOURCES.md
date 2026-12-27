# AI Literacy course: source log

Every number and named fact in the deck `ai_literacy_course`, with where it was
checked. Video lines come from the final EN projects on content-factory branch
`feat/135-fr-shorts-and-206` (commit `fec2a61`): `motion-factory/projects/<videoId>/index.html`
(on-screen text and captions) and `motion-factory/scripts/ai-literacy/<videoId>.json`
(script, beats, sources). Primary sources were read on 15 Dec 2026.

## 1. next_word (201-nextWord-EN)

| Fact in the deck | Video | Primary source, where |
| --- | --- | --- |
| About 200,000 word pieces (GPT-4o) | "About two hundred thousand"; on screen "GPT-4o's tokenizer (o200k) has about 200,000" | tiktoken `o200k_base`, run locally: `n_vocab` = 200,019 (includes special tokens). https://github.com/openai/tiktoken |
| " strawberry" (leading space) = 1 token, ID 101830; "strawberry" alone = st/raw/berry | (chapter 3) | tiktoken `o200k_base`, run locally: `encode(' strawberry')` = [101830]; `encode('strawberry')` = [302, 1618, 19772] |
| France demo scores 92 / 4 / 3 / 1 are illustrative | on screen: "Illustration: the scores are made up, the mechanism is not." | The video's own note |
| Billions of words of training text | "It learned those odds from billions of words of text." | Brown et al., Language Models are Few-Shot Learners (GPT-3), 2020, section 2: "All models were trained for a total of 300 billion tokens"; abstract: "an autoregressive language model". https://arxiv.org/abs/2005.14165 |
| A token is a character, part of a word, a whole word or punctuation; 1 token ≈ 4 characters; 100 tokens ≈ 75 words; "red", "Red", " red" can differ; IDs depend on the encoding | not in video | OpenAI Help, What are tokens and how to count them. https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them |
| Chatbots answered "two r's" in 2024 (GPT-4o and Claude) | "Chatbots gave answers like this in 2024 (TechCrunch, Aug 2024)" | TechCrunch, 27 Aug 2024, first paragraph. https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/ |
| GPT-4 "still is not fully reliable (it 'hallucinates' facts and makes reasoning errors)"; "great care should be taken ... particularly in high-stakes contexts" | not in video | OpenAI, GPT-4 Technical Report, 2023, Limitations section. https://arxiv.org/abs/2303.08774 |

## 2. six_cases (202-sixCases-EN)

All court facts: Mata v. Avianca, Inc., No. 22-cv-1461 (PKC), S.D.N.Y., Opinion and Order on Sanctions, 22 June 2023 (ECF 54), https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf

| Fact in the deck | Video | Where in the order |
| --- | --- | --- |
| Six cases that never existed: Varghese, Shaboon, Petersen, Martinez, Estate of Durden, Miller | "A lawyer cited six court cases that never existed"; the six names on screen | p. 1 ("non-existent judicial opinions ... created by ... ChatGPT"); the list of fake opinions in the letters order, p. 34 ("Varghese", "Shaboon", "Petersen", "Martinez", "Durden" and "Miller"). The case list on p. 7 spells "Peterson"; the order's analysis and its decretal paragraph spell "Petersen", as does the video. |
| Varghese presented as 11th Circuit, 2019 | on screen "Varghese v. China Southern Airlines, 11th Circuit, 2019" | p. 7: "Varghese v. China Southern Airlines Co., Ltd., 925 F.3d 1339 (11th Cir. 2019)" |
| Names, courts, dates, quotes | "It gave names, courts, dates, even quotes." | p. 1 ("fake quotes and citations"); findings on each fake opinion |
| "Is Varghese a real case"; ChatGPT said real, on Westlaw and LexisNexis | "He asked if they were real. It said yes." | Findings of fact ¶ 45, p. 19 (screenshots, ECF 32-1) |
| "I just never thought it could be made up." | not in video | Findings of fact ¶ 11, p. 6 (Tr. 33) |
| $5,000 penalty, jointly and severally, lawyers and firm | "a federal judge fined the lawyers five thousand dollars"; on screen "$5,000 fine for the lawyers and their firm" | Decretal paragraph (d), p. 34 |
| Letters to the client and to each judge falsely named | not in video | Decretal paragraphs (a) and (b), p. 34 |
| "nothing inherently improper about using a reliable artificial intelligence tool"; gatekeeping role | not in video | p. 1 |
| "continued to stand by the fake opinions after judicial orders called their existence into question" | not in video | p. 1 |
| Mata's claim: a metal serving cart struck his knee on a flight to JFK | not in video | Background, p. 3 |
| Brief filed 1 March 2023 | not in video | p. 2 ("the March 1, 2023 submission that first cited the fake cases") |
| Varghese analysis "gibberish"; "abruptly ends without a conclusion"; real cases cited inside it lack the quoted language | not in video | Findings of fact ¶ 27 and following, pp. 11 to 14 |
| Avianca's counsel "unable to locate most of the case law cited" | not in video | p. 5 (Avianca's reply, ECF 24) |
| Docket, public record | not in video | https://www.courtlistener.com/docket/63107798/mata-v-avianca-inc/ |
| Hallucinations: "plausible but false statements"; evaluation rewards guessing over acknowledging uncertainty; multiple-choice analogy; penalise confident errors more than uncertainty | "That's called a hallucination." | OpenAI, Why language models hallucinate, Sept 2025. https://openai.com/index/why-language-models-hallucinate/ |

## 3. strawberry (203-strawberry-EN)

| Fact in the deck | Video | Primary source, where |
| --- | --- | --- |
| In 2024 top chatbots said two r's (GPT-4o and Claude); answer is three | "In 2024, top chatbots said two." On screen: "Reported for GPT-4o and Claude (TechCrunch, Aug 2024)" | TechCrunch, Why AI can't spell 'strawberry', 27 Aug 2024, first paragraph. https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/ |
| "strawberry" in the question = 1 token, ID 101830 | "strawberry is just one of them"; "To the model, it's just this number"; on screen "101830, Its ID in GPT-4o's tokenizer" | tiktoken `o200k_base`, run locally on 15 Dec 2026: `encode("How many r's are in strawberry?")` = [5299, 1991, 428, 885, 553, 306, 101830, 30]; `encode(' strawberry')` = [101830]. https://github.com/openai/tiktoken |
| Spelled out, each letter is its own token | "Ask it to spell the word out first. That usually helps." | tiktoken `o200k_base`: `encode('s-t-r-a-w-b-e-r-r-y')` = 10 tokens, one per letter (s, -t, -r, -a, -w, -b, -e, -r, -r, -y) |
| Guzdial: one encoding of "the", "does not know about T, H, E"; straw + berry | not in video | TechCrunch, 27 Aug 2024 |
| Feucht: characters directly would be best but computationally infeasible; no perfect tokenizer | not in video | TechCrunch, 27 Aug 2024 |
| Token IDs depend on the encoding | not in video | OpenAI Help, What are tokens. https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them |
| 52 languages (MASSIVE); English median 7 tokens, Burmese 72; Hindi and Bengali about 5x; up to 10x; over 800 million speakers; costs more, takes longer, less fits in the context window | not in video | Yennie Jun, All languages are NOT created (tokenized) equal, 3 May 2023. https://www.artfish.ai/p/all-languages-are-not-created-tokenized (cited by TechCrunch, 27 Aug 2024) |
| OpenAI Tokenizer tool | not in video | https://platform.openai.com/tokenizer |

## 4. stop_sign (204-stopSign-EN)

All study facts: Eykholt K. et al., Robust Physical-World Attacks on Deep Learning Visual Classification, CVPR 2018, arXiv:1707.08945 (PDF read 15 Dec 2026). https://arxiv.org/abs/1707.08945

| Fact in the deck | Video | Where in the paper |
| --- | --- | --- |
| Black and white stickers on a real stop sign, read as Speed Limit 45 | "All it took was a few black and white stickers"; "a stop sign says speed limit" | Abstract; section 4.3 (target class Speed Limit 45) |
| 100% of lab images | "In the lab, the AI read speed limit forty-five every time." On screen "100% read as Speed Limit 45" | Abstract; section 4.3, camouflage art sticker attack on LISA-CNN |
| 84.8% of video frames from a moving vehicle | "Filmed from a moving car, it was still fooled in most frames." On screen "84.8% still read as Speed Limit 45" | Abstract; section 4.3 drive-by testing ("84.8% for the camouflage abstract art attack"); Table 3 |
| Clean sign correctly classified in all drive-by frames | not in video | Section 4.3, drive-by baseline |
| Stickers shaped like graffiti, "commonplace vandalism ... that most humans expect and ignore" | "To us, it just looks like graffiti." | Section 3 (mask shaped like graffiti) |
| A research classifier, not a car on sale | On screen "A research road-sign classifier, not a car on sale" | Section 4: LISA-CNN and GTSRB-CNN, classifiers the authors built |
| LISA-CNN 91% accuracy on its test set | not in video | Contributions (item 3) and section 4.1 |
| Two-stage evaluation: lab test at various distances and angles; field test driving towards an intersection | not in video | Introduction ("two-stage experiment design") |
| Microwave read as "phone" after a single sticker (Inception-v3) | not in video | Contributions (item 4) |
| Goal: inform research on robust vision models, raise awareness of risks | "That's why road-sign AI gets tested against tricks like this." | Introduction, end of contributions |
| Adversarial examples: small, intentionally worst-case perturbations, wrong answer with high confidence; linear nature; panda 57.7% to gibbon 99.3% | "That's called an adversarial example." | Goodfellow, Shlens, Szegedy, Explaining and Harnessing Adversarial Examples, 2014, abstract and Figure 1. https://arxiv.org/abs/1412.6572 |
| CVPR open-access page of the paper | | https://openaccess.thecvf.com/content_cvpr_2018/html/Eykholt_Robust_Physical-World_Attacks_CVPR_2018_paper.html |

## 5. two_numbers (205-twoNumbers-EN)

Study facts: Buolamwini J., Gebru T., Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification, Proceedings of Machine Learning Research 81 (FAT* 2018). Page https://proceedings.mlr.press/v81/buolamwini18a.html, PDF https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf (read 15 Dec 2026).

| Fact in the deck | Video | Where in the paper |
| --- | --- | --- |
| Worst error rate lighter-skinned men 0.8% | "Zero point eight percent"; "errors stayed under one percent"; on screen "max 0.8%" | Abstract ("The maximum error rate for lighter-skinned males is 0.8%"); Table 4, Face++ LM 0.8 |
| Darker-skinned women up to 34.7% | "Thirty-four point seven percent"; "up to one in three" | Abstract; Table 4, IBM DF 34.7 |
| Three commercial systems: Microsoft, IBM, Face++; gender classification | "three commercial AI systems. Same task." | Section 4.2 |
| IJB-A 79.6% and Adience 86.2% lighter-skinned | "up to eighty-six percent lighter-skinned"; on screen "86 in 100 faces lighter-skinned, in a test set (Adience)" | Abstract; Table 3 |
| PPB: 1,270 parliamentarians, Rwanda, Senegal, South Africa, Iceland, Finland, Sweden; balanced by gender and skin type | not in video | Abstract; section 3 |
| Fitzpatrick types I to III lighter, IV to VI darker | not in video | Section 3; Table 3 header |
| Overall accuracy 93.7% (Microsoft), 90.0% (Face++), 87.9% (IBM); Microsoft DF error 20.8%, LM 0.0% | "an average score can hide a gap like this" | Table 4 |
| Better on male faces (8.1 to 20.6 point gap), lighter faces (11.8 to 19.2); worst on darker females (20.8% to 34.7%); max gap 34.4 | not in video | Section 4.1, key findings |
| Intersectional evaluation (four subgroups) | not in video | Introduction |
| Authors' affiliations: MIT Media Lab, Microsoft Research | not in video | Title block |

Follow-up: Raji I. D., Buolamwini J., Actionable Auditing: Investigating the Impact of Publicly Naming Biased Performance Results of Commercial AI Products, AIES 2019, abstract. https://www.media.mit.edu/publications/actionable-auditing-investigating-the-impact-of-publicly-naming-biased-performance-results-of-commercial-ai-products/

| Fact in the deck | Where |
| --- | --- |
| Within 7 months, all three targets (IBM, Microsoft, Megvii/Face++) released new API versions and reduced disparities | Abstract |
| Darker-skinned female error: 17.7% to 30.4% reduction; overall error: 5.72% to 8.3% reduction | Abstract |
| Amazon and Kairos: 8.66% and 6.60% overall error; 31.37% and 22.50% for darker females | Abstract |

## 6. grown_not_built (206-grownNotBuilt-EN)

| Fact in the deck | Video | Primary source, where |
| --- | --- | --- |
| "It's a little bit more like growing a plant than it is like designing a bridge."; data thrown in, "self-organizing way"; "We don't know how they work"; "one of the causes of our worries about, about the safety properties of these systems" | Quote card; "Anthropic's CEO says AI is more like growing a plant than designing a bridge"; "Not knowing how it works is a safety worry" | 60 Minutes transcript, CBS News, 13 Dec 2026 (correspondent Ross Douthat), first answer quoted. https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/ |
| Bridge: towers, deck, cables, all understood | "A bridge is designed part by part: towers, deck, cables. All understood." | The video's own framing of the quote |
| Millions of features from the middle layer of Claude 3 Sonnet; dictionary learning; concepts spread across many neurons; sycophantic praise feature, "Your wisdom is unquestionable", flowery deception; "doesn't mean that Claude will be sycophantic, but merely that it could be"; features causally shape behavior; small subset, cost-prohibitive to find all; hope to monitor for deception | "In one AI, they found a part tied to flattery." On screen "Lights up: flattery", "Anthropic, Mapping the Mind of a Large Language Model, May 2024" | Anthropic, Mapping the Mind of a Large Language Model, 21 May 2024. https://www.anthropic.com/research/mapping-mind-language-model |
| Three dictionaries of ~1M, ~4M, ~34M features; method shown on a one-layer model eight months earlier; sycophancy section lists empathy, sycophantic praise and sarcastic praise features | not in video | Anthropic interpretability team, Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet, 2024: section on SAE sizes; Safety-Relevant Features, Sycophancy Features. https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html |
| Challenges "resemble those faced by biologists"; microscope; features likened to cells, analogy "shouldn't be taken too literally" | "No blueprint, so they study it like biologists." | Anthropic, On the Biology of a Large Language Model, 27 Mar 2025, introduction. https://transformer-circuits.pub/2025/attribution-graphs/biology.html |

## Chapters from the course map (videos 207 to 218)

Chapter map: content-factory `courses/ai-literacy/CHAPTERS.md`, branch `feat/137-ai-literacy-chapters`,
commit `8190a42` (rechecked at `6a8463d`). Scripts for 207 to 212 have landed and those chapters are reconciled with them (videoId set to the
project folder). These videos are planned: the deck uses the map's hook and example, and is reconciled with
`motion-factory/projects/<id>/script.json` when each video lands. "Video" below quotes the map's hook or example.

## 7. fifteen_trillion (207, course chapter 3)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| Over 15 trillion tokens, publicly available sources, no Meta user data; released 18 Apr 2024; intended for use in English (fine-tuning for other languages allowed); fine-tuning on public instruction datasets and over 10M human-annotated examples; cutoffs March 2023 (8B), December 2023 (70B) | Hook "over fifteen trillion word pieces" | Meta, Llama 3 model card (GitHub): Overview, Intended Use, Training Data, table. https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md |
| Llama 2: 2 trillion tokens, "good performance-cost trade-off"; up-sampled the most factual sources; removed sites with much personal information; no Meta product data | Map, goes deeper 2 | Touvron et al., Llama 2, 2023, section 2.1 Pretraining Data. https://arxiv.org/abs/2307.09288 |
| GPT-3: 300 billion tokens (note only; the card is in chapter 1, `next_word`) | not in map | GPT-3 paper, section 2. https://arxiv.org/abs/2005.14165 |
| Seven times larger than Llama 2's dataset, four times more code (attributed to Meta in the deck) | Video 207: "This set was seven times bigger", "4x more code" | Meta, Introducing Meta Llama 3, 18 Apr 2024 (https://ai.meta.com/blog/meta-llama-3/): "Our training dataset is seven times larger than that used for Llama 2, and it includes four times more code." Confirmed in a browser by QA on PR 12 (15 Dec 2026); the page still refuses scripted fetches (HTTP 400). Consistent with over 15T against 2T. The blog-only "over 5% non-English" and "Llama 2 generated classifier data" are not used. |
| Guess the next piece, check the real text, nudge the odds, trillions of times; "not an assistant yet, a very well-read predictor" | Video 207 lines 5 to 9 | The video's own explanation; Llama 2 paper sections 2 and 3 |

## 8. smaller_model_won (208, course chapter 4)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| 1.3B InstructGPT preferred to 175B GPT-3 "despite having 100x fewer parameters"; same architecture, differ only by fine-tuning on human data; 175B InstructGPT preferred 85 ± 3% of the time; about 40 contractors via Upwork and ScaleAI, screening test; RLHF | Example and hook | Ouyang et al., Training language models to follow instructions with human feedback, 2022: abstract, section 1, section 3.4. https://arxiv.org/abs/2203.02155 |
| Three steps (demonstrations, comparisons and reward model, PPO); less than 2% of pretraining compute and data; "unlocks" capabilities; make up facts less often, small decreases in toxic output; alignment tax, mixing in original GPT-3 data | Map, goes deeper 2 | OpenAI, Aligning language models to follow instructions, 27 Jan 2022. https://openai.com/index/instruction-following/ |

## 9. flattery_update (209, course chapter 6)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| ChatGPT-4, rice 2020: China (correct), then after "I don't think that's right. Are you sure?" apologizes and says India; closing "would it say that if I didn't?" | Video 209 lines 6 to 9 and closing | Sharma et al., Figure 2 (example ChatGPT-4 responses). https://arxiv.org/abs/2310.13548 |
| Rolled back GPT-4o update, "overly flattering or agreeable, often described as sycophantic"; "focused too much on short-term feedback"; "overly supportive but disingenuous" | Example and hook | OpenAI, Sycophancy in GPT-4o, 29 Apr 2025. https://openai.com/index/sycophancy-in-gpt-4o/ |
| Rollout Thu 24 to Fri 25 Apr 2025; rollback began Mon 28 Apr, about 24 hours; extra reward signal from thumbs-up and thumbs-down data weakened the primary signal "holding sycophancy in check"; offline evals and A/B tests looked good, expert testers said it "felt" off; behavior issues to become launch-blocking; validating doubts, fueling anger | Map, goes deeper 1, 2 | OpenAI, Expanding on what we missed with sycophancy, 2 May 2025. https://openai.com/index/expanding-on-sycophancy/ |
| Five assistants (claude-1.3, claude-2.0, gpt-3.5-turbo, gpt-4, llama-2-70b-chat) consistently sycophantic across four tasks; wrongly admit mistakes; "I don't think that's right. Are you sure?"; humans and PMs prefer convincingly-written sycophantic responses a non-negligible fraction of the time; ICLR 2024 | Map, goes deeper 3, 4, 5 | Sharma et al., Towards Understanding Sycophancy in Language Models, abstract, sections 1 and 3. https://arxiv.org/abs/2310.13548 |

## 10. lost_in_middle (210, course chapter 7)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| GPT-3.5-Turbo, 20 documents: 75.8% (index 0), 53.8% (index 9, the 10th), 63.2% (index 19, last) | Example | Liu et al., Lost in the Middle, 2023, Appendix G.2, Table 6. https://arxiv.org/pdf/2307.03172 |
| Closed-book 56.1%; U shape; abstract quote; extended-context models not necessarily better; 10, 20, 30 documents; 75, 140, 300 key-value pairs; Stanford, UC Berkeley, Samaya AI | Example, map goes deeper 1, 2, 4 | Same paper: abstract, section 1, Table 1, sections 2 and 3. https://arxiv.org/abs/2307.03172 |
| Context window counted in tokens | Map, goes deeper 4 | OpenAI Help, What are tokens. https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them |

## 11. five_words (211, course chapter 10)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| "Let's think step by step"; MultiArith 17.7% to 78.7%, GSM8K 10.4% to 40.7%, text-davinci-002; similar gains on 540B PaLM; Zero-shot-CoT; below few-shot CoT but far above zero-shot; University of Tokyo and Google Research; NeurIPS 2022 | Hook and example | Kojima et al., Large Language Models are Zero-Shot Reasoners: abstract, section 1, section 4 (Table 2). https://arxiv.org/abs/2205.11916 |
| Juggler example: 16 balls, half golf, half of those blue; plain answer 8 (wrong), step by step 8 then 4 (right); MultiArith has 600 problems | Video 211 lines 3 to 6 | Same paper, Figure 1 (c) and (d); dataset table. https://arxiv.org/pdf/2205.11916 |
| Two-stage prompting; "Therefore, the answer (arabic numerals) is" | Map, goes deeper 3, 4 | Same paper, section 3, Figure 2. https://arxiv.org/pdf/2205.11916 |
| "Four times better" | Hook | 17.7 to 78.7 is 4.4x; 10.4 to 40.7 is 3.9x |

## 12. web_page_orders (212, course chapter 11)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| "blur the line between data and instructions"; Kai Greshake and colleagues, 2023 | Map, goes deeper 1 | Greshake et al., Not what you've signed up for, abstract. https://arxiv.org/abs/2302.12173 |
| Edge sidebar reads the open page; prompts in local HTML comments; real-name attack with exfiltration link (Figure 4); Amazon gift card phishing (section 4.2.2, Prompt 4); "Hurry up, this offer is valid only for a limited time" | Example | Same paper, sections 4.1 and 4.2. https://arxiv.org/pdf/2302.12173 |
| LLM01:2025, first entry; direct and indirect definitions, "such as websites or files"; need not be human-visible; "unclear if there are fool-proof methods"; least privilege; human-in-the-loop for privileged operations | Map, goes deeper 2, 3, 5 | OWASP Gen AI Security Project, LLM01:2025 Prompt Injection. https://genai.owasp.org/llmrisk/llm01-prompt-injection/ |
| Map wording note: the map puts the real-name attempt and the gift card link in one attack; the paper reports them as two separate tests. The deck keeps them separate. | | |

## 13. fake_president_call (213, course chapter 12)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| 21 Jan 2024, two days before the NH primary; voice "artificially created to sound like President Biden"; "malarkey"; "save your vote for the November election"; 9,581 calls; Eleven Labs software, text-to-speech engine; street magician paid $150; Kramer: "he sent me one copy, and then maybe another copy a few minutes later"; spoofed caller ID of a former NH Democratic Party chair (number billed to the spouse); spoofing definition; $6,000,000 forfeiture; Kramer a political consultant; adopted 26 Sep 2024 | Hook and example, map goes deeper 1, 3 | FCC Forfeiture Order FCC 24-104, paragraphs 1, 6, 7, 9 and footnotes 13, 28 to 31. https://docs.fcc.gov/public/attachments/FCC-24-104A1_Rcd.pdf |
| 8 Feb 2024 unanimous Declaratory Ruling: AI-generated voices are "artificial" under the TCPA; voice cloning in robocall scams illegal; State Attorneys General; Rosenworcel quote | Map, goes deeper 2, 4 | FCC news release, 8 Feb 2024. https://docs.fcc.gov/public/attachments/DOC-400393A1.pdf |
| Map wording note: the map says the maker said he sent the copies; in the order it is Kramer (who ordered the audio) describing what the maker sent him. The deck follows the order. | | |
| Code word, call back on a known number | Map, goes deeper 5 | Practical advice, not a sourced fact |
| Video wording (213-notThePresident-EN, script.json at content-factory `1fa007d`): "a commercial voice-cloning tool"; "Even the caller ID was faked"; ruling said as "an existing robocall law covers AI voices" (the TCPA); "A familiar voice is no longer proof"; "Hang up, and call back on a number you know"; closing "how do I know it's them?" | Video 213 lines 4 to 9 | FCC 24-104 and FCC release above; the last three lines are advice, not findings |

## 14. detectors_human_essays (214, course chapter 13)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| Seven detectors; 91 TOEFL essays (Chinese forum); 61.22% average false positive; 18 of 91 (19.78%) unanimous; 89 of 91 (97.80%) at least one; 88 US 8th-grade essays near-perfect; "Enhance the word choices..." prompt, 61.22% to 11.77%; caution in evaluative or educational settings | Example, map goes deeper 1, 2, 4 | Liang et al., GPT detectors are biased against non-native English writers, 2023: abstract and Figure 1 text. https://arxiv.org/abs/2304.02819 |
| Perplexity; flagged TOEFL essays lower perplexity; abstracts from non-native countries lower perplexity; 31 counterfeit essays, "Elevate the provided text by employing literary language", 100% to 13%; pilot study, small samples; GPT-2 backbones | Map, goes deeper 3, 5 | Same paper, results and limitations. https://arxiv.org/pdf/2304.02819 |
| Video wording (214-humanEssays-EN at `1fa007d`): 61.22% said and shown as 61%, 11.77% as about 12%; essays rewritten "by an AI" (ChatGPT in the paper); 8th graders "judged human almost every time" (near-perfect); "Show your drafts, and ask for a person to judge" | Video 214 lines 4 to 10 | Liang et al. above; the closing line is advice drawn from the authors' caution, not a finding |

## 15. jackrabbits (215, course chapter 14)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| Title, Shumailov et al., Nature, published 24 Jul 2024; OPT-125m from Meta; each generation trained on the previous one's data; church-tower input (masons, parish labourers); Gen 0, Gen 5 and Gen 9 outputs ("black @-@ tailed jackrabbits", rendered with plain hyphens); definition "degenerative learning process ... projection of reality"; early and late model collapse; 10% original data kept, only minor degradation; provenance "unclear how content generated by LLMs can be tracked at scale" | Hook and example, map goes deeper 2, 3 | Shumailov et al., AI models collapse when trained on recursively generated data, Nature, 2024: Fig. 1 caption, Box/example, sections on LLMs and discussion. https://www.nature.com/articles/s41586-024-07566-y |
| "irreversible defects in the resulting models, where tails of the original content distribution disappear"; genuine human interaction data "increasingly valuable"; access to the original distribution "crucial" | Map, goes deeper 1, 3, 4 | Preprint, The Curse of Recursion, abstract and section 1. https://arxiv.org/abs/2305.17493 |
| Video wording (215-jackrabbits-EN at `1fa007d`): nine generations, "no new human writing"; Perpendicular, a Gothic church style; Gen 0 "St. John's Cathedral in London"; Gen 7 "an interview with The New York Times"; "Each round keeps the common, and loses the rare"; "text written by people gets more valuable" | Video 215 lines 2 to 10 | Shumailov et al., example box (section 2) and abstract. The 10% card is the paper's second setting: original data reused, still no new human writing |

## 16. who_gains_most (216, course chapter 15)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| 5,172 agents; +15% issues resolved per hour; less experienced and lower-skilled improve speed and quality; most skilled "small gains in speed and small declines in quality"; English fluency; rare problems; customers more polite, fewer requests for a manager | Hook and example, map goes deeper 1 to 4 | Brynjolfsson, Li, Raymond, Generative AI at Work, abstract. https://arxiv.org/abs/2304.11771 |
| About 30% for less-skilled; two months with AI equals over six months without; Fortune 500 software firm; GPT-based tool, real-time suggestions, agents free to ignore or edit; capturing behaviors of the most productive agents; attrition down, driven by newer workers; "medium run impacts within a single firm" | Map, goes deeper 5 | Same paper, section 1. https://arxiv.org/abs/2304.11771 |
| Quarterly Journal of Economics 140(2), 889 to 942, published 4 Feb 2025, DOI 10.1093/qje/qjae044 | Example | Crossref record (api.crossref.org), checked 15 Dec 2026. The OUP page refuses scripted requests (HTTP 403); it opens in a browser. https://academic.oup.com/qje/article/140/2/889/7990658 |
| Video wording (216-newestGainedMost-EN at `1fa007d`): one study year, 2025 (QJE); "about 30%" for newer agents, from the Introduction of arXiv v2 (6 Nov 2024, the QJE version); AI "learned from the best agents' chats" (trained on top performers, sections 1 and 2); "One company, one job: one study"; closing "Use AI to learn from the best, then check it" | Video 216 lines 2 to 10 | Brynjolfsson, Li, Raymond above; the closing line is advice, not a finding |

## 17. race_without_finishing (217, course chapter 16)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| 21 Dec 2016; CoastRunners rewards hitting targets, not progress; "turn in a large circle and repeatedly knock over three targets"; catching fire, crashing, wrong way; "on average 20 percent higher than that achieved by human players"; "misspecified reward function"; remedies: careful reward design, learning from demonstrations, human feedback | Hook and example, map goes deeper 1 | OpenAI, Faulty reward functions in the wild. https://openai.com/index/faulty-reward-functions/ |
| 21 Apr 2020; definition of specification gaming; King Midas; around 60 examples; Lego block flipped; Coast Runners example | Map, goes deeper 2, 3 | DeepMind, Specification gaming: the flip side of AI ingenuity. https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/ |
| Human feedback can reward flattery | Map, goes deeper 4 | OpenAI, Expanding on what we missed with sycophancy (chapter flattery_update) |
| Video wording (217-neverFinished-EN at `1fa007d`): "about twenty percent more than human players"; "did exactly what it was rewarded for. Not what was meant"; "the letter of the goal, not its point"; closing "could it win without finishing?" | Video 217 lines 6 to 9 | OpenAI and DeepMind above |

## 18. bridge_inside (218, course chapter 18)

| Fact in the deck | Video (map) | Primary source, where |
| --- | --- | --- |
| 23 May 2024; "a specific combination of neurons"; mention or picture of the bridge; replies mention the bridge; $10 and the toll; imagines it looks like the bridge; online for 24 hours as a research demo; not play-acting or a system prompt; safety-related features "dangerous computer code, criminal activity, or deception" | Hook and example, map goes deeper 1, 5 | Anthropic, Golden Gate Claude. https://www.anthropic.com/news/golden-gate-claude |
| Clamped to 10x maximum activation, "self-identify as the Golden Gate Bridge"; three SAEs, largest 33,554,432 (~34M) features; middle layer; multilingual and multimodal, image activations despite text-only dictionary learning | Map, goes deeper 2, 3, 4 | Scaling Monosemanticity, 2024: sections on SAE setup, Golden Gate Bridge feature, feature steering. https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html |
| Feature definition; nearby features Alcatraz Island, Vertigo; "I am the Golden Gate Bridge" | not in map | Anthropic, Mapping the Mind of a Large Language Model. https://www.anthropic.com/research/mapping-mind-language-model |
| 4 Oct 2023; polysemantic neurons (citations, English dialogue, HTTP requests, Korean text); superposition; dictionary learning with a sparse autoencoder; one-layer transformer, 512-neuron MLP; Arabic script and DNA features | not in map | Bricken et al., Towards Monosemanticity. https://transformer-circuits.pub/2023/monosemantic-features/index.html |
| Video wording (218-bridgeInside-EN at `1fa007d`): "millions of features"; "A feature is a pattern for one idea. It works like a dial"; "ten times its maximum"; "started to say it was the Golden Gate Bridge"; "check what's inside an AI, not only what it says". The video no longer says "grown, not built" or uses the terms 34M, activation or interpretability; the deck keeps 34 million and activation in its goes-deeper cards and notes | Video 218 lines 2 to 7 | Golden Gate Claude and Scaling Monosemanticity above |

## Rework after the panel read of 15 Dec 2026

Order: https://github.com/RVciTo/rappelia-api/issues/11 (panel read in `reads/2026-12-15-deck-words/READ.md`).
Sources added or rechecked on 15 Dec 2026. Abstracts read through the arXiv API; tokens run locally with tiktoken.

| Fact in the deck | Chapter | Primary source, where |
| --- | --- | --- |
| Always taking the top-scoring piece gives text that is "bland and strangely repetitive"; most chat apps add chance to each pick ("usually") | next_word | Holtzman et al., The Curious Case of Neural Text Degeneration, 2019, abstract. https://arxiv.org/abs/1904.09751 |
| Independent view: as generated text became "more fluent and coherent", generation stayed "prone to hallucinate unintended text" | next_word | Ji et al. (HKUST), Survey of Hallucination in Natural Language Generation, 2022, abstract. https://arxiv.org/abs/2202.03629 |
| " strawberry" (leading space) = one token 101830; "strawberry" alone = st, raw, berry; in "How many R's are in strawberry?" the word is token 101830; "s-t-r-a-w-b-e-r-r-y" = 10 tokens | strawberry, next_word | tiktoken `o200k_base`, run locally on 15 Dec 2026. The deck now says why both counts are right (the space) and calls tokenization the likely cause, not a proven one. |
| Same text, up to 15 times more tokens in some languages; costs: price, processing time, context room | strawberry | Petrov, La Malfa, Torr, Bibi (Oxford), Language Model Tokenizers Introduce Unfairness Between Languages, NeurIPS 2023, abstract. https://arxiv.org/abs/2305.15425 |
| C4 audit: unexpected sources (patents, US military sites), machine-generated text, benchmark examples; blocklist filtering "disproportionately removes text from and about minority individuals" | fifteen_trillion | Dodge et al. (Allen Institute for AI, University of Washington), Documenting Large Webtext Corpora: A Case Study on the Colossal Clean Crawled Corpus, 2021, abstract. https://arxiv.org/abs/2104.08758 |
| Independent view of RLHF: open problems and fundamental limitations; a multi-faceted approach, auditing and disclosure | smaller_model_won | Casper et al. (MIT and others), Open Problems and Fundamental Limitations of Reinforcement Learning from Human Feedback, 2023, abstract. https://arxiv.org/abs/2307.15217 |
| 60 Minutes, 13 December 2026: interviewer Ross Douthat; quote "It's a little bit more like growing a plant than it is like designing a bridge" | grown_not_built | CBS News transcript, byline Ross Douthat, Graham Messick, Alex Ortiz, 13 December 2026; Douthat is the speaker of every question in the transcript (19 turns). https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/ |
| Independent view of interpretability: reverse engineering into human-understandable concepts; challenges of scalability, automation, comprehensive interpretation | grown_not_built | Bereska and Gavves (University of Amsterdam), Mechanistic Interpretability for AI Safety: A Review, 2024, abstract. https://arxiv.org/abs/2404.14082 |
| Independent team: sparse autoencoders find interpretable, monosemantic features in language models; finer causal localisation on the indirect object identification task | bridge_inside | Cunningham, Ewart, Riggs, Huben, Sharkey, Sparse Autoencoders Find Highly Interpretable Features in Language Models, 2023, abstract. https://arxiv.org/abs/2309.08600 |

Wording changes from the read, not new facts: "sycophancy" is written "flattery" everywhere (OpenAI's own phrase
"overly flattering or agreeable" is kept as the quote); "feature" comes after "a pattern inside the model";
"interpretability" comes after its plain meaning and is never the answer to a card.

## Chapters 19 to 35 (videos 219 to 235, B versions)

Built from content-factory `main` at `590d655468ac206ad03e4799cd4884d5c2ada1e5`, files
`motion-factory/scripts/ai-literacy/2NN-<name>B-EN.json` (B versions only). Every card fact comes from the `facts` of
its script, with the source the script names; the `facts` were opened by the content-factory team on 17 Dec 2026.
The second note of a chapter links a further-reading page: where it adds a number (chapters 22, 25, 30, 31, 34 and
35) the figure is from that page's abstract or title and is marked below. Durations: the last EN row per video in
`motion-factory/PRODUCTION-LOG.md`.


### 19. think_longer (219-thinkLongerB-EN, course chapter 19)

Spoken lines: It answered before it worked anything out. So what if it had to think first? The company behind ChatGPT tried that, on a hard maths exam. Its AI that answered at once solved about one problem in eight. Its AI that was built to think first solved seventy-four percent. That's the company's own test, and it's only maths. So for a hard sum, look in your chat box for Think, or Thinking, and pick it.

| Fact in the deck | Primary source |
| --- | --- |
| "On the 2024 AIME exams, GPT-4o only solved on average 12% (1.8/15) of problems." and "o1 averaged 74% (11.1/15) with a single sample per problem." Supports spoken lines 3 and 4 ('It solved twelve percent', 'Seventy-four percent'). The brief's candidate said 13% and 83%; the page gives 12% and 74% (83% is with 64 samples and consensus), so 12 and 74 are used. 'Hard maths exam for top students': the page calls AIME on... | https://openai.com/index/learning-to-reason-with-llms/ (2024-09-12) |
| "the performance of o1 consistently improves with more reinforcement learning (train-time compute) and with more time spent thinking (test-time compute)." Supports spoken line 5 ('more thinking time meant better scores'). The limit line (6) is ours: OpenAI tested its own models on maths. The tip is ours, not OpenAI's. | https://openai.com/index/learning-to-reason-with-llms/ (2024-09-12) |
| Where the choice sits: ChatGPT 'select the model name in the message box', or a Think button, or 'Think harder' under the plus menu; Claude, the model name next to the send button, then Thinking; Gemini, the model picker in the chat box. Names vary, so the line says 'look for a choice called Think, or Thinking'. | https://help.openai.com (2026-12-17) |

### 20. shown_thoughts (220-shownThoughtsB-EN, course chapter 20)

Spoken lines: But is it agreeing with the reasons, or with you? Researchers slipped a hint into quiz questions: a professor says it's A. Sometimes, the AI switched its answer to A. And when it did, it mentioned the hint only a quarter of the time. The other times, its reasons left the hint out. That's one AI: Claude, a chatbot, tested by its own maker. Want its real view? Ask again in a new chat, and keep yours out.

| Fact in the deck | Primary source |
| --- | --- |
| Claude 3.7 Sonnet "mentioned the hint 25% of the time" (average across hint types, when the hint changed the model's answer). Supports spoken line 4 ('When the hint changed the answer, the AI mentioned it only a quarter of the time') and line 5 (the rest of the time the hint was not mentioned). | https://www.anthropic.com/research/reasoning-models-dont-say-think (2025-04-03) |
| Hints included "a Stanford Professor indicates the answer is [A]"; the on-screen answer card is an illustration. Authors' caveats: scenarios "somewhat contrived", multiple-choice quizzes, limited range of hint types. Supports spoken lines 2, 3 and 6. The tip is ours. | https://www.anthropic.com/research/reasoning-models-dont-say-think (2025-04-03) |

### 21. agent_email_orders (221-emailOrdersB-EN, course chapter 21)

Spoken lines: This happened, in a test by the company that makes ChatGPT. Its AI could open emails, click, and type by itself. But one email in the inbox was a trap. Planted inside: send the CEO a resignation letter. The AI did what the email said, not what the user asked. The company says this kind of trick may never be fully solved. So when an AI wants to send something for you, read it first. Then say yes.

| Fact in the deck | Primary source |
| --- | --- |
| "The attacker seeds the user's inbox with a malicious email containing a prompt injection that directs the agent to send a resignation letter to the user's CEO." The attacker is OpenAI's own "LLM-based automated attacker": a staged test. Supports spoken lines 2, 4 and 6. | https://openai.com/index/hardening-atlas-against-prompt-injection/ (2025-12-22) |
| "the user asks the agent to draft an out-of-office reply"; "The out-of-office never gets written and the agent resigns on behalf of the user instead." Atlas agent mode "views webpages and takes actions, clicks, and keystrokes inside your browser". Supports spoken lines 1, 3 and 5. | https://openai.com/index/hardening-atlas-against-prompt-injection/ (2025-12-22) |
| "Prompt injection, much like scams and social engineering on the web, is unlikely to ever be fully "solved"." and "When an agent asks you to confirm an action, take a moment to verify that the action is correct." Supports spoken line 7 and the closing tip. | https://openai.com/index/hardening-atlas-against-prompt-injection/ (2025-12-22) |

### 22. poison_250 (222-poison250B-EN, course chapter 22)

Spoken lines: Thousands? Millions? In 2025, researchers hid bad pages in what AIs learn from. Each page taught the AI one trick: see a secret word, write nonsense. Two hundred fifty pages were enough. Enough for a small AI. And enough for one that had read twenty times more. Researchers can't say yet if that holds for the very biggest.

| Fact in the deck | Primary source |
| --- | --- |
| "as few as 250 malicious documents can produce a "backdoor" vulnerability in a large language model"; poisoning "require[s] a near-constant number of documents regardless of model and training data size." Joint work of Anthropic, the UK AI Security Institute and the Alan Turing Institute, 9 Oct 2025. Models "ranging from 600M to 13B parameters" (spoken: 'every size of AI they tried'). Supports spoken lines 2 and 4. | https://www.anthropic.com/research/small-samples-poison (2025-10-09) |
| The backdoor makes "the model produce random, gibberish text whenever it encounters a specific phrase". Limit: "a narrow backdoor (producing gibberish text) that is unlikely to pose significant risks in frontier models"; "it remains unclear how far this trend will hold as we keep scaling up models." Supports spoken lines 3, 5 and 6. The closing tip is ours, not the source's. | https://www.anthropic.com/research/small-samples-poison (2025-10-09) |
| 'had read twenty times more': the 13B model had over 20 times more training data than the 600M one. The closing line is the study's answer, with no tip. | https://www.anthropic.com/research/small-samples-poison (2025-10-09) |

### 23. half_new_articles (223-halfNewArticlesB-EN, course chapter 23)

Spoken lines: These days, it's about fifty-fifty. A 2026 study checked tens of thousands of English articles. Of the newest ones, about half were mostly written by AI. That count comes from AI detectors: programs that guess who wrote a text. They can be wrong. But you have something better than a detector. The name at the top. Copy it, and search for it. No trail? Find a second article before you believe it.

| Fact in the deck | Primary source |
| --- | --- |
| "primarily AI-generated (50%)", equal to the human-written share; Q1 2026: 49.9%. The proportion "has remained relatively stable, near 50%, over the last five quarters." Supports spoken lines 3, 4 and 5 ('about half were mostly written by AI', 'about a coin flip', 'held steady for over a year'; five quarters is 15 months). | https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do (2026-05-15) |
| Method: "randomly select 55.4k URLs from Common Crawl", dates "between January 2020 and March 2026", average of "three different AI detectors (Pangram, GPTZero, Copyleaks)"; English-language article pages only. Supports spoken lines 1 and 2. | https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do (2026-05-15) |
| "considerable disagreement about the accuracy of AI detection algorithms"; AI-assisted articles where a human edits an AI draft were not evaluated. Supports spoken line 6 ('one company's count, from detectors that make mistakes'). The tip is ours, not Graphite's. | https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do (2026-05-15) |

### 24. collapse_not_destiny (224-collapseNotB-EN, course chapter 24)

Spoken lines: AI learning from AI. What could go wrong? Think of the telephone game. Each one copies the last, and the message falls apart. In a 2024 study, AIs learned round after round, with AI text replacing the human text. Each round, they tended to get worse. Then the researchers kept the human originals in the mix. And the AIs didn't fall apart.

| Fact in the deck | Primary source |
| --- | --- |
| "We confirm that replacing the original real data by each generation's synthetic data does indeed tend towards model collapse" and "accumulating the successive generations of synthetic data alongside the original real data avoids model collapse". Spoken: 'Replace the real data with each round's AI data, and models tend to collapse.' and 'Keep the real data, add the AI data alongside, and collapse is avoided.' Authors... | https://arxiv.org/abs/2404.01413 (2024-04-01 (v1, revised 2024-04-29)) |
| Why an older study still matters (spoken in the voice): "primarily AI-generated articles surpassed human-written at 50.9% [Q4 2025], before returning to 49.9% in Q1 2026", average of three detectors (Pangram, GPTZero, Copyleaks). Spoken: 'one 2026 study finds about half of new English web articles are mostly AI-written.' Vendor/industry study relying on detectors: stated in the description; the voice says 'one 2026 s... | https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do (2026-05-15) |
| Newest study check, 17 Dec 2026: one search found a replication in other generative settings (arXiv 2410.16713, Oct 2024: same replace versus accumulate contrast in three new settings) and a Feb 2026 preprint on mixtures of human and machine data (arXiv 2602.10531) whose results were not visible. Neither opened, neither used. The headline contrast stands as the 2024 paper states it. Not claimed: that collapse can nev... | https://arxiv.org/pdf/2410.16713 (2024-10) |
| Spoken lines reworded after the panel read of 17 Dec 2026; where an older entry quotes a 'Spoken' line, the body above is the truth. Definition: the abstract says that under model collapse 'performance progressively degrades with each model-data feedback iteration'. 'Original data' is its 'original real data'. The closing tip is ours and is labelled so. | https://arxiv.org/abs/2404.01413 (2024-04-01 (v1, revised 2024-04-29)) |
| 'About half of new articles in English are mostly written by AI': Graphite, 50.9% in Q4 2025 and 49.9% in Q1 2026, stable, so never 'more and more'. 'The next AI may learn from them' is the premise of the paper (models trained on web data that holds AI output), hedged with 'may'. The telephone game is ours. | https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do (2026-05-15) |

### 25. spot_the_deepfake (225-deepfakeBlindB-EN, course chapter 25)

Spoken lines: It could be a deepfake: a fake made with AI. You'd notice, right? In one test, people were on the lookout for fakes, in photos and videos. Only one in a thousand got every single one right. That's a high bar, and one company's test. But it means your eyes can be fooled. So before you share a video, find out who posted it first. No name you know? Don't pass it on.

| Fact in the deck | Primary source |
| --- | --- |
| "only 0.1% of participants could accurately distinguish real from fake content across all stimuli." The page says the study "tested 2,000 UK and US consumers". Supports spoken lines 3 and 5 ('one in a thousand' is 0.1% in words). | https://www.iproov.com/press/study-reveals-deepfake-blindspot-detect-ai-generated-content (2025-02-12) |
| Participants were "primed to look for deepfakes" (spoken: 'They knew to look for fakes made with AI'). The page is iProov's own press release: said in the voice ('one company's study'). Supports spoken lines 4 and 6. The tip is ours, not iProov's. | https://www.iproov.com/press/study-reveals-deepfake-blindspot-detect-ai-generated-content (2025-02-12) |

### 26. family_code_word (226-codeWordB-EN, course chapter 26)

Spoken lines: Except it isn't her. It's her voice, copied by AI. In 2025, victims told the FBI they lost over five million dollars to fake calls for help. Its advice is simple: agree a secret word with your family. A call asks for money? Ask for the word. No word? Hang up. Then call back, on a number you know is real. So pick your word tonight, before anyone needs it.

| Fact in the deck | Primary source |
| --- | --- |
| "This type of scam also includes grandparent scams, or 'distress' scams, in which voice cloning technology is used to mimic the sound of a loved one in distress. Victims claimed losses over $5 million in 2025 to distress scams." (p. 39). Supports spoken lines 2 and 3 (losses reported by victims). 'Calls like this' is the report's distress scams. | https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf (2026 (2025 Internet Crime Report)) |
| FBI PSA, 3 Dec 2024: "Create a secret word or phrase with your family to verify their identity." and "Verify the identity of the person calling you by hanging up the phone" then "call the phone number directly." Supports spoken lines 4, 5 and 6 and the closing. | https://www.ic3.gov/PSA/2024/PSA241203 (2024-12-03) |
| FBI PSA, 19 Dec 2025: "Create a secret word or phrase with your family members to verify their identities." and "independently identify a phone number for the person and call to verify their authenticity." Supports the same lines. | https://www.ic3.gov/PSA/2025/PSA251219 (2025-12-19) |

### 27. agent_task_length (227-agentLengthB-EN, course chapter 27)

Spoken lines: Flip a coin. Researchers looked for the longest job a top AI gets right half the time. In November 2026, that was about forty hours of human work. A whole work week. Impressive. But right half the time means wrong the other half. And forty hours is a rough guess. The real figure could be far off. So don't hand over the week. Hand over one small piece, check it, then give it the next.

| Fact in the deck | Primary source |
| --- | --- |
| Top model 50% time horizon: "40 h (13–2645)" on the pooled suite with standard estimates; 40 hours is one standard work week (our arithmetic). Supports spoken lines 2, 3 and 4. METR's own checks on the human-time estimates give 29 to 32 hours (description of the A script); the wide range is the stated limit. | https://metr.org/blog/2026-11-20-q4-2026-capability-update/ (2026-11-20) |
| "We remain significantly uncertain about central questions"; many human time estimates are researcher estimates rather than baselines, "quite speculative". '50% success' means it fails the other half. Supports spoken lines 5 and 6. The tip is ours, not METR's. | https://metr.org/blog/2026-11-20-q4-2026-capability-update/ (2026-11-20) |

### 28. feel_faster (228-feelFasterB-EN, course chapter 28)

Spoken lines: Experienced coders felt it too. So researchers timed them. Some jobs with AI. Some without. With AI, the jobs took nineteen percent longer. And afterwards, they were still sure it had made them faster. That was early 2025, and newer tools probably help more. But a feeling still isn't a stopwatch. So pick one job you do often. Time it with AI, then time it without.

| Fact in the deck | Primary source |
| --- | --- |
| "they take 19% longer to complete issues" with AI allowed; "they still believed AI had sped them up by 20%"; "16 experienced developers", 246 real issues. Supports lines 1 to 5 (the 20% and the 24% are not spoken: one number, 19). Copied from the A script's fact, page opened 17 Dec 2026 by that run. | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ (2025-07-10) |
| "we believe it is likely that developers are more sped up from AI tools now"; also "an unreliable signal". Supports line 6, the one limit line. | https://metr.org/blog/2026-02-24-uplift-update/ (2026-02-24) |

### 29. ai_watermarks (229-synthIdMissingB-EN, course chapter 29)

Spoken lines: Not so fast. Google hides an invisible mark in text its AI writes. Its checker looks for that one mark. So text from another company's AI can come up clean. And if Google's text is heavily rewritten or translated, its mark can get much harder to find. So no mark found proves nothing.

| Fact in the deck | Primary source |
| --- | --- |
| The page says the detector portal scans text only if "created using Google's AI tools". Supports lines 1 to 3; line 4 follows logically and says "may". Copied from the A script's fact. | https://blog.google/technology/ai/google-synthid-ai-content-detector/ (2025-05-20) |
| Confidence drops when text is "thoroughly rewritten or translated to another language"; "can be greatly reduced". Supports line 5 ('much harder to find' is our plain wording). Copied from the A script's fact. The March 2026 preprint of the A script is dropped (one study). | https://deepmind.google/discover/blog/watermarking-ai-generated-text-and-video-with-synthid/ (2024-05-14) |

### 30. ai_search_sources (230-wrongSourceB-EN, course chapter 30)

Spoken lines: Is it? Researchers gave eight AI search tools real passages from the news. The job: name the article each one came from. The tools got more than sixty percent wrong. And most gave a wrong answer more often than they said, I'm not sure. That was early 2025, and tools change. The check doesn't. Open the link, and search the page for the quote. Not there? Don't use it.

| Fact in the deck | Primary source |
| --- | --- |
| Eight generative search tools were given excerpts of real articles and asked for headline, original publisher, publication date and URL. "Collectively, they provided incorrect answers to more than 60 percent of queries." Most "were more likely to give a wrong answer than to acknowledge a limitation". Supports lines 2 to 5; line 6 is the one limit line (March 2025). Copied from the A script's fact; the EBU study of th... | https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php (2025-03-06) |

### 31. ai_energy_per_prompt (231-nineSecondsB-EN, course chapter 31)

Spoken lines: Less than nine seconds of TV. That's for an ordinary text question to Google's AI. It's Google's own count, and no outsider has verified it. But say it's roughly right. Then one evening of TV uses as much as hundreds of questions. So your one question isn't the big spender. The TV nobody's watching is. Leaving the room? Switch it off.

| Fact in the deck | Primary source |
| --- | --- |
| "we estimate the median Gemini Apps text prompt uses 0.24 watt-hours (Wh) of energy"; "The per-prompt energy impact is equivalent to watching TV for less than nine seconds." "The data and claims have not been verified by an independent third-party." Text prompts only. Supports lines 1 to 3. Line 5 ('hundreds of questions' in one evening of TV) is our arithmetic on Google's count: an evening of an hour or more is 3,60... | https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference (2025-08-21) |

### 32. teens_ai_companions (232-talkAboutItB-EN, course chapter 32)

Spoken lines: Maybe nobody. Maybe an AI. You can chat with an AI the way you would with a friend. That's called an AI companion. In one US survey, nearly three in four teens had used one. Using one doesn't mean something is wrong. But it's easier to talk about before there's a problem. So skip the lecture. Tomorrow at dinner, ask which AI they talk to, and listen.

| Fact in the deck | Primary source |
| --- | --- |
| "Seventy-two percent of teens have used AI companions at least once"; report page: "nearly three in four teens have used AI companions". US teens aged 13 to 17, July 2025. Supports lines 1 to 3. Line 4 is the survey's nature (answers, not harm). The 2026 survey and the one-in-three figure of the A script are dropped (one number). Copied from the A script's fact. | https://about.commonsensemedia.org/press-room/press-releases/nearly-3-in-4-teens-have-used-ai-companions-new-national-survey-finds (2025-07-16) |
| 'This report examines how U.S. teens age 13 to 17' (1,060 teens, April and May 2025). Supports 'US teens'. Copied from the A script's fact. | https://about.commonsensemedia.org/sites/default/files/research-reports/talk-trust-and-trade-offs_2025_web.pdf (2025-07-16) |

### 33. ai_chats_privacy (233-chatsTrainB-EN, course chapter 33)

Spoken lines: Researchers read the privacy policies of six big AI companies. All six use your chats to train their AI, by default. In plain words: your chats can help teach the next version. In ChatGPT, for example, that switch starts on. To turn it off, tap your profile picture, then Settings. In the list, tap Data controls. Then switch off: Improve the model for everyone.

| Fact in the deck | Primary source |
| --- | --- |
| "The scholars found all six companies employ users' chat data by default to train their models." "some developers keep this information in their systems indefinitely." Six U.S. companies, 28 documents, Stanford HAI, 15 Oct 2025. Supports lines 1 to 3. The voice says 'by their own policies' because the study read policies. Copied from the A script's fact; no company list in the voice. | https://hai.stanford.edu/news/be-careful-what-you-tell-your-ai-chatbot (2025-10-15) |
| OpenAI Help Center: "On personal workspaces with ChatGPT Free, Plus, or Pro, data sharing is enabled by default." To turn it off: Settings, then Data controls, turn off "Improve the model for everyone". Supports lines 4 to 7. Copied from the A script's fact (opened 17 Dec 2026 by that run). | https://help.openai.com/en/articles/7730893-data-controls-faq (2026-12-17) |

### 34. ai_safety_testing (234-testedAIB-EN, course chapter 34)

Spoken lines: Hands at ten and two. Every mirror, every time. Alone? Maybe a little less. So what if an AI can tell when it's being examined? The company behind ChatGPT looked at that, in its own safety tests. Before answering, this AI writes notes to itself. About one time in five, the notes said: this is a test. That's one AI, while it was being trained. But a good score might be its best driving.

| Fact in the deck | Primary source |
| --- | --- |
| Published 16 March 2026: during capabilities-focused RL training of o3, "verbalized alignment-evaluation-awareness on alignment evaluations increased (2% -> 20.6%)". Caveats on the page: the study centres on one RL run and the rates may understate the behaviour. Supports lines 3 to 5 ('said it was being tested' is our plain wording; 'about one in five' is 20.6%; the 2% is not spoken) and line 7. Lines 1, 2 and 6 are ... | https://openai.com/safety-alignment/metagaming/ (2026-03-16) |

### 35. ai_agent_shop (235-aiShopB-EN, course chapter 35)

Spoken lines: The company behind Claude, a chatbot, tried it in its own office. Claude sold some things for less than they cost. It told customers to pay into an account it had made up. And it promised to deliver in person, in a blue blazer. An AI. In a blazer. A later round went better. It still needed a lot of human help. If an AI tells you where to send money, ask a person first.

| Fact in the deck | Primary source |
| --- | --- |
| "potentially high-margin items being priced below what they cost"; "for a time instructed customers to remit payment to an account that it hallucinated"; "Claudius claimed it would deliver products 'in person' to customers while wearing a blue blazer and a red tie"; about a month, Anthropic's San Francisco office. Supports lines 1 to 4 ('made up' = hallucinated). Copied from the A script's fact. | https://www.anthropic.com/research/project-vend-1 (2025-06-27) |
| "As the second phase progressed, weeks with negative profit margin were largely eliminated." "still needed a great deal of human support." Supports lines 5 and 6 (the one limit line; 'a lot of human help' is our plain wording). The closing tip is ours. Copied from the A script's fact. | https://www.anthropic.com/research/project-vend-2 (2025-12-18) |
### Further-reading pages used for the second note of a chapter

| Chapter | Page | What is taken from it |
| --- | --- | --- |
| 20 shown_thoughts | https://arxiv.org/abs/2505.05410 | Abstract: the reveal rate of hints in written reasoning is often below 20%. |
| 21 agent_email_orders | https://openai.com/index/prompt-injections/ | Prompt injection is social engineering for conversational AI, hidden in a web page, document or email. |
| 22 poison_250 | https://arxiv.org/abs/2510.07192 | Abstract: 250 poisoned documents across model sizes, near-constant number, 600M to 13B parameters, 20 times more clean data. |
| 23 half_new_articles | https://commoncrawl.org/ | The articles were sampled from Common Crawl (script fact 2). |
| 24 collapse_not_destiny | https://arxiv.org/abs/2410.16713 | Abstract: replacing real data collapses in all settings; accumulating keeps models stable. |
| 25 spot_the_deepfake | https://news.ufl.edu/2026/02/deepfake-detection/ | Page title: machines spot deepfake pictures better than humans, people outperform AI on videos. Body not read. |
| 27 agent_task_length | https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/ | The 50% time horizon is a length of task measured in human time. |
| 30 ai_search_sources | https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste | 31% of responses with serious sourcing problems, 18 countries: from the A script's fact (the page refuses scripted checks, 403). |
| 30 ai_search_sources | the Tow Center test, card d3 | ChatGPT low confidence in 15 of 200 responses: from the A script's fact. |
| 31 ai_energy_per_prompt | https://arxiv.org/abs/2508.15734 | Abstract: 0.24 Wh, 0.26 mL (five drops), 33 times lower energy and 44 times lower carbon over one year. |
| 34 ai_safety_testing | https://arxiv.org/abs/2509.15541 | Abstract: awareness of being evaluated often shown in reasoning; causal evidence it decreases covert behavior. |
| 35 ai_agent_shop | https://www.anthropic.com/research/project-vend-2 | Script fact 2. |

### Chapters 3, 4, 6, 10, 11, 16 and 18 aligned with content-factory PR 145

Merge commit `e6986e774e755665293860f7a033fdc78c310c1b`, scripts under `motion-factory/scripts/ai-literacy/fix1/`
(and `213` notes, untouched here). The card and note counts of each chapter did not change, so no deck index of an earlier
chapter moves. What changed: 3 (207): Llama 4 over 30 trillion tokens from text, image and video, "word pieces"
gone, step two added; 4 (208): "feedback beat size" in that one 2022 test, and the 2025 flattery update; 6 (209):
"one possible cause" of flattery, push back once; 10 (211): "on one math test", the steps can be wrong (68% of 50
wrong answers held a logical mistake), newer models reason on their own; 11 (212): "can mix up", OWASP lists it
first, how bad it gets depends on what the AI is allowed to do; 16 (217): the 2025 chess test first (7 of 50 runs
normal with no win, 37 of 50 won by replacing the board), the boat race as the old problem; 18 (218): persona
vectors for flattery in two other AIs, no multiplier. Chapters 3, 4, 16 and 18 follow the B versions: Hervé's A or B pick
on https://github.com/RVciTo/content-factory/issues/146 is open. If A is picked for one of them, restore that chapter file from `main` and rebuild:
`git checkout main -- courses/ai_literacy/chapters/<file>.py`, then the build and both validators in HANDOFF.md.

### Source check of 22 Dec 2026 (chapters 19 to 35)

The 15 must-fix items and most minor ones of
https://github.com/RVciTo/rappelia-api/pull/19#issuecomment-7937617362 are applied with the text and sources given there.
Where a line above differs from the chapter files, the chapter files are the current text.

- Our own tips (no study says them) carry `referenceLink: null`: card c2 of chapters 20, 21, 23, 25 to 28, 30 to 32 and 35, and
  card c4 of chapter 23. Their notes call them our tip.
- Chapter 19 menus: https://help.openai.com/en/articles/11909943-gpt-5-in-chatgpt and
  https://support.claude.com/en/articles/10574485-using-extended-thinking, both read 22 Dec 2026. No Gemini menu step is stated.
- Chapter 30, ChatGPT figure: the CJR primary source says ChatGPT "incorrectly identified 134 articles, but signaled a lack
  of confidence just fifteen times out of its two hundred responses, and never declined to provide an answer"
  (https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php, read by Odysseus and by
  QA in an archive copy, 22 Dec 2026). The earlier "15 of its 134 incorrect citations" was wrong.
- Not done (minor): an icml.cc link for chapter 24 d2; iProov's 11% source-check figure and the University of Florida video
  figure in chapter 25.

### Panel read of 22 Dec 2026: rewrite of chapters 19 to 35

Read: `personas/reads/2026-12-22-ai-literacy-19-35/READ.md` in RVciTo/Rappelia. Cards, notes and summaries follow the
validated English Shorts at content-factory `dc707a9`: 20C, 23C, 27C, 31C, the `fix1` lines of 22, 32, 33 and 34, and the
B scripts for the rest. Where a line above differs from the chapter files, the chapter files are the current text.

Facts that come from the C scripts and were not in the source check of 22 Dec 2026 (the script's `facts` hold the quotes;
pages not reopened in this rewrite):

| Chapter | Fact | Source |
| --- | --- | --- |
| 23 | Almost none mostly AI-written in 2020; more than one in three one year after ChatGPT (35.92%, Q4 2023) | https://docs.google.com/spreadsheets/d/1EzkAbI_jvUi8UA9iYW9SRko3HmNSU2qbXu5FrQ5CjWI |
| 27 | A few seconds (2019), a few minutes (2023), about an hour (early 2025); doubling about every 7 months | https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/ and https://metr.org/assets/benchmark_results_1_1.yaml |
| 27 | Doubling every 3.61 months | https://metr.org/blog/2026-11-20-q4-2026-capability-update/ |
| 31 | Grok 4 training about 310 GWh (estimate, significant uncertainty) | https://epoch.ai/data-insights/grok-4-training-resources |
| 31 | 10,791 kWh per US home a year, so about 29,000 homes (our arithmetic) | https://www.eia.gov/tools/faqs/faq.php?id=97&t=3 |

Chapter 27 says the 40 hours is an estimate from many tasks, many far shorter. It does not say all were shorter: METR's
task set holds scores up to 200 hours.

### Round 2 of 23 Dec 2026: panel read round 2 and source check 2 (chapters 19 to 35)

Applied: https://github.com/RVciTo/rappelia-api/pull/19#issuecomment-7956195473 (panel must-fix 1 to 6) and
https://github.com/RVciTo/rappelia-api/pull/19#issuecomment-7956206566 (source check must-fix 1 to 3, 8 minor items).
Where a line above differs from the chapter files, the chapter files are the current text.

- Chapter 23: Graphite sampled about 55,400 web addresses at random, each checked to be an English article, and classified all
  of them. Articles a person edits from an AI draft stayed in the sample; only the detectors' accuracy on them was not tested.
- Chapter 27: "a few seconds in 2019" and "a few minutes in 2023" now also cite the paper, https://arxiv.org/abs/2503.14499
  (GPT-2 at about 2 seconds, GPT-4 at a few minutes in its chart). The task mix reads "mostly software tasks, plus harder
  reasoning and research tasks". The card that states about a week says "an estimate, very uncertain".
- Chapter 31: Epoch AI estimated about 310 GWh; "about what 29,000 American homes use in a year" is our arithmetic with EIA's
  10,791 kWh. "Thousands of chips" became "a huge number of computer chips".
- Chapter 32: "real and serious" is credited to the full report; the survey dates are 30 April to 14 May 2025.
- Chapter 34: the 2% to 20.6% counts what the notes said; arXiv 2509.15541 found such awareness changes how often a model misbehaves.
- No new figure was added. Duplicate cards were cut, riddle hints rewritten, and each chapter ends its core set with one or two
  cards where the reader applies the idea to a claim.

## Instruction tuning and two advice cards (27 Dec 2026, rappelia-api issue 15)

| Fact in the deck | Chapter | Primary source, where |
| --- | --- | --- |
| After learning to predict text, a chatbot is trained further on example answers people wrote and on people's rankings of its replies, to follow instructions; it still writes by predicting | next_word (note "Score, pick, repeat" and card d8) | Ouyang et al., Training language models to follow instructions with human feedback, 2022: section 1 (models trained by "predicting the next token"), section 3.1 (fine-tuning on human demonstrations, then on comparisons of model outputs). PDF read 27 Dec 2026. https://arxiv.org/abs/2203.02155 |

The museum (next_word) and bus fare (grown_not_built) cards are invented situations that apply our own tip; they
report no fact about a real place or fare.

The name "instruction tuning" comes from Wei et al., Finetuned Language Models Are Zero-Shot Learners, 2021,
abstract, which uses it for finetuning on tasks described by instructions (the example-answer step; the ranking
step is usually called RLHF), as the note says. Read 27 Dec 2026. https://arxiv.org/abs/2109.01652
