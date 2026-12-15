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
    "cards": [
        ("What is a model's context window?",
         "The limited amount of text, counted in tokens, that a model can read at once: your prompt, documents and the conversation so far.",
         "What fits in view at once", OAI_TOK),
        ("In the Lost in the Middle study, where in a long input did models use information best?",
         "At the very beginning or the very end.",
         "Think of the edges", LOST),
        ("With 20 documents, how often was GPT-3.5-Turbo, a ChatGPT model, right when the answer's document came first?",
         "75.8% of the time: about three times in four.",
         "Three in four", LOSTPDF),
        ("With 20 documents, how often was GPT-3.5-Turbo right when the answer's document sat in the middle?",
         "53.8% of the time: barely half.",
         "Just over half", LOSTPDF),
        ("How did GPT-3.5-Turbo do with no documents at all, answering from memory?",
         "56.1%: the middle score was worse than when it got no documents at all.",
         "Compare it to the middle score", LOST),
        ("With 20 documents, how did GPT-3.5-Turbo do when the answer's document came last?",
         "63.2%: better than the middle, not as good as first.",
         "Between the two", LOSTPDF),
        ("What shape does accuracy make when plotted against the position of the key information?",
         "A U shape: high at the start, low in the middle, higher again at the end.",
         "A letter of the alphabet", LOST),
        ("Did models with bigger context windows use their input better in the study?",
         "Not necessarily. Extended-context versions often performed the same as their standard counterparts.",
         "Room is not attention", LOST),
        ("Besides answering questions from documents, what second task did the researchers use?",
         "Finding the value for a key among 75 to 300 random key-value pairs.",
         "A lookup in a long list", LOSTPDF),
        ("Which research groups wrote Lost in the Middle (2023)?",
         "Researchers from Stanford University, UC Berkeley and Samaya AI, led by Nelson F. Liu.",
         "A Californian university first", LOST),
        ("You paste a long report into a chatbot and ask about one detail. How can you make it more likely to find it?",
         "Put your key question or fact at the start or the end, or paste only the section that matters.",
         "Use the edges", LOST),
        ("A chatbot says a long document doesn't mention something. Can you rely on that?",
         "Not fully: models miss information in the middle of long inputs more often. Search the document yourself.",
         "Lost where?", LOST),
        ("You ask a chatbot about a long document. What question should you keep in mind?",
         "Where is the answer? A fact in the middle of a long input is the most likely to be missed.",
         "The video's closing question", LOST),
    ],
    "notes": [
        {
            "name": "Lost in the middle",
            "link": LOST,
            "cards": [0, 1, 4, 6, 7, 9, 10, 11, 12],
            "text": (
                "Put the answer in the middle, and your AI is more likely to miss it. That is the finding of Lost in the Middle "
                "(2023), by Nelson F. Liu and colleagues at Stanford University, UC Berkeley and Samaya AI.\n\n"
                "Every model reads within a context window: a limited amount of text, counted in tokens, that it can take in at "
                "once. Your prompt, any documents you paste and the conversation so far all share it. The study asked a simple "
                "question: does a model use everything in that window equally well?\n\n"
                "It doesn't. The authors write that \"performance is often highest when relevant information occurs at the "
                "beginning or end of the input context, and significantly degrades when models must access relevant information "
                "in the middle of long contexts.\" Plotted against position, accuracy makes a U shape. They also found that models "
                "with extended context windows often performed the same as their standard versions: more room did not mean "
                "better use of it.\n\n"
                "Two habits follow. When you give a chatbot a long text, put the instruction or the key fact at the start or the "
                "end, and when you can, ask about one document or one section at a time. And when a chatbot says a long document "
                "doesn't mention something, treat that as a guess, not a search result: check the document yourself."
            ),
        },
        {
            "name": "The numbers behind the U shape",
            "link": LOSTPDF,
            "cards": [2, 3, 4, 5, 8],
            "text": (
                "The test is easy to picture. The model gets a question and 20 documents, only one of which contains the answer. "
                "The researchers move that document from first place to last and measure how often the model answers correctly. "
                "They repeated it with 10 and 30 documents, and with a second, more mechanical task: finding the value that goes "
                "with a key among 75, 140 or 300 random key-value pairs.\n\n"
                "For GPT-3.5-Turbo with 20 documents, the appendix table gives the curve. With the answer's document first: "
                "75.8% correct. In the middle, at position 10 of 20: 53.8%. Last: 63.2%. So the end helps, but not as much as the "
                "start.\n\n"
                "The most striking number is the baseline. With no documents at all, answering only from what it learned in "
                "training, GPT-3.5-Turbo was right 56.1% of the time. With the answer sitting in the middle of its input, it did "
                "worse than that. Giving it the right document, in the wrong place, made it less accurate than giving it nothing.\n\n"
                "These figures are from 2023 models, and newer models may handle long inputs better. The habit is still worth "
                "keeping, because it costs nothing: put what matters where the model is most likely to use it."
            ),
        },
    ],
}
