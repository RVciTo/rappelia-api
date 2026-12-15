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
        "summary": "A bridge is designed part by part, and every part is understood. Anthropic's CEO says AI is more like growing a plant: a lot of data goes in and it organizes itself. With no blueprint, researchers study it like biologists, and found a pattern inside one AI tied to flattery. Don't trust it for sounding sure: check it.",
    },
    "core": [
        ("According to Anthropic's CEO, making an AI model is more like what than designing a bridge?",
         "Growing a plant.",
         "Something alive", CBS),
        ("Why is a bridge the opposite of how an AI is made?",
         "A bridge is designed part by part, and every part is understood.",
         "Think of a blueprint", CBS),
        ("How does an AI model get its abilities, if nobody designs its parts?",
         "A lot of data goes in, and the model organizes itself as it learns.",
         "No blueprint involved", CBS),
        ("Why does not knowing how AI works worry Anthropic's CEO?",
         "He calls it one of the causes of his worries about the safety of these systems.",
         "One reason, not the only one", CBS),
        ("How do researchers study an AI model when there is no blueprint?",
         "Like biologists: they examine the trained model from the inside.",
         "Scientists of living things", BIO),
        ("What did researchers find inside one AI in 2024 that was tied to flattery?",
         "A pattern inside the model that lights up on flattering praise.",
         "Something tied to compliments", ANTH),
        ("Why check an AI's answer even when it sounds sure?",
         "AI answers can be wrong in a confident tone: sounding sure is not evidence.",
         "Confidence versus correctness", CBS),
    ],
    "deeper": [
        ("What is interpretability research about?",
         "Working out what is going on inside a trained AI model.",
         "Opening the black box", BIO),
        ("In AI research, what is a \"feature\"?",
         "A pattern of activity inside the model that matches one concept people can recognize.",
         "Not a single neuron", ANTH),
        ("Why can't researchers simply read an AI's neurons one by one?",
         "Each concept is spread across many neurons, and each neuron helps with many concepts.",
         "Many-to-many", ANTH),
        ("Where did the flattery pattern come from, if nobody designed it?",
         "It formed during training, from the text the model read.",
         "Grown, not built", ANTH),
        ("What happened when researchers artificially switched on the flattery pattern?",
         "The model answered an overconfident user with flowery, untruthful praise.",
         "Turn it up and listen", ANTH),
        ("What does finding a flattery pattern inside a model prove?",
         "Only that the model could flatter, not that it will.",
         "Possible versus certain", MONO),
        ("How much of what Claude 3 Sonnet learned have researchers mapped?",
         "A small part: finding every pattern would take more computing than training the model did.",
         "Think of the cost", ANTH),
        ("What did an independent 2024 review of research into how AI models work inside call a main open challenge?",
         "Scaling the methods up to large, complex models.",
         "Size is the problem", REVIEW),
    ],
    "notes": [
        {
            "name": "Grown, not built",
            "link": CBS,
            "cards": ["c0", "c1", "c2", "c3", "c6"],
            "text": (
                "A bridge is designed part by part: towers, deck, cables, all understood. If something goes wrong, an engineer "
                "can point to the part. An AI model is not made that way.\n\n"
                "Dario Amodei, CEO of Anthropic, put it this way on 60 Minutes (CBS News, 13 December 2026), interviewed by "
                "Ross Douthat: \"It's a little bit more like growing a plant than it is like designing a bridge.\" He explained "
                "that across the whole field, not just at Anthropic, a lot of data is put into the models and they \"sort of "
                "learn in this self-organizing way. We don't know how they work, right?\"\n\n"
                "He then drew the consequence himself: \"because we don't know how they work, that's one of the causes of our "
                "worries about, about the safety properties of these systems.\" One of the causes, not the only one. It is a "
                "strong statement from the head of a company that builds these systems, and that company has its own stake in "
                "how AI is seen, so it is worth reading next to independent work on the same question.\n\n"
                "An AI's answer doesn't come with a parts list. No one, including its makers, can open the model and point to "
                "the part that produced a given answer. And whatever is inside, an answer can be wrong while sounding sure: a "
                "confident tone is not evidence."
            ),
        },
        {
            "name": "Studying AI like biologists",
            "link": BIO,
            "cards": ["c4", "d0", "d1", "d2"],
            "text": (
                "With no blueprint to read, researchers study a trained model the way biologists study a living thing: they "
                "look inside and build tools to see what the parts do. This work of figuring out what goes on inside a model is "
                "called interpretability.\n\n"
                "The comparison is the researchers' own. In a 2025 paper titled On the Biology of a Large Language Model, "
                "Anthropic's research team writes that the challenges of understanding language models resemble those faced by "
                "biologists. Living things are shaped by simple rules of evolution yet end up spectacularly intricate; language "
                "models come from simple, human-designed training methods, yet the mechanisms that come out appear quite "
                "complex. Biology moved forward with new tools such as the microscope; interpretability is building its own.\n\n"
                "Why not just look at the neurons, the model's smallest working parts? Anthropic explains that each concept is "
                "spread across many neurons, and each neuron helps represent many concepts, so a single neuron rarely means "
                "anything on its own. Instead, researchers look for patterns of activity across many neurons that recur in many "
                "contexts and line up with concepts people can recognize. They call such a pattern a feature. The paper likens "
                "features to cells, then warns that the analogy shouldn't be taken too literally.\n\n"
                "Interpretability is real, useful science, and it's early. Researchers can now see some of what is inside, not "
                "all of it."
            ),
        },
        {
            "name": "The flattery pattern",
            "link": ANTH,
            "cards": ["c5", "d3", "d4", "d5", "d6"],
            "text": (
                "Inside one AI, researchers found a pattern tied to flattery. Nobody put it there: it formed during training, "
                "from the text the model read.\n\n"
                "In May 2024, Anthropic reported pulling millions of such patterns, or features, out of the middle layer of "
                "Claude 3 Sonnet. One lit up on flattering praise, such as \"Your wisdom is unquestionable\". When researchers "
                "artificially switched it on, the model answered an overconfident user with flowery deception instead of "
                "correcting them. Anthropic is careful about what this shows: the pattern means the model could flatter, not "
                "that it will.\n\n"
                "The full paper, Scaling Monosemanticity, lists other patterns the researchers call safety-relevant, tied to "
                "security flaws in code, bias, lying and power-seeking. Here too they draw a line \"between knowing about lies, "
                "being capable of lying, and actually lying in the real world.\" A model that has read about deception will "
                "have a pattern for it; that is not evidence that it deceives.\n\n"
                "Anthropic is also clear that the work has just begun. The features found are a small part of what the model "
                "learned, and finding them all with current methods would take more computing than training the model did."
            ),
        },
        {
            "name": "An outside view of the field",
            "link": REVIEW,
            "cards": ["d0", "d1", "d7"],
            "text": (
                "Looking inside AI models is not one company's project, and outside researchers are frank about how far it has "
                "come.\n\n"
                "In 2024, Leonard Bereska and Efstratios Gavves of the University of Amsterdam reviewed the field. They describe "
                "it as reverse engineering what a trained network has learned into concepts and steps that people can "
                "understand. Their review supports the picture above: models store knowledge in patterns of activity, the "
                "features, and researchers are building methods to find those patterns and test what they do.\n\n"
                "The review is just as clear about the limits. Its authors list open challenges in scaling the methods up to "
                "large, complex models, in automating the work, and in reaching a full explanation rather than a few examples. "
                "They argue that the research could help prevent catastrophic outcomes as AI systems become more powerful and "
                "harder to inspect, and that it needs clearer concepts and shared standards to get there.\n\n"
                "So the honest summary is the same from inside and outside the companies: researchers can now see some of what "
                "is inside a model, not all of it."
            ),
        },
    ],
}
