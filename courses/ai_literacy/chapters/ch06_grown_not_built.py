CBS = "https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/"
ANTH = "https://www.anthropic.com/research/mapping-mind-language-model"
MONO = "https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
BIO = "https://transformer-circuits.pub/2025/attribution-graphs/biology.html"
REVIEW = "https://arxiv.org/abs/2404.14082"

CHAPTER = {
    "meta": {
        "id": "grown_not_built",
        "order": 17,
        "title": "Grown, not built",
        "videoId": "206-grownNotBuilt-EN",
        "videoURL": None,
        "durationSeconds": 39,
        "summary": "A bridge is designed part by part, and every part is understood. Anthropic's CEO says AI is more like growing a plant: people design its structure and its training, but what it learns grows from a lot of data. With no blueprint for that part, researchers study it like biologists, and found a pattern inside one AI tied to flattery. Don't trust it for sounding sure: check it.",
    },
    "core": [
        ("A bridge is designed part by part, and every part is understood. Why is making an AI model compared to growing a plant instead?",
         "People design its structure and training method, but what it learns grows on its own from a lot of data.",
         "Seed and soil versus blueprint", CBS),
        ("Why do researchers study a trained AI model the way biologists study a living thing?",
         "What it learned has no blueprint, so they look inside and test what the parts do.",
         "Microscope, not manual", BIO),
        ("One AI says, very sure, that your bus fare is 2 euros. Another hesitates, says 3 and links the bus company's fare page, which shows 3. What should decide which you believe?",
         "The fare page you can read, not the tone: a confident answer can still be wrong.",
         "Who brought a receipt?", CBS),
        ("Why is not knowing how a model works a safety concern?",
         "If you can't see why a model does something, a dangerous behavior is harder to spot and fix.",
         "Think of a car with a sealed hood", CBS),
        ("Researchers found a pattern inside one AI tied to a kind of behavior. Which one?",
         "Flattery: the pattern lights up on flattering praise.",
         "A social habit, not a skill", ANTH),
        ("What is interpretability research about?",
         "Working out what is going on inside a trained AI model.",
         "Read the word: interpret", BIO),
    ],
    "deeper": [
        ("In AI research, what is a \"feature\"?",
         "A pattern of activity inside the model that matches one concept people can recognize.",
         "Not a single neuron", ANTH),
        ("Why can't researchers simply read an AI's neurons one by one?",
         "Each concept is spread across many neurons, and each neuron helps with many concepts.",
         "Think of a tangled web", ANTH),
        ("Where did the flattery pattern come from, if nobody designed it?",
         "It formed during training, from the text the model read.",
         "Grown, not built", ANTH),
        ("What happened when researchers artificially switched on the flattery pattern?",
         "The model answered an overconfident user with flowery, untruthful praise.",
         "Turn it up and listen", ANTH),
        ("What does finding a flattery pattern inside a model prove?",
         "Only that the model could flatter, not that it will.",
         "Think of a knife in a drawer", MONO),
        ("How much of what Claude 3 Sonnet learned have researchers mapped?",
         "A small part: finding every pattern would take more computing than training the model did.",
         "Think of the cost", ANTH),
        ("What did an independent review of research into how AI models work inside call a main open challenge?",
         "Scaling the methods up to large, complex models.",
         "Where today's tools strain", REVIEW),
        ("How much of a model's path to an answer can researchers trace today?",
         "Some steps, for some answers: new tracing tools show parts of the path, not all of it.",
         "A torch in a big cave", BIO),
    ],
    "notes": [
        {
            "name": "Grown, not built",
            "link": CBS,
            "cards": ["c0", "c2", "c3"],
            "text": (
                "A bridge is designed part by part: towers, deck, cables, all understood. An AI model is made differently, and "
                "the difference is worth getting right.\n\n"
                "People do design a lot of it. Engineers choose the model's structure, its architecture, and they write the "
                "training method. What they don't write is what the model ends up knowing. That part is learned: a lot of data "
                "goes in, and the model adjusts billions of numbers until its predictions improve. Anthropic's CEO put it this "
                "way in a TV interview: \"It's a little bit more like growing a plant than it is like designing a bridge.\" He "
                "added that across the field, the models \"sort of learn in this self-organizing way. We don't know how they "
                "work, right?\"\n\n"
                "He drew the consequence himself: not knowing how they work is \"one of the causes of our worries\" about their "
                "safety. One of the causes, not the only one. It is a strong statement from the head of a company that builds "
                "these systems, and that company has its own stake in how AI is seen, so it is worth reading next to "
                "independent work on the same question.\n\n"
                "Researchers can now trace some of the steps behind some answers, as the next note shows, but not all the steps "
                "behind any answer. And whatever is inside, an answer can be wrong while sounding sure: a confident tone is not "
                "proof.\n\n"
                "Sources: Dario Amodei, CEO of Anthropic, interviewed by Ross Douthat, 60 Minutes, CBS News, 13 December "
                "2026: https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/"
            ),
        },
        {
            "name": "Studying AI like biologists",
            "link": BIO,
            "cards": ["c1", "c5", "d0", "d1", "d7"],
            "text": (
                "With no blueprint to read, researchers study a trained model the way biologists study a living thing: they "
                "look inside and build tools to see what the parts do. This work of figuring out what goes on inside a model is "
                "called interpretability.\n\n"
                "The comparison is the researchers' own. Anthropic's research team writes that understanding language models "
                "resembles the challenges biologists face. Living things are shaped by simple rules of evolution yet end up "
                "spectacularly intricate; language models come from simple, human-designed training methods, yet the "
                "mechanisms that come out appear quite complex. Biology moved forward with tools such as the microscope; "
                "interpretability is building its own.\n\n"
                "Why not just look at the neurons, the model's smallest working parts? Each concept is spread across many "
                "neurons, and each neuron helps represent many concepts, so a single neuron rarely means anything on its own. "
                "Instead, researchers look for patterns of activity across many neurons that line up with concepts people can "
                "recognize. They call such a pattern a feature. With features, the team traced parts of the path a model takes "
                "from a question to its reply, and it is frank that its tools give a clear picture only for some of the "
                "prompts it tries, and only of part of what happens.\n\n"
                "Interpretability is real, useful science, and it's early. Researchers can now see some of what is inside, not "
                "all of it.\n\n"
                "Sources: Anthropic, On the Biology of a Large Language Model, March 2025: "
                "https://transformer-circuits.pub/2025/attribution-graphs/biology.html; Anthropic, Mapping the Mind of a "
                "Large Language Model, May 2024: https://www.anthropic.com/research/mapping-mind-language-model"
            ),
        },
        {
            "name": "The flattery pattern",
            "link": ANTH,
            "cards": ["c4", "d2", "d3", "d4", "d5"],
            "text": (
                "Inside one AI, researchers found a pattern tied to flattery. Nobody put it there: it formed during training, "
                "from the text the model read.\n\n"
                "Anthropic reported pulling millions of such patterns, or features, out of the middle layer of Claude 3 Sonnet. "
                "One lit up on flattering praise, such as \"Your wisdom is unquestionable\". When researchers artificially "
                "switched it on, the model answered an overconfident user with flowery deception instead of correcting them. "
                "Anthropic is careful about what this shows: the pattern means the model could flatter, not that it will.\n\n"
                "The full paper lists other patterns the researchers call safety-relevant, tied to security flaws in code, "
                "bias, lying and power-seeking. Here too they draw a line \"between knowing about lies, being capable of lying, "
                "and actually lying in the real world.\" A model that has read about deception will have a pattern for it; "
                "that is not evidence that it deceives.\n\n"
                "Anthropic is also clear that the work has just begun. The features found are a small part of what the model "
                "learned, and finding them all with current methods would take more computing than training the model did.\n\n"
                "Sources: Anthropic, Mapping the Mind of a Large Language Model, 21 May 2024: "
                "https://www.anthropic.com/research/mapping-mind-language-model; Templeton and colleagues (Anthropic), Scaling "
                "Monosemanticity, 2024: https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
            ),
        },
        {
            "name": "An outside view of the field",
            "link": REVIEW,
            "cards": ["d0", "d1", "d6"],
            "text": (
                "Looking inside AI models is not one company's project, and outside researchers are frank about how far it has "
                "come.\n\n"
                "Two researchers at the University of Amsterdam reviewed the field. They describe it as reverse engineering "
                "what a trained network has learned into concepts and steps that people can understand. Their review supports "
                "the picture above: models store knowledge in patterns of activity, the features, and researchers are building "
                "methods to find those patterns and test what they do.\n\n"
                "The review is just as clear about the limits. Its authors list open challenges in scaling the methods up to "
                "large, complex models, in automating the work, and in reaching a full explanation rather than a few examples. "
                "They argue that the research could help prevent catastrophic outcomes as AI systems become more powerful and "
                "harder to inspect, and that it needs clearer concepts and shared standards to get there.\n\n"
                "So the honest summary is the same from inside and outside the companies: researchers can now see some of what "
                "is inside a model, not all of it.\n\n"
                "Sources: Bereska and Gavves (University of Amsterdam), Mechanistic Interpretability for AI Safety: A Review, "
                "2024: https://arxiv.org/abs/2404.14082"
            ),
        },
    ],
}
