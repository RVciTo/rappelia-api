LOST = "https://arxiv.org/abs/2307.03172"
LOSTPDF = "https://arxiv.org/pdf/2307.03172"
OAI_TOK = "https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"

CHAPTER = {
    "meta": {
        "id": "lost_in_middle",
        "order": 7,
        "title": "Lost in the middle",
        "videoId": "210-lostInTheMiddle-EN",
        "videoURL": None,
        "durationSeconds": 38,
        "summary": "Put the answer in the middle, and your AI is more likely to miss it. Given 20 documents, GPT-3.5-Turbo was right 75.8% of the time when the answer's document came first, but 53.8% when it sat in the middle: lower than with no documents at all.",
    },
    "core": [
        ("A ChatGPT model got 20 documents, one holding the answer. Where did that document have to sit for the model to miss the answer most?",
         "In the middle: it was right barely half the time, against about three in four when first.",
         "Where attention sags", LOSTPDF),
        ("Why can a chatbot miss a fact you pasted in?",
         "Models use what sits at the start or end of a long input best, and miss more in the middle.",
         "Think of a list you skim", LOST),
        ("You paste a long report and ask about one detail. How can you help the chatbot find it?",
         "Put the key question at the start or end, or paste only the section that matters.",
         "Think of a newspaper headline", LOST),
        ("Compared with getting no documents at all, how did the model do when the answer sat in the middle?",
         "Worse: it scored lower than when answering from memory alone.",
         "Think of a misleading map", LOST),
        ("What is a chatbot's context window?",
         "The amount of text it can read at once: your prompt, pasted documents and the chat so far.",
         "Think of a desk's surface", OAI_TOK),
        ("A chatbot says a long document doesn't mention something. What should you do?",
         "Search the document yourself: a fact in the middle is the easiest one to miss.",
         "Lost where?", LOST),
    ],
    "deeper": [
        ("How did the researchers test where in the input a model looks?",
         "They moved the one document holding the answer from first place to last and measured accuracy.",
         "Think of a shell game", LOSTPDF),
        ("Which edge of a long input helped the model more in the study, start or end?",
         "The start: the end helped too, but less.",
         "Compare the scores at both edges", LOSTPDF),
        ("What did the study find for versions of models with bigger context windows?",
         "They often did no better: more room didn't mean better use of it.",
         "Think of a bigger bag", LOST),
        ("Besides questions on documents, what second task did the researchers use?",
         "Finding the value for a key in a long list of random key-value pairs.",
         "Like a phone book search", LOSTPDF),
        ("How can you ask about a long set of documents more reliably?",
         "Ask about one document or one section at a time.",
         "Think of a buffet", LOST),
        ("Why might newer models do better than in this study?",
         "Its numbers come from 2023 models, and models change from one version to the next.",
         "Mind the date", LOSTPDF),
        ("What shape does accuracy make across positions in a long input?",
         "A U shape: high at the start, low in the middle, higher again at the end.",
         "Sketch the curve across positions", LOST),
    ],
    "notes": [
        {
            "name": "Lost in the middle",
            "link": LOST,
            "cards": ["c1", "c2", "c3", "c4", "c5", "d2", "d4", "d6"],
            "text": (
                "Put the answer in the middle of a long input, and an AI is more likely to miss it. Models use what sits at the "
                "very start or the very end best.\n\n"
                "Every model reads within a context window: the amount of text, counted in tokens, that it can take in at "
                "once. Your prompt, any documents you paste and the conversation so far all share it. A research team asked "
                "whether models use everything in that window equally well.\n\n"
                "They don't. The authors write that \"performance is often highest when relevant information occurs at the "
                "beginning or end of the input context, and significantly degrades when models must access relevant "
                "information in the middle of long contexts.\" Plotted against position, accuracy makes a U shape. Versions of "
                "models with bigger context windows often did no better: more room did not mean better use of it.\n\n"
                "Two habits follow. When you give a chatbot a long text, put the question or the key fact at the start or the "
                "end, and when you can, ask about one document or one section at a time. And when a chatbot says a long "
                "document doesn't mention something, treat that as a guess, not a search result.\n\n"
                "Sources: Liu and colleagues (Stanford University, UC Berkeley and Samaya AI), Lost in the Middle: How "
                "Language Models Use Long Contexts, 2023: https://arxiv.org/abs/2307.03172"
            ),
        },
        {
            "name": "The numbers behind the U shape",
            "link": LOSTPDF,
            "cards": ["c0", "c3", "d0", "d1", "d3", "d5"],
            "text": (
                "The test is easy to picture. A model gets a question and 20 documents, only one of which holds the answer. The "
                "researchers move that document from first place to last and measure how often the model answers correctly. "
                "They repeated it with 10 and 30 documents, and with a second, more mechanical task: finding the value that "
                "goes with a key among 75, 140 or 300 random key-value pairs.\n\n"
                "For GPT-3.5-Turbo, a model behind ChatGPT, with 20 documents, the paper's appendix gives the curve. With the "
                "answer's document first: 75.8% correct. In the middle, at position 10 of 20: 53.8%. Last: 63.2%. So the end "
                "helps, but not as much as the start.\n\n"
                "The most striking number is the baseline. With no documents at all, answering only from what it learned in "
                "training, GPT-3.5-Turbo was right 56.1% of the time. With the answer sitting in the middle of its input, it did "
                "worse than that. Giving it the right document, in the wrong place, made it less accurate than giving it "
                "nothing.\n\n"
                "These figures come from older models, and newer models may handle long inputs better. The habit is still "
                "worth keeping, because it costs nothing: put what matters where the model is most likely to use it.\n\n"
                "Sources: the full paper with its appendix tables, Liu and colleagues, 2023: https://arxiv.org/pdf/2307.03172"
            ),
        },
    ],
}
