GPT3 = "https://arxiv.org/abs/2005.14165"
TIK = "https://github.com/openai/tiktoken"
OAI_TOK = "https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"
GPT4 = "https://arxiv.org/abs/2303.08774"
SAMPLE = "https://arxiv.org/abs/1904.09751"
JI = "https://arxiv.org/abs/2202.03629"
TC = "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/"
IGPT = "https://arxiv.org/abs/2203.02155"

CHAPTER = {
    "meta": {
        "id": "next_word",
        "order": 1,
        "title": "Your chatbot isn't answering, it's predicting",
        "videoId": "201-nextWord-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "Finish this: \"The capital of France is...\" A chatbot does the same. On its own, it doesn't look up an answer: it predicts. It reads and writes text in chunks (\"strawberry\" can be \"st\", \"raw\", \"berry\"), called tokens, and each time it picks a likely next chunk. That's why it sounds fluent, and why it can be fluently wrong.",
    },
    "core": [
        ("Finish this: \"The capital of France is...\" Which next word does a chatbot score highest?",
         "Paris, so Paris usually comes next.",
         "Finish it in your head", GPT3),
        ("On its own, with no search tool, how does a chatbot produce a reply?",
         "It predicts: it picks a likely next chunk of text, adds it to the reply, then repeats.",
         "Think of autocomplete", GPT3),
        ("With no search tool, a chatbot says in smooth, sure words that a nearby museum opens on Mondays. What should you look at before going?",
         "The museum's own opening hours. The chatbot predicts likely text, so a sure sentence is not proof.",
         "Who runs the place?", GPT4),
        ("A chatbot reads \"strawberry\" in chunks such as \"st\", \"raw\", \"berry\". What are these chunks called?",
         "Tokens. A token is a chunk of text: a short word or part of a longer one.",
         "Like coins at an arcade", OAI_TOK),
        ("Where did a chatbot learn which chunk tends to come next?",
         "From training: it read billions of words of human writing and learned which chunks follow which.",
         "Before you ever typed", GPT3),
        ("Why can the same question get a different reply each time?",
         "Chat apps add a little chance to each pick, so a less likely chunk sometimes wins.",
         "Why isn't it a vending machine?", SAMPLE),
    ],
    "deeper": [
        ("What goes wrong if a model always takes the top-scoring chunk?",
         "Its text tends to become bland and strangely repetitive.",
         "Too safe a choice", SAMPLE),
        ("About how many different tokens can GPT-4o choose from?",
         "About 200,000.",
         "The size of its menu", TIK),
        ("Why can the same word be cut into different tokens?",
         "What comes before it changes the cut: \" strawberry\" with a space in front is one token in GPT-4o.",
         "Mid-sentence or alone?", TIK),
        ("Why do chatbot services count usage and limits in tokens rather than words?",
         "Tokens are the unit the model reads and writes, so they measure its work.",
         "Think of a meter", OAI_TOK),
        ("Why does counting the letters in a word trip a chatbot up?",
         "It handles a number for each chunk, so the letters inside a chunk are hidden from it.",
         "What does it actually receive?", TC),
        ("In the score, pick and repeat loop, which step checks that a sentence is true?",
         "None: nothing in the loop, by itself, checks the facts.",
         "Look for a missing step", GPT3),
        ("What warning do chatbot makers themselves give about their models?",
         "That a model can make up facts and make reasoning errors, so it is not fully reliable.",
         "Read their own report", GPT4),
        ("As AI text got smoother, what problem did a review of the research find stayed?",
         "The systems still tended to produce made-up content.",
         "Smooth is not sound", JI),
    ],
    # Go-deeper cards added after the course was published: (fixed deck position, front, back, hint, link).
    # Never change a position once merged. Note keys continue the "d" numbers.
    "added": [
        (452,
         "A chatbot gets extra training on example answers and people's rankings, so it answers helpfully. After that training, how does it still write each reply?",
         "By prediction: it adds one likely chunk of text after another.",
         "Think about the loop", IGPT),
    ],
    "notes": [
        {
            "name": "Score, pick, repeat: how a chatbot writes",
            "link": GPT3,
            "cards": ["c0", "c1", "c4", "c5", "d0", "d5", "d8"],
            "text": (
                "Finish this sentence: \"The capital of France is...\" You thought of Paris. A chatbot does something "
                "similar. On its own, without a search tool, it doesn't look the answer up: it predicts. It gives every chunk "
                "of text it knows a score for how likely it is to come next, picks a likely one, adds it to the reply and "
                "starts again.\n\n"
                "Paris gets the top score, so Paris usually comes next. Usually, not always: most chat apps add a little "
                "chance to each pick, so a less likely chunk sometimes wins. That is why the same question can get a slightly "
                "different reply each time. Researchers found that always taking the top chunk tends to give text that is "
                "\"bland and strangely repetitive\".\n\n"
                "The scores come from training. Before anyone chats with it, the model reads billions of words of human "
                "writing and learns which chunks tend to follow which. Researchers call this kind of model autoregressive: it "
                "predicts each next chunk from the chunks before it. A chatbot is then trained further, so that it answers "
                "questions helpfully: on example answers people wrote, which researchers call instruction tuning, and often "
                "on people's rankings of its replies. It still writes by predicting.\n\n"
                "Everything a chatbot writes comes out of this loop. A reply sounds natural because each chunk was a likely "
                "next chunk. Nothing in the loop, by itself, checks that the sentence is true.\n\n"
                "Sources: Brown and colleagues (OpenAI), Language Models are Few-Shot Learners, 2020, the GPT-3 paper: "
                "https://arxiv.org/abs/2005.14165; Holtzman and colleagues, The Curious Case of Neural Text Degeneration, "
                "2019: https://arxiv.org/abs/1904.09751; Ouyang and colleagues (OpenAI), Training language models to "
                "follow instructions with human feedback, 2022: https://arxiv.org/abs/2203.02155"
            ),
        },
        {
            "name": "Chunks called tokens",
            "link": TIK,
            "cards": ["c3", "d1", "d2", "d3", "d4"],
            "text": (
                "Chatbots don't read text letter by letter, or even word by word. They read it in chunks. Written on its own, "
                "\"strawberry\" is cut into \"st\", \"raw\", \"berry\". These chunks are called tokens. A token can be a "
                "single character, part of a word, a whole word or a punctuation mark.\n\n"
                "The full list of tokens a model can use is its vocabulary. GPT-4o's has about 200,000. Each token on the "
                "list has a number, and the model only ever handles those numbers. As a rule of thumb for English, OpenAI "
                "gives one token as about 4 characters, and 100 tokens as about 75 words.\n\n"
                "What comes before a word changes how it is cut. Inside a sentence, \" strawberry\" with its space in front is "
                "a single token in GPT-4o. Written alone, with no space, it becomes the three chunks above. A capital letter "
                "can change the cut too, and each model has its own list, so token numbers differ from one model to "
                "another.\n\n"
                "Because the model handles numbers for chunks, not letters, counting the letters in a word trips it up. And "
                "because tokens are its unit of work, chatbot services count usage, limits and costs in tokens rather than "
                "words.\n\n"
                "Sources: OpenAI's tiktoken library, which holds GPT-4o's tokenizer, o200k_base (200,019 entries counting "
                "special tokens): https://github.com/openai/tiktoken; OpenAI Help Center, What are tokens and how to count "
                "them: https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"
            ),
        },
        {
            "name": "Fluent is not true",
            "link": JI,
            "cards": ["c2", "d6", "d7"],
            "text": (
                "A chatbot can sound right and be wrong in the same confident tone. Its sentences read well because it learned "
                "from huge amounts of human writing which chunks tend to follow which. Those odds reward what sounds like a "
                "good answer. On their own, they don't guarantee a correct one.\n\n"
                "Two questions show both sides. Asked \"What is a black hole?\", a chatbot gives a smooth, correct answer: a "
                "region of space where gravity is so strong that not even light can escape. Asked \"How many r's are in "
                "strawberry?\", top chatbots said two. The answer is three. Both replies came out of the same loop.\n\n"
                "The makers say so too. OpenAI's technical report on GPT-4 says the model \"still is not fully reliable\" and "
                "that it \"hallucinates\" facts and makes reasoning errors. Independent researchers reached the same point from "
                "the outside: a review of research on AI text generation found that as the text became more fluent and "
                "coherent, the systems stayed prone to producing made-up content.\n\n"
                "So read a chatbot's tone as a sign of style, not of accuracy. A confident tone is not proof: when a "
                "date, a name or a number matters, it is worth a second look.\n\n"
                "Sources: OpenAI, GPT-4 Technical Report, 2023: https://arxiv.org/abs/2303.08774; Ji and colleagues (Hong "
                "Kong University of Science and Technology), Survey of Hallucination in Natural Language Generation, 2022: "
                "https://arxiv.org/abs/2202.03629; TechCrunch, Why AI can't spell 'strawberry', 27 August 2024: "
                "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/"
            ),
        },
    ],
}
