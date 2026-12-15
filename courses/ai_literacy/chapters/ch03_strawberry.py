TC = "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/"
TIK = "https://github.com/openai/tiktoken"
OAI_TOK = "https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"
TOKPAGE = "https://platform.openai.com/tokenizer"
YJ = "https://www.artfish.ai/p/all-languages-are-not-created-tokenized"
PETROV = "https://arxiv.org/abs/2305.15425"

CHAPTER = {
    "meta": {
        "id": "strawberry",
        "order": 2,
        "title": "Why AI said strawberry has two R's",
        "videoId": "203-strawberry-EN",
        "videoURL": None,
        "durationSeconds": 38,
        "summary": "In 2024, top chatbots said strawberry has two R's. It has three. The likely cause: a chatbot never sees letters. Text is first cut into word pieces, and inside a question GPT-4o reads \" strawberry\" as a single piece, number 101830. Asking it to spell the word out first usually helps.",
    },
    "core": [
        ("In 2024, what did top chatbots answer to \"How many R's are in strawberry?\"",
         "Two. The right answer is three.",
         "Count them yourself first", TC),
        ("Before a chatbot reads your question, what happens to the text?",
         "It is cut into word pieces, and each piece is turned into a number.",
         "Chunks first, then codes", TC),
        ("Inside a question, how many word pieces is strawberry for GPT-4o?",
         "One: with the space before it, the whole word is a single piece.",
         "Fewer than its letters", TIK),
        ("What is the likely reason chatbots miscount the R's in strawberry?",
         "They get the word as one number, not as letters, so they must guess what's inside.",
         "What does it actually receive?", TC),
        ("What prompt trick usually helps a chatbot count the letters in a word?",
         "Ask it to spell the word out letter by letter first, then count.",
         "Make the letters visible", TOKPAGE),
        ("Why does spelling a word out help a chatbot count its letters?",
         "Spelled out, each letter becomes its own piece, so the letters are now in the text it reads.",
         "After spelling, what can it see?", TIK),
        ("Why does spelling out only usually fix a letter count?",
         "It makes the task easier, not certain: the chatbot is still predicting and can still slip.",
         "Help, not a guarantee", TOKPAGE),
        ("A chatbot tells you how many letters a long word has. How far should you trust the count?",
         "Not much. Have it spell the word out first, or count yourself.",
         "Remember the strawberry", TC),
    ],
    "deeper": [
        ("Why is strawberry one word piece inside a question but three on its own?",
         "The space in front changes the cut: \" strawberry\" is one piece, \"strawberry\" alone is st, raw, berry.",
         "Look at what sits ahead of it", TIK),
        ("When a model sees the word \"the\", what is missing from what it gets?",
         "The letters T-H-E: it holds one code for what \"the\" means.",
         "Meaning versus spelling", TC),
        ("Why don't chatbots simply read text letter by letter?",
         "It takes too much computing for today's model designs, researcher Sheridan Feucht told TechCrunch.",
         "Think about the price of reading", TC),
        ("Why is \"it never sees the letters\" only the likely explanation of the strawberry mistake?",
         "It fits the evidence, but nobody can watch exactly how a model reached its answer.",
         "Plausible, not proven", TC),
        ("Why can't a token number from one model be reused for another?",
         "Each model cuts text with its own list of pieces, so the numbers differ.",
         "Different makers, different dictionaries", OAI_TOK),
        ("Where can you see how a sentence is cut into word pieces?",
         "OpenAI's Tokenizer page shows the pieces for any text you paste.",
         "The makers offer a free viewer", TOKPAGE),
        ("For the same text, how much longer in word pieces can one language be than another?",
         "Up to 15 times longer, an Oxford team found in 2023.",
         "Far more than double", PETROV),
        ("Why does needing more word pieces for the same message cost the user?",
         "Services charge by the piece, so the same message costs more.",
         "Think of the bill", PETROV),
        ("In a 2023 analysis of 52 languages, which language needed the fewest word pieces per message?",
         "English.",
         "The language most training text is in", YJ),
    ],
    "notes": [
        {
            "name": "What the model gets is not letters",
            "link": TC,
            "cards": ["c0", "c1", "c2", "c3", "d0", "d1", "d2", "d3"],
            "text": (
                "How many R's are in strawberry? In 2024, top chatbots said two; TechCrunch reported that answer from GPT-4o "
                "and Claude. The answer is three.\n\n"
                "The likely reason is not that the model can't count, but that it never sees the letters. Before a model reads "
                "text, the text is cut into word pieces, and each piece becomes a number. In GPT-4o, \" strawberry\" with the "
                "space it has inside a question is a single piece, number 101830. Written alone with no space, the same word is "
                "three pieces: st, raw, berry. Either way, ten letters are folded into one or a few numbers, so counting R's "
                "means guessing what's inside.\n\n"
                "AI researcher Matthew Guzdial (University of Alberta) put it this way to TechCrunch: when a model sees the "
                "word \"the\", it has one encoding of what \"the\" means, \"but it does not know about T, H, E.\" Why not feed "
                "models letters instead? Sheridan Feucht, a PhD student at Northeastern University, told TechCrunch it would "
                "probably be best, but that it was computationally infeasible for the transformer models chatbots are built "
                "on.\n\n"
                "This is the likely cause, not a proven one. Nobody can watch step by step how a model reached a given answer, "
                "and models change from one version to the next. The explanation fits the evidence: the mistake shows up "
                "wherever a task depends on single letters."
            ),
        },
        {
            "name": "Spell it out first",
            "link": TOKPAGE,
            "cards": ["c4", "c5", "c6", "c7", "d5"],
            "text": (
                "A simple prompt usually fixes the count: \"Spell strawberry letter by letter, then count the r's.\" The "
                "chatbot writes s-t-r-a-w-b-e-r-r-y, then counts three r's.\n\n"
                "It works because of the word pieces. Written as s-t-r-a-w-b-e-r-r-y, the word becomes ten pieces in GPT-4o, "
                "one per letter. Once the model has written the letters out, they are part of the text it reads next, so "
                "counting no longer means guessing what is folded inside one number. The model is still predicting one piece "
                "at a time; it is just predicting from text where the letters are visible.\n\n"
                "Usually, not always. Spelling out makes the task easier, not certain: the model can still skip or double a "
                "letter. When a letter count, a spelling or a character limit really matters, count yourself.\n\n"
                "You can watch the cutting happen. OpenAI's Tokenizer page shows how any text you paste is split into pieces, "
                "and the open-source tiktoken library does the same in code. Try a word, then the same word with a space in "
                "front, then spelled out letter by letter, and compare the pieces."
            ),
        },
        {
            "name": "Word pieces are not equal across languages",
            "link": PETROV,
            "cards": ["d4", "d6", "d7", "d8"],
            "text": (
                "The same message can take far more word pieces in one language than in another. Services charge and limit by "
                "the piece, so that gap has a price.\n\n"
                "In 2023, Aleksandar Petrov and colleagues at the University of Oxford compared how tokenizers, the tools that "
                "cut text into pieces, handle the same text translated into many languages. The lengths differed by up to 15 "
                "times in some cases, and the gap stayed even in tokenizers built for many languages. The authors name three "
                "costs for the languages that need more pieces: a higher price for commercial AI services, longer processing "
                "time, and less room for content in what the model can read at once.\n\n"
                "An independent analysis the same year, by AI researcher Yennie Jun, ran short messages in 52 languages "
                "through OpenAI's tokenizers. English came out shortest, with a median of 7 pieces per message; Burmese came "
                "out longest, with a median of 72. Hindi and Bengali needed about 5 times as many pieces as English.\n\n"
                "Token numbers and cuts also differ from one model to the next, so a count measured on one model doesn't carry "
                "over to another. When a result depends on how text is cut (letters, length, cost per message), test it with "
                "the tool for the model you use."
            ),
        },
    ],
}
