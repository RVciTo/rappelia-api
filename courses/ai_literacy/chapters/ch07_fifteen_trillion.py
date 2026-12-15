L3 = "https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md"
L2 = "https://arxiv.org/abs/2307.09288"
GPT3 = "https://arxiv.org/abs/2005.14165"
L3BLOG = "https://ai.meta.com/blog/meta-llama-3/"
IGPTBLOG = "https://openai.com/index/instruction-following/"

CHAPTER = {
    "meta": {
        "id": "fifteen_trillion",
        "order": 3,
        "title": "Fifteen trillion word pieces",
        "videoId": "207-fifteenTrillion-EN",
        "videoURL": None,
        "summary": "Before it said a word, Meta's Llama 3 read over fifteen trillion word pieces from publicly available sources. This first step is pretraining: the model learns to predict the next piece, and its data decides what it can know.",
    },
    "cards": [
        ("Before it said a word, how many word pieces (tokens) did Meta's Llama 3 read in training?",
         "Over 15 trillion tokens.",
         "Trillions, more than ten", L3),
        ("Where did Llama 3's pretraining data come from, according to Meta?",
         "Publicly available sources. Meta says it included no Meta user data.",
         "Not Meta's own users", L3),
        ("How did Meta compare Llama 3's training data with Llama 2's?",
         "Seven times larger, with four times more code.",
         "Two multipliers", L3BLOG),
        ("During pretraining, what does the model do after each guess at the next piece?",
         "It checks the real text and nudges its odds. A guess and a nudge, trillions of times.",
         "Guess, check, nudge", GPT3),
        ("What is pretraining?",
         "The first training step: the model reads a vast amount of text and learns to predict the next word piece.",
         "Before it learns to chat", GPT3),
        ("How many tokens was Llama 2 (2023) trained on?",
         "2 trillion tokens.",
         "Llama 3's predecessor, a single digit", L2),
        ("How many tokens were OpenAI's GPT-3 models trained on in 2020?",
         "300 billion tokens.",
         "Hundreds of billions", GPT3),
        ("What is a model's knowledge cutoff?",
         "The date its training data stops. It knows nothing about events after it unless it is given new information.",
         "Think of a last page", L3),
        ("What was the knowledge cutoff of the larger Llama 3 model (70B)?",
         "December 2023. The smaller 8B model's data stops in March 2023.",
         "End of a year", L3),
        ("Why does the training data decide what a model can know?",
         "Its odds for the next word piece are learned only from that data: what it never read, it can only guess.",
         "Where its odds come from", GPT3),
        ("Meta says Llama 3 was intended for use in which language?",
         "English. Developers may fine-tune it for other languages.",
         "Most of the training text", L3),
        ("When training Llama 2, which sources did Meta up-sample, and why?",
         "The most factual sources, to increase knowledge and dampen hallucinations.",
         "Quality over quantity", L2),
        ("What did Meta try to remove from Llama 2's training data?",
         "Data from sites known to contain a lot of personal information about private individuals.",
         "Think privacy", L2),
        ("Does pretraining alone make a model a helpful assistant?",
         "No. Pretraining teaches prediction. A second step, with human examples and feedback, shapes it into an assistant.",
         "One step is missing", IGPTBLOG),
        ("Besides 15 trillion tokens of pretraining text, what human-made data went into fine-tuning Llama 3?",
         "Publicly available instruction datasets and over 10 million human-annotated examples.",
         "Millions of human labels", L3),
        ("You ask a chatbot about something that happened last week. Why might its answer be wrong or out of date?",
         "Its training data has a cutoff; unless the tool searches or is given new text, it can only predict from older data.",
         "When did its reading stop?", L3),
    ],
    "notes": [
        {
            "name": "Pretraining: it read before it said a word",
            "link": L3,
            "cards": [0, 1, 2, 3, 4, 7, 8, 10, 14, 15],
            "text": (
                "Before it said a word, this AI read over fifteen trillion word pieces. The AI is Meta's Llama 3, released on 18 "
                "April 2024. Its model card states that it \"was pretrained on over 15 trillion tokens of data from publicly "
                "available sources\", and that neither the pretraining nor the fine-tuning data includes Meta user data.\n\n"
                "Pretraining is the first step in making a chatbot. The model reads a vast amount of text and, at every position, "
                "learns to predict the next word piece. It is the same mechanism as in the first chapter's video: score every piece, pick "
                "a likely one. Pretraining is where those odds come from.\n\n"
                "Because everything is learned from the data, the data sets the limits. A model has a knowledge cutoff, the date "
                "its training text stops. For Llama 3, Meta gives March 2023 for the smaller 8B model and December 2023 for the "
                "70B model. Ask about anything after that and the model has nothing to go on unless a tool gives it new text. "
                "Meta also states that Llama 3 is intended for use in English.\n\n"
                "Reading alone does not make an assistant. Meta's model card lists a second stage: fine-tuning on publicly "
                "available instruction datasets and over 10 million human-annotated examples. That second step, where people "
                "shape how the model answers, is the subject of the chapter A model 100 times smaller won. Until then, as the video "
                "puts it, it is not an assistant yet, just a very well-read predictor."
            ),
        },
        {
            "name": "From billions to trillions",
            "link": L2,
            "cards": [2, 5, 6, 9, 11, 12],
            "text": (
                "The amount of text models read has grown fast. OpenAI's GPT-3 paper (2020) says its models were trained on a "
                "total of 300 billion tokens. Meta's Llama 2 paper (July 2023) says: \"We trained on 2 trillion tokens of data as "
                "this provides a good performance-cost trade-off.\" Less than a year later, Llama 3 read over 15 trillion. Meta's announcement describes it as a dataset seven "
                "times larger than Llama 2's, with four times more code.\n\n"
                "Quantity isn't the only choice. The Llama 2 paper describes two decisions about quality and privacy. Meta "
                "up-sampled \"the most factual sources in an effort to increase knowledge and dampen hallucinations\", meaning it "
                "showed the model those sources more often. And it made an effort to remove data from sites known to contain a "
                "high volume of personal information about private individuals.\n\n"
                "Both decisions show the same thing: what a model knows, and what it repeats, depends on what people chose to "
                "feed it. A model's odds for the next word piece come only from its training text. Topics that are rare in that "
                "text are topics it knows poorly, and mistakes that are common in that text can come back out.\n\n"
                "When you use a chatbot, two questions help: what was it likely trained on, and up to when? The answers explain "
                "a lot of its gaps, from recent news to less common languages."
            ),
        },
    ],
}
