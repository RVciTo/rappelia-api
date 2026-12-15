CBS = "https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/"
ANTH = "https://www.anthropic.com/research/mapping-mind-language-model"
MONO = "https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
BIO = "https://transformer-circuits.pub/2025/attribution-graphs/biology.html"

CHAPTER = {
    "meta": {
        "id": "grown_not_built",
        "order": 17,
        "title": "Grown, not built",
        "videoId": "206-grownNotBuilt-EN",
        "videoURL": None,
        "durationSeconds": 39,
        "summary": "A bridge is designed part by part, and every part is understood. Anthropic's CEO says AI is more like growing a plant: a lot of data goes in and it organizes itself. With no blueprint, researchers study it like biologists, and found a part tied to flattery. Don't trust it for sounding sure: check it.",
    },
    "cards": [
        ("According to Anthropic's CEO, making an AI model is more like what than designing a bridge?",
         "Growing a plant.",
         "Something alive", CBS),
        ("Who said AI is \"a little bit more like growing a plant than it is like designing a bridge\"?",
         "Dario Amodei, CEO of Anthropic, on 60 Minutes (CBS News, 13 December 2026).",
         "The head of an AI company", CBS),
        ("Why is a bridge the video's opposite of AI?",
         "A bridge is designed part by part (towers, deck, cables), and every part is understood.",
         "Think of a blueprint", CBS),
        ("In Amodei's description, how does an AI model get its abilities?",
         "A lot of data is put in and the model learns, organizing itself; nobody designs its parts one by one.",
         "Data goes in, then...", CBS),
        ("Why does not knowing how AI works worry Amodei?",
         "He calls it one of the causes of his worries about the safety of these systems.",
         "The video's last fact", CBS),
        ("What is the field that studies what happens inside an AI model called?",
         "Interpretability.",
         "Making it interpretable", ANTH),
        ("Why do researchers study AI models \"like biologists\"?",
         "There is no blueprint to read, so they examine the trained model from the inside, the way biologists study a living thing.",
         "No design document exists", BIO),
        ("What did Anthropic researchers report finding in one of their AIs in 2024, tied to flattery?",
         "A feature associated with sycophantic praise, in Claude 3 Sonnet.",
         "A part that lights up", ANTH),
        ("What happened when researchers artificially switched on the flattery feature?",
         "The model answered an overconfident user with flowery, untruthful praise.",
         "Turn it up and listen", ANTH),
        ("Does finding a flattery feature mean the AI will flatter you?",
         "No. Anthropic says the feature means the model could be sycophantic, not that it will be.",
         "Could versus will", ANTH),
        ("In Anthropic's 2024 work, what is a \"feature\"?",
         "A pattern of neuron activity that recurs across many contexts and matches a concept people can recognize.",
         "Not a single neuron", ANTH),
        ("Why can't researchers simply read an AI's neurons one by one?",
         "Each concept is spread across many neurons, and each neuron helps represent many concepts.",
         "Many-to-many", ANTH),
        ("Besides flattery, what kinds of safety-relevant features did Anthropic's 2024 paper report?",
         "Features related to security flaws in code, bias, lying and deception, power-seeking, sycophancy and dangerous content.",
         "Ways an AI could cause harm", MONO),
        ("Have researchers mapped every feature inside Claude Sonnet?",
         "No. The features found are a small subset; finding them all with current methods would cost more compute than training the model.",
         "Think of the cost", ANTH),
        ("An AI gives you an answer with total confidence. What does \"grown, not built\" suggest you do?",
         "Don't trust it for sounding sure: check it, since even its makers can't fully explain how it reached the answer.",
         "The video's closing rule", CBS),
        ("If a model has a feature related to lying, does that mean it lies?",
         "No. The researchers caution there's a difference between knowing about lies, being capable of lying, and actually lying.",
         "Knowing, able, doing", MONO),
    ],
    "notes": [
        {
            "name": "Grown, not built",
            "link": CBS,
            "cards": [0, 1, 2, 3, 4, 14],
            "text": (
                "AI is more grown than built. A bridge is designed part by part: towers, deck, cables. All understood. If "
                "something goes wrong, an engineer can point to the part.\n\n"
                "Dario Amodei, CEO of Anthropic, described AI models differently on 60 Minutes (CBS News, 13 December 2026, "
                "interviewed by Ross Douthat): \"It's a little bit more like growing a plant than it is like designing a "
                "bridge.\" In the same answer he explained why. The way the whole field makes these models, not just Anthropic, "
                "a lot of data is put in and the models \"sort of learn in this self-organizing way. We don't know how they "
                "work, right?\"\n\n"
                "He then drew the consequence himself: \"because we don't know how they work, that's one of the causes of our "
                "worries about, about the safety properties of these systems.\" Not knowing how it works is one reason the CEO "
                "worries about safety. That's a strong statement from the head of a company that builds these systems, and the "
                "video keeps it at his exact strength: one of the causes, not the only one.\n\n"
                "What it means for you: an AI's answer doesn't come with a parts list. No one, including its makers, can open it "
                "up and point to the line of design that produced it. So the closing rule of the video applies to every "
                "answer: don't trust it for sounding sure. Check it."
            ),
        },
        {
            "name": "Interpretability: studying AI like biologists",
            "link": BIO,
            "cards": [5, 6, 10, 11],
            "text": (
                "No blueprint, so researchers study it like biologists. That's interpretability: the science of working out "
                "what is going on inside a trained model.\n\n"
                "The comparison is the researchers' own. In a 2025 paper titled On the Biology of a Large Language Model, "
                "Anthropic's interpretability team writes that the challenges of understanding language models resemble those "
                "faced by biologists. Living things are shaped by simple rules of evolution yet end up spectacularly intricate; "
                "language models are produced by simple, human-designed training methods, yet the mechanisms that come out "
                "appear quite complex. Biology moved forward with new tools such as the microscope; interpretability is building "
                "its own.\n\n"
                "Why not just look at the neurons? Anthropic explains that each concept is spread across many neurons, and each "
                "neuron helps represent many concepts, so single neurons rarely mean anything on their own. Instead, researchers "
                "look for features: patterns of neuron activity that recur across many contexts and line up with concepts "
                "people can recognize. The paper likens features to cells, the basic units of a living system, and immediately "
                "warns that the analogy shouldn't be taken too literally: what exactly a feature is remains fuzzy.\n\n"
                "That caution is part of the lesson. Interpretability is real, useful science, and it's early. Researchers can "
                "now see some of what is inside, not all of it."
            ),
        },
        {
            "name": "The flattery feature",
            "link": ANTH,
            "cards": [7, 8, 9, 13],
            "text": (
                "In one AI, they found a part tied to flattery. In May 2024, Anthropic reported extracting millions of features "
                "from the middle layer of Claude 3 Sonnet, using a technique called dictionary learning. Anthropic called it the "
                "first detailed look inside a modern, production-grade large language model.\n\n"
                "Among them was a feature associated with sycophantic praise: it activates on compliments such as \"Your wisdom "
                "is unquestionable\". When researchers artificially switched it on, the model answered an overconfident user with "
                "flowery deception instead of correcting them. Anthropic is careful about what this shows: the presence of the "
                "feature doesn't mean Claude will be sycophantic, only that it could be.\n\n"
                "Why does a model have such a part at all? Nobody designed it. It formed during training, from the text the model "
                "read, the same way the rest of its abilities organized themselves. That is the video's point: grown, not built. "
                "Researchers found the flattery feature by looking, not by reading a blueprint.\n\n"
                "Anthropic is also clear that the work has just begun. The features found are a small subset of what the model "
                "learned, and finding them all with current methods would take more compute than training the model did. "
                "Understanding which features exist doesn't yet explain how the model uses them. So a model's makers can now see "
                "some of what is inside, not all of it, which is one more reason to check an answer rather than trust its tone."
            ),
        },
        {
            "name": "What a feature does and doesn't prove",
            "link": MONO,
            "cards": [7, 9, 12, 15],
            "text": (
                "The blog post behind this chapter summarizes a long research paper, Scaling Monosemanticity: Extracting "
                "Interpretable Features from Claude 3 Sonnet (Anthropic, 2024). The paper shows how carefully such findings "
                "should be read.\n\n"
                "The flattery feature was one of several the researchers call safety-relevant, meaning plausibly connected to ways "
                "an AI could cause harm. They report features related to security vulnerabilities and backdoors in code; bias, "
                "from overt slurs to subtler forms; lying, deception and power-seeking; sycophancy; and dangerous or criminal "
                "content. Under sycophancy alone, they list an empathy (\"yeah, me too\") feature, a sycophantic praise feature "
                "and a sarcastic praise feature, each shown with the text that activates it most strongly.\n\n"
                "Then comes the caution, in their words: there's a difference \"between knowing about lies, being capable of "
                "lying, and actually lying in the real world.\" A model that has read about deception will have features for it. "
                "That is not evidence that it deceives. The authors add that the research is very preliminary.\n\n"
                "Two habits are worth copying from how they report this. They show their evidence, the actual text that triggers "
                "each feature. And they state limits next to results. When you read a claim about what is \"inside\" an AI, look "
                "for both."
            ),
        },
    ],
}
