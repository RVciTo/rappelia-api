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
