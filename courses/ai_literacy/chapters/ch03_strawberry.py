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
        "summary": "In 2024, top chatbots said strawberry has two R's. It has three. The likely cause: a chatbot never sees letters. Text is first cut into chunks called tokens, and inside a question GPT-4o reads \" strawberry\" as a single token, number 101830. Asking it to spell the word out first usually helps.",
    },
    "core": [
        ("Top chatbots were asked how many R's are in strawberry. What did they answer?",
         "Two. The right answer is three.",
         "Count them yourself first", TC),
        ("Why do chatbots miscount the R's in strawberry?",
         "Likely because they never see the letters: inside a question, the whole word reaches them as one token, one number.",
         "What does it actually receive?", TC),
        ("You want a chatbot to count the letters in a word. How can you help it?",
         "Ask it to spell the word out letter by letter first, then count.",
         "Think of a dictation exercise", TOKPAGE),
        ("Before a chatbot reads your question, what happens to the text?",
         "It is cut into chunks called tokens, and each token is turned into a number.",
         "Think of a paper shredder", TC),
        ("Why does spelling a word out help a chatbot count its letters?",
         "Spelled out, each letter becomes its own token, so the letters are now in the text it reads.",
         "After that, what can it see?", TIK),
        ("Why does spelling out only usually fix a letter count?",
         "It makes the task easier, not certain: the chatbot is still predicting and can still slip.",
         "Think of training wheels", TOKPAGE),
    ],
    "deeper": [
        ("Why is strawberry one token inside a question but three on its own?",
         "The space in front changes the cut: \" strawberry\" is one token, \"strawberry\" alone is \"st\", \"raw\", \"berry\".",
         "What does a sentence add before a word?", TIK),
        ("When a model sees the word \"the\", what does it get instead of the letters T, H, E?",
         "One code for what \"the\" means, with no spelling inside it.",
         "Think of an emoji", TC),
        ("Why don't chatbots simply read text letter by letter?",
         "It would take too much computing for the model designs chatbots use today, a researcher told TechCrunch.",
         "Think about the price of reading", TC),
        ("Why is \"it never sees the letters\" only the likely explanation of the strawberry mistake?",
         "It fits the evidence, but no one has yet traced exactly how a model reached that answer.",
         "Think of a detective's theory", TC),
        ("Why can't a token number from one model be reused for another?",
         "Each model cuts text with its own list of tokens, so the numbers differ.",
         "Think of currencies", OAI_TOK),
        ("Where can you see how a sentence is cut into tokens?",
         "OpenAI's Tokenizer page shows the tokens for any text you paste.",
         "The makers have a tool", TOKPAGE),
        ("For the same text, how much longer in tokens can one language be than another?",
         "Up to 15 times longer, a study of tokenizers found.",
         "Think of translation", PETROV),
        ("Why does needing more tokens for the same message cost the user?",
         "Services charge by the token, so the same message costs more.",
         "Think of the bill", PETROV),
        ("In an analysis of 52 languages, which language needed the fewest tokens per message?",
         "English.",
         "Count the tokens in your own language", YJ),
    ],
    "notes": [
        {
            "name": "What the model gets is not letters",
            "link": TC,
            "cards": ["c0", "c1", "c3", "d0", "d1", "d2", "d3"],
            "text": (
                "How many R's are in strawberry? Top chatbots said two, including GPT-4o and Claude. The answer is "
                "three.\n\n"
                "The likely reason is not that the model can't count, but that it never sees the letters. Before a model reads "
                "text, the text is cut into chunks called tokens, and each token becomes a number. In GPT-4o, \" strawberry\" "
                "with the space it has inside a question is a single token, number 101830. Written alone with no space, the "
                "same word is cut into \"st\", \"raw\", \"berry\". Either way, ten letters are folded into one or a few "
                "numbers, so counting R's means guessing what's inside.\n\n"
                "An AI researcher put it this way to TechCrunch: when a model sees the word \"the\", it has one encoding of "
                "what \"the\" means, \"but it does not know about T, H, E.\" Why not feed models letters instead? Another "
                "researcher told TechCrunch it would probably be best, but that it would take too much computing for the "
                "transformer models chatbots are built on.\n\n"
                "This is the likely cause, not a proven one. Nobody can yet watch every step of how a model reached a given "
                "answer, and models change from one version to the next. The explanation fits the evidence: the mistake "
                "shows up wherever a task depends on single letters.\n\n"
                "Sources: TechCrunch, Why AI can't spell 'strawberry', 27 August 2024, quoting Matthew Guzdial (University "
                "of Alberta) and Sheridan Feucht (Northeastern University): "
                "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/; OpenAI's tiktoken library, GPT-4o's "
                "o200k_base tokenizer: https://github.com/openai/tiktoken"
            ),
        },
        {
            "name": "Spell it out first",
            "link": TOKPAGE,
            "cards": ["c2", "c4", "c5", "d5"],
            "text": (
                "A simple prompt usually fixes the count: \"Spell strawberry letter by letter, then count the r's.\" The "
                "chatbot writes s-t-r-a-w-b-e-r-r-y, then counts three r's.\n\n"
                "It works because of the tokens. Written as s-t-r-a-w-b-e-r-r-y, the word becomes ten tokens in GPT-4o, one "
                "per letter. Once the model has written the letters out, they are part of the text it reads next, so counting "
                "no longer means guessing what is folded inside one number. The model is still predicting one token at a "
                "time; it is just predicting from text where the letters are visible.\n\n"
                "Usually, not always. Spelling out makes the task easier, not certain: the model can still skip or double a "
                "letter. When a letter count, a spelling or a character limit really matters, count yourself.\n\n"
                "You can watch the cutting happen. OpenAI's Tokenizer page shows how any text you paste is split into tokens, "
                "and the open-source tiktoken library does the same in code. Try a word, then the same word with a space in "
                "front, then spelled out letter by letter, and compare the chunks.\n\n"
                "Sources: OpenAI Tokenizer: https://platform.openai.com/tokenizer; OpenAI's tiktoken library: "
                "https://github.com/openai/tiktoken"
            ),
        },
        {
            "name": "Tokens are not equal across languages",
            "link": PETROV,
            "cards": ["d4", "d6", "d7", "d8"],
            "text": (
                "The same message can take far more tokens in one language than in another. Services charge and limit by the "
                "token, so that gap has a price.\n\n"
                "A university team compared how tokenizers, the tools that cut text into tokens, handle the same text "
                "translated into many languages. The lengths differed by up to 15 times in some cases, and the gap stayed "
                "even in tokenizers built for many languages. The authors name three costs for the languages that need more "
                "tokens: a higher price for commercial AI services, longer processing time, and less room for content in what "
                "the model can read at once.\n\n"
                "An independent analysis ran short messages in 52 languages through OpenAI's tokenizers. English came out "
                "shortest, with a median of 7 tokens per message; Burmese came out longest, with a median of 72. Hindi and "
                "Bengali needed about 5 times as many tokens as English.\n\n"
                "Token numbers and cuts also differ from one model to the next, so a count measured on one model doesn't carry "
                "over to another. When a result depends on how text is cut (letters, length, cost per message), test it with "
                "the tool for the model you use.\n\n"
                "Sources: Petrov and colleagues (University of Oxford), Language Model Tokenizers Introduce Unfairness Between "
                "Languages, 2023: https://arxiv.org/abs/2305.15425; Yennie Jun, All languages are NOT created (tokenized) "
                "equal, 2023: https://www.artfish.ai/p/all-languages-are-not-created-tokenized"
            ),
        },
    ],
}
