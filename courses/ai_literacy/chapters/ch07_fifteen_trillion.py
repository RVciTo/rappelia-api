L3 = "https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md"
L2 = "https://arxiv.org/abs/2307.09288"
GPT3 = "https://arxiv.org/abs/2005.14165"
L3BLOG = "https://ai.meta.com/blog/meta-llama-3/"
IGPTBLOG = "https://openai.com/index/instruction-following/"
C4 = "https://arxiv.org/abs/2104.08758"

CHAPTER = {
    "meta": {
        "id": "fifteen_trillion",
        "order": 3,
        "title": "Fifteen trillion word pieces",
        "videoId": "207-fifteenTrillion-EN",
        "videoURL": None,
        "durationSeconds": 38,
        "summary": "Before it said a word, Meta's Llama 3 read over fifteen trillion word pieces, or tokens, from publicly available sources. This first step is pretraining: the model learns to predict the next token, and what it reads decides what it can know.",
    },
    "core": [
        ("Before it said a word, how much text did Meta's Llama 3 read?",
         "Over 15 trillion tokens, from publicly available sources.",
         "Bigger than any library", L3),
        ("What does a model do during pretraining, the first step in making a chatbot?",
         "It reads a huge amount of text and learns, guess by guess, to predict the next token.",
         "Think of a quiz with hidden words", GPT3),
        ("You need last week's news from a chatbot. What should you check first?",
         "Whether it can search the web: otherwise it predicts from training text that stops at a cutoff date.",
         "When did its reading end?", L3),
        ("Why does the training text decide what a model can know?",
         "Its odds for the next token come only from that text: what it never read, it can only guess.",
         "Where do its predictions come from?", GPT3),
        ("After pretraining alone, what is a model still missing to be an assistant?",
         "Training to follow requests helpfully, which comes later with people's examples and feedback.",
         "Reading is not yet helping", IGPTBLOG),
        ("Where did Llama 3's training text come from?",
         "Publicly available sources, with no data from Meta's users.",
         "Where would you scrape?", L3),
    ],
    "deeper": [
        ("What is a model's knowledge cutoff?",
         "The date its training text stops. It knows nothing newer unless a tool gives it fresh text.",
         "Think of a last page", L3),
        ("How did Meta compare Llama 3's training data with Llama 2's?",
         "Seven times larger, with four times more code.",
         "A pair of multipliers", L3BLOG),
        ("When training Llama 2, why did Meta show the model its most factual sources more often?",
         "To increase its knowledge and reduce made-up answers.",
         "Quality over quantity", L2),
        ("What did Meta try to remove from Llama 2's training text?",
         "Text from sites known to hold a lot of personal information about private people.",
         "Think of phone books", L2),
        ("Meta says Llama 3 is intended for use in which language?",
         "English. Developers may adapt it for other languages.",
         "Its makers' home tongue", L3),
        ("Besides its reading, what human-made data shaped Llama 3 into an assistant?",
         "Over 10 million examples labeled by people.",
         "Not more reading", L3),
        ("When researchers audited C4, a big public web dataset, whose text had its filters removed more often?",
         "Text from and about minority groups.",
         "Who gets filtered out?", C4),
        ("What kind of text that no person wrote did the C4 audit find inside the dataset?",
         "Machine-generated text, such as the output of translation software.",
         "Think of autopilot", C4),
    ],
    "notes": [
        {
            "name": "Pretraining: it read before it said a word",
            "link": L3,
            "cards": ["c0", "c1", "c2", "c4", "c5", "d0", "d1", "d4", "d5"],
            "text": (
                "Before a chatbot can answer anything, it reads. This first step is called pretraining: the model goes "
                "through a huge amount of text and, at every position, learns to predict the next token, the next word "
                "piece. Each guess is compared with the real text, and the model's odds are nudged a little. A guess and a "
                "nudge, trillions of times.\n\n"
                "Meta's Llama 3 read over fifteen trillion word pieces this way. Its model card says it \"was pretrained on "
                "over 15 trillion tokens of data from publicly available sources\", and that neither its pretraining nor its "
                "fine-tuning data includes Meta user data. Meta's announcement calls the dataset seven times larger than "
                "Llama 2's, with four times more code.\n\n"
                "Because everything is learned from that text, the text sets the limits. A model has a knowledge cutoff, the "
                "date its training text stops, and Llama 3's model card gives one for each size, months before its release. "
                "Ask about anything later and it has nothing to go on unless a tool gives it new text. Meta also says Llama 3 "
                "is intended for use in English.\n\n"
                "Reading alone doesn't make an assistant. Llama 3 went through a second stage: fine-tuning on public "
                "instruction datasets and over 10 million examples labeled by people. Before that, it is not an assistant "
                "yet, just a very well-read predictor.\n\n"
                "Sources: Meta, Llama 3 model card (knowledge cutoff March 2023 for the 8B model, December 2023 for the 70B "
                "model): https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md; Meta AI, Introducing Meta Llama 3, "
                "18 April 2024: https://ai.meta.com/blog/meta-llama-3/"
            ),
        },
        {
            "name": "Quality and privacy choices",
            "link": L2,
            "cards": ["c3", "d1", "d2", "d3"],
            "text": (
                "What a model knows depends on what people chose to feed it. Meta's paper on Llama 2, the model before Llama "
                "3, shows two such choices.\n\n"
                "Meta trained Llama 2 on 2 trillion tokens, which it called \"a good performance-cost trade-off\". It "
                "up-sampled \"the most factual sources in an effort to increase knowledge and dampen hallucinations\", meaning "
                "it showed the model those sources more often. And it made an effort to remove data from sites known to "
                "contain a high volume of personal information about private individuals. Less than a year later, Llama 3 read "
                "over 15 trillion tokens; OpenAI's GPT-3, a few years earlier, had read 300 billion.\n\n"
                "A model's odds for the next token come only from its training text. Topics that are rare in that text are "
                "topics it knows poorly, and mistakes that are common in that text can come back out. Choosing more factual "
                "sources is an attempt to tilt the odds toward true statements.\n\n"
                "Two questions help with any chatbot: what was it likely trained on, and up to when? The answers explain many "
                "of its gaps, from recent news to less common languages.\n\n"
                "Sources: Touvron and colleagues (Meta), Llama 2: Open Foundation and Fine-Tuned Chat Models, July 2023: "
                "https://arxiv.org/abs/2307.09288; Brown and colleagues (OpenAI), the GPT-3 paper, 2020: "
                "https://arxiv.org/abs/2005.14165"
            ),
        },
        {
            "name": "What's inside a web dataset",
            "link": C4,
            "cards": ["c3", "d6", "d7"],
            "text": (
                "Much training text is gathered from the open web, and few people look closely at what is in it. A team of "
                "researchers did, for C4, a large public dataset built from a single snapshot of the web.\n\n"
                "They found text from unexpected sources, such as patents and US military websites. They found "
                "machine-generated text, for example the output of translation software, and test questions from other "
                "research datasets, which can make a model look better on those tests than it really is. And when they looked "
                "at what the dataset's word blocklist had removed, they found that the filter disproportionately removed text "
                "from and about minority individuals.\n\n"
                "Nobody set out to build a dataset with these gaps. They follow from how the text was gathered and cleaned. A "
                "model trained on it learns from what survived the filters, and knows less about the people and topics that "
                "were removed.\n\n"
                "So the size of a dataset says little on its own. What was kept, what was dropped and where it came from shape "
                "what a model can know.\n\n"
                "Sources: Dodge and colleagues (Allen Institute for AI and University of Washington), Documenting Large "
                "Webtext Corpora: A Case Study on the Colossal Clean Crawled Corpus, 2021: https://arxiv.org/abs/2104.08758"
            ),
        },
    ],
}
