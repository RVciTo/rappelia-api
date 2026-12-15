TC = "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/"
TIK = "https://github.com/openai/tiktoken"
OAI_TOK = "https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"
TOKPAGE = "https://platform.openai.com/tokenizer"
YJ = "https://www.artfish.ai/p/all-languages-are-not-created-tokenized"

CHAPTER = {
    "meta": {
        "id": "strawberry",
        "order": 2,
        "title": "Why AI said strawberry has two R's",
        "videoId": "203-strawberry-EN",
        "videoURL": None,
        "durationSeconds": 38,
        "summary": "In 2024, top chatbots said strawberry has two R's. The answer is three. The model never sees those letters: text is first cut into tokens, and to GPT-4o \"strawberry\" in your question is one token, ID 101830. Asking it to spell the word out first usually helps.",
    },
    "cards": [
        ("In 2024, what did top chatbots answer to \"How many R's are in strawberry?\"",
         "Two. TechCrunch reported that answer from GPT-4o and Claude. The right answer is three.",
         "Count them yourself first", TC),
        ("Before a model reads your question, what happens to the text?",
         "It is cut into chunks called tokens.",
         "Chunks with a name", TC),
        ("In GPT-4o's tokenizer, how many tokens is \"strawberry\" inside the question?",
         "One token, not ten letters.",
         "Fewer than you'd think", TIK),
        ("To GPT-4o, what is \"strawberry\" in your question?",
         "Just a number: token ID 101830. Ten letters, folded into one ID.",
         "Six digits", TIK),
        ("Why does counting the R's in strawberry mean guessing for the model?",
         "The letters aren't in its input. It only gets one token ID, so it has to guess what's inside.",
         "What does it actually receive?", TC),
        ("What prompt trick usually helps a chatbot count the letters in a word?",
         "Ask it to spell the word out letter by letter first, then count.",
         "Make the letters visible", TOKPAGE),
        ("Why can spelling a word out help the model count its letters?",
         "Spelled out, each letter lands in its own token, so the letters are now in the text the model reads.",
         "Count the pieces after spelling", TIK),
        ("According to AI researcher Matthew Guzdial, what does a model know when it sees the word \"the\"?",
         "One encoding of what \"the\" means, not the letters T, H, E.",
         "Meaning versus spelling", TC),
        ("Is a token ID the same in every model?",
         "No. Token IDs depend on the tokenizer; OpenAI warns not to assume an example ID applies to every model.",
         "Each tokenizer has its own list", OAI_TOK),
        ("Why don't language models simply read text letter by letter?",
         "Researcher Sheridan Feucht told TechCrunch in 2024 that it would probably be best, but it was computationally infeasible for transformers.",
         "Think about the cost", TC),
        ("Besides spelling, where else does tokenization treat users unequally?",
         "Across languages: in a 2023 analysis, some languages needed up to 10 times more tokens than English for the same message.",
         "Think beyond English", YJ),
        ("Why does needing more tokens for the same message matter?",
         "It costs more money, takes longer to run, and fits less into the model's fixed context window.",
         "Three practical costs", YJ),
        ("A chatbot instantly tells you how many letters are in a long word. How far should you trust it?",
         "Not much: letter counts hit its token blind spot. Ask it to spell the word out first, or count yourself.",
         "What does the model really see?", TC),
        ("You want to see how a sentence is cut into tokens. Where can you check?",
         "In OpenAI's Tokenizer tool, or in code with OpenAI's open-source tiktoken library.",
         "OpenAI offers a tool for this", TOKPAGE),
    ],
    "notes": [
        {
            "name": "What the model gets is not letters",
            "link": TC,
            "cards": [0, 1, 2, 3, 4, 7, 9],
            "text": (
                "How many R's are in strawberry? In 2024, top chatbots said two. TechCrunch reported the answer from GPT-4o "
                "and Claude in August 2024. The answer is three.\n\n"
                "The reason is not that the model can't count. It's that the model never sees those letters. Text is first cut "
                "into chunks called tokens, and each token is turned into a number. In GPT-4o's tokenizer, \"strawberry\" inside "
                "your question is one token with the ID 101830. Ten letters, folded into one ID. To the model, it's just this "
                "number. So counting R's means guessing what's inside.\n\n"
                "AI researcher Matthew Guzdial (University of Alberta) put it this way to TechCrunch: when a model sees the "
                "word \"the\", it has one encoding of what \"the\" means, \"but it does not know about T, H, E.\" The model might "
                "know that the tokens \"straw\" and \"berry\" make up strawberry, TechCrunch explains, without knowing the "
                "letters s, t, r, a, w, b, e, r, r, y in that order.\n\n"
                "Why not let models read letters directly? Sheridan Feucht, a PhD student at Northeastern University who studies "
                "interpretability, told TechCrunch it is probably best to let models look at characters without tokenization, "
                "but that it was computationally infeasible for transformers. Feucht also doubted there is such a thing as a "
                "perfect tokenizer. So the blind spot is built into how today's chatbots read, and it shows up wherever a task "
                "depends on single letters."
            ),
        },
        {
            "name": "Spell it out first",
            "link": TOKPAGE,
            "cards": [5, 6, 12, 13],
            "text": (
                "The video ends with a fix you can try: ask the chatbot to spell the word out first. \"Spell strawberry letter by "
                "letter, then count the r's.\" The reply in the video: s-t-r-a-w-b-e-r-r-y. Three r's. That usually helps.\n\n"
                "Why it works follows from the tokens. Inside a question, \" strawberry\" is a single token in GPT-4o's tokenizer. "
                "Written as s-t-r-a-w-b-e-r-r-y, the same word becomes ten tokens, one per letter. Once the model has written "
                "the letters out, they are part of the text it reads next, and counting no longer means guessing what's inside "
                "one ID. The model is still predicting, one piece at a time; it's just predicting from text "
                "where the letters are visible.\n\n"
                "\"Usually\" matters. Spelling out makes the task easier, not guaranteed. For anything where a letter count, a "
                "spelling or a character limit really matters, count yourself.\n\n"
                "You can see tokens for yourself. OpenAI's Tokenizer page shows how a piece of text is split into tokens, and "
                "OpenAI's open-source tiktoken library does the same in code. Try a word you know, then the same word with a "
                "space in front, then spelled out letter by letter, and compare the pieces."
            ),
        },
        {
            "name": "Tokens are not equal across languages",
            "link": YJ,
            "cards": [8, 10, 11, 13],
            "text": (
                "The strawberry problem has a bigger cousin: languages. In a 2023 analysis, AI researcher Yennie Jun ran the same short messages, translated into "
                "52 languages (Amazon's MASSIVE dataset), through OpenAI's tokenizers and counted the tokens.\n\n"
                "English came out shortest, with a median of 7 tokens per message. Burmese came out longest, with a median of "
                "72. Languages such as Hindi and Bengali, spoken by over 800 million people, needed about 5 times as many tokens "
                "as English, and some languages needed up to 10 times more to express the same message. TechCrunch's 2024 "
                "article on the strawberry problem cites the same finding.\n\n"
                "Why it matters: services charge and limit by tokens, not words. Jun lists three consequences of a longer "
                "token count: it costs more money, it takes longer to run, and less information fits into the model's fixed "
                "context window. Same question, different price and capacity, depending on the language you ask it in.\n\n"
                "Token IDs and splits also differ from one tokenizer to the next, so a count measured for one model doesn't "
                "carry over to another. The habit to keep: when a result depends on how text is split (letters, word counts, "
                "cost per message), test it with the tool for the model you use."
            ),
        },
    ],
}
