GPT3 = "https://arxiv.org/abs/2005.14165"
TIK = "https://github.com/openai/tiktoken"
OAI_TOK = "https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"
GPT4 = "https://arxiv.org/abs/2303.08774"

CHAPTER = {
    "meta": {
        "id": "next_word",
        "order": 1,
        "title": "Your chatbot isn't answering, it's predicting",
        "videoId": "201-nextWord-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "A chatbot doesn't look up an answer: it predicts. It scores every word piece it knows (about 200,000 for GPT-4o), picks a likely one and repeats, one piece at a time. That's why it sounds fluent, and why it can be fluently wrong.",
    },
    "cards": [
        ("According to the video, what is your chatbot doing when it replies?",
         "Predicting: it writes the reply one word piece at a time, choosing a likely next piece each time.",
         "The video's hook has the verb", GPT3),
        ("Before choosing the next word piece, what does the model give every piece it knows?",
         "A score for how likely that piece is to come next. The highest score usually wins.",
         "Think of the bars on screen", GPT3),
        ("About how many word pieces can GPT-4o's tokenizer choose from?",
         "About 200,000. GPT-4o's tokenizer, o200k_base, has a vocabulary of about 200,000 tokens.",
         "The tokenizer's name holds a clue", TIK),
        ("\"The capital of France is...\" Which word piece scores highest in the video's demo?",
         "Paris, so Paris usually comes out next.",
         "Finish the sentence yourself", GPT3),
        ("After the model picks a word piece, what happens next?",
         "It adds that piece to the text and repeats the whole step for the next piece, over and over, one piece at a time.",
         "Score, pick, and then...", GPT3),
        ("Where did the model learn its odds for which piece comes next?",
         "From billions of words of training text.",
         "Before you ever typed a word", GPT3),
        ("How many tokens were the GPT-3 models trained on, according to OpenAI's 2020 paper?",
         "300 billion tokens in total.",
         "Think hundreds of something", GPT3),
        ("What is a token?",
         "A chunk of text a model reads and writes: a character, part of a word, a whole word or punctuation.",
         "The video calls it a word piece", OAI_TOK),
        ("By OpenAI's rule of thumb, about how many characters of English text make one token?",
         "About 4 characters.",
         "Less than an average word", OAI_TOK),
        ("Why can the same word become different tokens?",
         "Spaces and capitals change the split: in GPT-4o's tokenizer, \" strawberry\" with a space in front is one token, \"strawberry\" alone is three.",
         "Look at what comes before the word", TIK),
        ("In the video's France demo, are the scores on screen (92, 4, 3, 1) real measurements?",
         "No. They are an illustration: the scores are made up, the mechanism is not.",
         "Read the small print on screen", GPT3),
        ("Why does a chatbot sound so fluent?",
         "Each piece it writes is a likely next piece, learned from billions of words of text, so its sentences read naturally.",
         "Where its odds come from", GPT3),
        ("Why can a chatbot be fluently wrong?",
         "It picks what is likely to come next, not what has been checked as true, so a false sentence can sound just as smooth.",
         "Likely is not the same as...", GPT4),
        ("What did OpenAI's GPT-4 technical report (2023) say about the model's reliability?",
         "That GPT-4 still is not fully reliable: it \"hallucinates\" facts and makes reasoning errors.",
         "The makers' own warning", GPT4),
        ("A chatbot answers in a confident, polished paragraph. What does the polish tell you about accuracy?",
         "Nothing on its own. Fluent is not true: check the facts that matter against a source.",
         "The video's three-word rule", GPT4),
        ("You need an exact date and a quote for a report. A chatbot gives both instantly. What's your next step?",
         "Treat them as a draft and confirm each one in a source you can open before you use them.",
         "Sounds sure? Remember what it's doing", GPT4),
    ],
    "notes": [
        {
            "name": "Score, pick, repeat: how a chatbot writes",
            "link": GPT3,
            "cards": [0, 1, 3, 4, 5, 6, 10, 11],
            "text": (
                "A chatbot doesn't look up an answer and print it. It writes the reply one word piece at a time. "
                "Take the video's sentence: \"The capital of France is...\" The model gives every word piece it knows a score "
                "for how likely it is to come next. Paris scores highest, so Paris usually comes out. Then it adds Paris to the "
                "text and starts again: score every piece, pick one, add it, repeat, until the reply is done. One piece at a "
                "time: that's the whole trick.\n\n"
                "The scores on screen in the video (92 for Paris, 4 for \"a\", 3 for \"the\", 1 for Lyon) are an illustration. "
                "The video says so: the scores are made up, the mechanism is not.\n\n"
                "Where do the real scores come from? From training. The model learned which pieces tend to follow which from "
                "billions of words of text. For scale: OpenAI's 2020 paper on GPT-3 describes it as an autoregressive language "
                "model, meaning it predicts each next piece from the ones before it, and says all GPT-3 models were trained on a "
                "total of 300 billion tokens.\n\n"
                "Why this matters for you: everything a chatbot writes comes out of this loop. A reply sounds natural because "
                "each piece was a likely next piece. Nothing in the loop, by itself, checks that the sentence is true."
            ),
        },
        {
            "name": "About 200,000 word pieces",
            "link": TIK,
            "cards": [2, 7, 8, 9],
            "text": (
                "The video says the model scores every word piece it knows: about two hundred thousand. Those pieces are called "
                "tokens, and the full list is the model's vocabulary. GPT-4o uses a tokenizer called o200k_base, which OpenAI "
                "publishes in its open-source tiktoken library. Its vocabulary holds about 200,000 entries (200,019 when a few "
                "special control tokens are counted).\n\n"
                "A token is not always a word. OpenAI explains that a token can be a character, part of a word, a whole word or "
                "punctuation, and that spaces change how text is split. As a rule of thumb for English, OpenAI gives 1 token as "
                "about 4 characters, and 100 tokens as about 75 words.\n\n"
                "Spaces matter more than you'd think. In o200k_base, \" strawberry\" with a space in front, as it appears inside "
                "a question, is one token. Written alone with no space, \"strawberry\" becomes three pieces: st, raw, berry. "
                "OpenAI's help page warns that red, Red and red with a leading space can be encoded differently, and that a token "
                "ID from one model should not be assumed for another.\n\n"
                "Why it matters: the model never handles your text as letters, or even as words. It handles IDs from this list "
                "of about 200,000 pieces. That's the root of the strawberry mistake (see the chapter Why AI said strawberry has two R's), and the reason chatbot services "
                "count usage, limits and costs in tokens rather than words."
            ),
        },
        {
            "name": "Fluent is not true",
            "link": GPT4,
            "cards": [11, 12, 13, 14, 15],
            "text": (
                "The video ends on a rule: fluent is not true. A chatbot's sentences sound right because it learned the odds of "
                "which piece follows which from billions of words of text. Those odds reward what sounds like a good answer. "
                "They don't, by themselves, guarantee a correct one.\n\n"
                "The video shows both sides. Asked \"What is a black hole?\", the chatbot gives a smooth, correct answer: a "
                "region of space where gravity is so strong that not even light can escape. Asked \"How many r's are in "
                "strawberry?\", chatbots gave answers like \"There are two r's in strawberry\" in 2024; TechCrunch reported that "
                "GPT-4o and Claude answered two. The answer is three. Both replies came out of the same loop, in the same "
                "confident tone.\n\n"
                "The makers say this too. In its GPT-4 technical report (2023), OpenAI wrote that GPT-4 \"still is not fully "
                "reliable\" and that it \"hallucinates\" facts and makes reasoning errors. The report adds that great care should "
                "be taken with model outputs, particularly in high-stakes contexts. The chapter on six court cases shows what happens when someone "
                "forgets this in a courtroom.\n\n"
                "How to use this: treat a chatbot's tone as information about style, not about accuracy. When the answer "
                "matters (a date, a name, a quote, a number), check it against a source you can open. Next time it sounds sure, "
                "remember: it's predicting."
            ),
        },
    ],
}
