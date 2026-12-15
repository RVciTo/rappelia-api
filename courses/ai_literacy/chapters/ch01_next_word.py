GPT3 = "https://arxiv.org/abs/2005.14165"
TIK = "https://github.com/openai/tiktoken"
OAI_TOK = "https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"
GPT4 = "https://arxiv.org/abs/2303.08774"
SAMPLE = "https://arxiv.org/abs/1904.09751"
JI = "https://arxiv.org/abs/2202.03629"

CHAPTER = {
    "meta": {
        "id": "next_word",
        "order": 1,
        "title": "Your chatbot isn't answering, it's predicting",
        "videoId": "201-nextWord-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "A chatbot doesn't look up an answer: it predicts. It writes one word piece at a time (a short word, or a chunk of a longer one), each time picking a likely next piece. That's why it sounds fluent, and why it can be fluently wrong.",
    },
    "core": [
        ("What is a word piece, in the way a chatbot reads and writes?",
         "A short word or a chunk of a longer one. A chatbot handles text in these pieces.",
         "Sometimes smaller than a word", OAI_TOK),
        ("When a chatbot replies, what is it doing instead of looking up an answer?",
         "Predicting: it writes the reply one word piece at a time, picking a likely next piece each time.",
         "Not search, but a forecast", GPT3),
        ("Before it writes its next word piece, what does a chatbot give every piece it knows?",
         "A score for how likely that piece is to come next.",
         "A number for each candidate", GPT3),
        ("\"The capital of France is...\" Which word piece gets the top score?",
         "Paris, so Paris usually comes next.",
         "Finish the sentence yourself", GPT3),
        ("After a chatbot picks a word piece, what happens next?",
         "It adds the piece to the text and repeats the same step for the following piece, until the reply is done.",
         "Score, pick, and then...", GPT3),
        ("Why does a chatbot sound so fluent?",
         "Each piece it writes is a likely next piece, learned from huge amounts of human writing.",
         "Where its odds come from", GPT3),
        ("Why can a chatbot sound sure and still be wrong?",
         "It picks what is likely to come next, not what has been checked as true.",
         "Probable is not the same as...", GPT4),
        ("A chatbot gives you a date and a quote for a report, in a confident tone. What should you do before using them?",
         "Confirm each one in a source you can open. A confident tone says nothing about accuracy.",
         "Sounding sure is not evidence", GPT4),
    ],
    "deeper": [
        ("Why does a chatbot pick the top-scoring piece only most of the time?",
         "Most chat apps add a little chance to each pick, so a less likely piece sometimes wins.",
         "Why one question can get new replies", SAMPLE),
        ("What goes wrong if a model always takes the single top-scoring piece?",
         "Its text tends to become bland and strangely repetitive.",
         "Too safe a choice", SAMPLE),
        ("Where does a chatbot's sense of which piece comes next come from?",
         "From training: it read huge amounts of text and learned which pieces tend to follow which.",
         "Before you ever typed a word", GPT3),
        ("A chatbot's help page talks about tokens. What is a token?",
         "The makers' name for a word piece, the unit a model reads and writes.",
         "Same thing, the technical word", OAI_TOK),
        ("About how many different word pieces can GPT-4o choose from?",
         "About 200,000.",
         "More than in a big dictionary", TIK),
        ("Why can the same word be cut into different word pieces?",
         "What comes before it changes the cut: \" strawberry\" with a space in front is one piece in GPT-4o, alone it is three.",
         "Look at what sits ahead of the word", TIK),
        ("Why do chatbot services count usage and limits in tokens rather than words?",
         "Because the model reads and writes word pieces, not words, so that is the unit of its work.",
         "Think about what it really handles", OAI_TOK),
        ("What did OpenAI's own GPT-4 report (2023) warn about the model?",
         "That it is not fully reliable: it can make up facts and make reasoning errors.",
         "The makers' own warning", GPT4),
        ("In a 2022 review of research on AI text generation, what problem stayed even as the text got smoother?",
         "The systems still tended to produce made-up content.",
         "Smooth is not the same as sound", JI),
    ],
    "notes": [
        {
            "name": "Score, pick, repeat: how a chatbot writes",
            "link": GPT3,
            "cards": ["c1", "c2", "c3", "c4", "c5", "d0", "d1", "d2"],
            "text": (
                "A chatbot writes its reply one word piece at a time. A word piece is a short word or a chunk of a longer one: "
                "\"straw\" and \"berry\" can be two pieces of one word. For each new piece, the model scores every piece it "
                "knows for how likely it is to come next, picks a likely one, adds it to the text and starts again.\n\n"
                "Take \"The capital of France is...\". Paris gets the top score, so Paris usually comes next. Usually, not "
                "always: most chat apps add a little chance to each pick, so a less likely piece sometimes wins. That is why "
                "the same question can get a slightly different reply each time. Researchers found that always taking the top "
                "piece tends to give text that is \"bland and strangely repetitive\" (Holtzman and colleagues, 2019).\n\n"
                "The scores come from training. Before anyone chats with it, the model reads a huge amount of text and learns "
                "which pieces tend to follow which. OpenAI's 2020 paper on GPT-3 calls this kind of model autoregressive: it "
                "predicts each next piece from the pieces before it. All GPT-3 models were trained on a total of 300 billion "
                "tokens, the technical name for word pieces.\n\n"
                "Everything a chatbot writes comes out of this loop. A reply sounds natural because each piece was a likely "
                "next piece. Nothing in the loop, by itself, checks that the sentence is true."
            ),
        },
        {
            "name": "About 200,000 word pieces",
            "link": TIK,
            "cards": ["c0", "d3", "d4", "d5", "d6"],
            "text": (
                "The full list of word pieces a model can use is its vocabulary. GPT-4o's list has about 200,000 pieces. Its "
                "makers call a word piece a token, and the tool that cuts text into tokens a tokenizer.\n\n"
                "GPT-4o's tokenizer is called o200k_base, and OpenAI publishes it in its open-source tiktoken library. Its "
                "vocabulary holds 200,019 entries when a few special control tokens are counted. A token is not always a word: "
                "OpenAI's help page says it can be a single character, part of a word, a whole word or punctuation. As a rule "
                "of thumb for English, OpenAI gives one token as about 4 characters, and 100 tokens as about 75 words.\n\n"
                "What comes before a word changes how it is cut. Inside a sentence, \" strawberry\" with its space in front is "
                "one token in GPT-4o's tokenizer. Written alone with no space, \"strawberry\" becomes three: st, raw, berry. "
                "OpenAI warns that red, Red and red with a space in front can each be encoded differently, and that token "
                "numbers differ from one model to another.\n\n"
                "The model never handles your text as letters, or even as words: it handles numbers from this list. That is "
                "why counting letters trips chatbots up, and why chatbot services count usage, limits and costs in tokens "
                "rather than words."
            ),
        },
        {
            "name": "Fluent is not true",
            "link": JI,
            "cards": ["c6", "c7", "d7", "d8"],
            "text": (
                "A chatbot can sound right and be wrong in the same confident tone. Its sentences read well because it learned "
                "from huge amounts of human writing which pieces tend to follow which. Those odds reward what sounds like a "
                "good answer. They don't, on their own, guarantee a correct one.\n\n"
                "Two questions show both sides. Asked \"What is a black hole?\", a chatbot gives a smooth, correct answer: a "
                "region of space where gravity is so strong that not even light can escape. Asked \"How many r's are in "
                "strawberry?\", top chatbots said two in 2024, as TechCrunch reported for GPT-4o and Claude. The answer is "
                "three. Both replies came out of the same loop.\n\n"
                "The makers say so too. In its GPT-4 technical report (2023), OpenAI wrote that GPT-4 \"still is not fully "
                "reliable\" and that it \"hallucinates\" facts and makes reasoning errors. Independent researchers reached the "
                "same point from the outside: a 2022 review of research on AI text generation, by Ziwei Ji and colleagues at "
                "the Hong Kong University of Science and Technology, found that as the text became more fluent and coherent, "
                "the systems stayed prone to producing made-up content.\n\n"
                "So treat a chatbot's tone as a sign of style, not of accuracy. When the answer matters (a date, a name, a "
                "quote, a number), confirm it in a source you can open."
            ),
        },
    ],
}
