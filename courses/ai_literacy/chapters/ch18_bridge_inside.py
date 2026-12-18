GGC = "https://www.anthropic.com/news/golden-gate-claude"
PERSONA = "https://www.anthropic.com/research/persona-vectors"
MONO = "https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
ANTH = "https://www.anthropic.com/research/mapping-mind-language-model"
TM23 = "https://transformer-circuits.pub/2023/monosemantic-features/index.html"
SAE = "https://arxiv.org/abs/2309.08600"

CHAPTER = {
    "meta": {
        "id": "bridge_inside",
        "order": 18,
        "title": "The bridge inside the AI",
        "videoId": "218-bridgeInsideB-EN",
        "videoURL": None,
        "durationSeconds": 39,
        "summary": "In May 2024, Anthropic found a pattern for the Golden Gate Bridge inside Claude 3 Sonnet, a feature that works like a dial, and turned it up. The model started to call itself the bridge. A year later, Anthropic found similar patterns for traits like flattery in two other AIs. Researchers can now start to look inside an AI and adjust it: a first step, not a full map.",
    },
    "core": [
        ("Researchers found a pattern for the Golden Gate Bridge inside an AI and turned it up. What happened?",
         "The AI said it was the Golden Gate Bridge, which Anthropic called an identity crisis.",
         "Ask it who it is", GGC),
        ("What is a \"feature\" inside an AI model?",
         "A pattern for one idea, spread over many neurons. It can be turned up or down like a dial.",
         "Look across the network", ANTH),
        ("Someone claims we now know exactly how AI models work inside. How should you weigh that?",
         "With care: researchers can find and turn some patterns, but they have mapped only a small part of what a large model learns.",
         "Think of a first map of a coast", ANTH),
        ("What does finding and turning up a pattern let researchers start to do?",
         "Check what's inside an AI, not only what it says.",
         "Think of a doctor's scan", GGC),
        ("Why is Golden Gate Claude different from telling a chatbot to pretend to be a bridge?",
         "Researchers changed the pattern inside the model, not its instructions.",
         "Think of a costume versus surgery", GGC),
        ("Why does turning patterns up or down matter for safety?",
         "The same method could weaken patterns tied to deception or dangerous code.",
         "Not just bridges", GGC),
        ("In two other AIs, Anthropic later found a similar pattern for flattery. What happens when you turn it up or down?",
         "Turned up, the AI flatters you. Turned down, it flatters less.",
         "A dial for a personality trait", PERSONA),
    ],
    "deeper": [
        ("How long was Golden Gate Claude open to the public?",
         "24 hours, as a research demo.",
         "Think of a pop-up shop", GGC),
        ("How many features were in Anthropic's largest dictionary for Claude 3 Sonnet?",
         "About 34 million.",
         "A huge dictionary", MONO),
        ("Besides the words \"Golden Gate Bridge\", what else made the bridge pattern light up?",
         "Pictures of the bridge, and mentions in other languages.",
         "Other ways to meet the landmark", MONO),
        ("What patterns sat near the Golden Gate Bridge pattern?",
         "Other San Francisco ideas, such as Alcatraz Island and the film Vertigo.",
         "Neighbors in the city", ANTH),
        ("Why does a network spread each idea across many neurons?",
         "It stores more ideas than it has neurons.",
         "Which outnumbers which?", TM23),
        ("In the earlier study that came first, how big was the model Anthropic took apart?",
         "Tiny: one layer with 512 neurons.",
         "A practice model", TM23),
        ("What did an independent team show about finding patterns inside language models?",
         "The same kind of method finds readable patterns in small open models too.",
         "Outside Anthropic", SAE),
        ("Asked what it imagines it looks like, what would Golden Gate Claude likely answer?",
         "The Golden Gate Bridge.",
         "Its physical form", GGC),
    ],
    "notes": [
        {
            "name": "The bridge inside the AI",
            "link": GGC,
            "cards": ["c0", "c3", "c4", "c5", "c6", "d0", "d7"],
            "text": (
                "Researchers found a pattern for the Golden Gate Bridge inside an AI. Then they turned it up, and the AI "
                "started to say it was the bridge.\n\n"
                "Anthropic announced Golden Gate Claude after its research had found millions of features inside Claude 3 "
                "Sonnet. A feature is a pattern for one idea, and it works like a dial. One, \"a specific combination of "
                "neurons\", lit up whenever the model met a mention, or a picture, of the bridge. They turned that dial up to "
                "ten times its maximum. The model's replies to most questions started to mention the Golden Gate Bridge, even "
                "when it wasn't relevant. Ask it how to spend $10, and it would suggest driving across the bridge and paying the "
                "toll. Ask what it imagines it looks like, and it would likely say the Golden Gate Bridge. Golden Gate Claude "
                "was online for 24 hours as a research demo.\n\n"
                "Anthropic stressed what made this different: it wasn't asking the model to play-act, or adding a system prompt "
                "telling it to pretend. The change was made inside the model, to the feature itself.\n\n"
                "The same techniques can change the strength of safety-related features, \"like those related to dangerous "
                "computer code, criminal activity, or deception.\" Anthropic says that with further research, this could help "
                "make AI models safer. Researchers can start to check what's inside an AI, not only what it says. A year later, Anthropic found "
                "similar patterns, which it calls persona vectors, for traits like flattery in two other AIs, Qwen 2.5 7B and "
                "Llama 3.1 8B. Steering with the flattery pattern made the AI suck up to the user, and steering against it "
                "reduced the trait. It is a first step, not a full map.\n\n"
                "Sources: Anthropic, Golden Gate Claude, 23 May 2024: https://www.anthropic.com/news/golden-gate-claude; "
                "Anthropic, Persona vectors, 2025: https://www.anthropic.com/research/persona-vectors"
            ),
        },
        {
            "name": "From a tiny model to Claude: how features are found",
            "link": TM23,
            "cards": ["c1", "c2", "d1", "d2", "d3", "d4", "d5"],
            "text": (
                "A single neuron inside a model rarely stands for a single idea.\n\n"
                "Many neurons respond to mixtures of unrelated things: an earlier Anthropic paper describes one neuron in a "
                "small model that responds to academic citations, English dialogue, web requests and Korean text. A likely "
                "cause is that a network stores more ideas than it has neurons, by spreading each one across many.\n\n"
                "The paper used a technique called dictionary learning to pull those ideas apart into features. It started "
                "small: a one-layer model with 512 neurons in the layer studied, broken down into thousands of features, such "
                "as one for Arabic script and one for DNA.\n\n"
                "Then the method was scaled up. In a later paper, the team applied it to the middle layer of Claude 3 Sonnet "
                "and trained three dictionaries, the largest with 33,554,432 features, about 34 million. Many features work "
                "across languages and pictures: the Golden Gate Bridge feature fires on the bridge's name in several languages "
                "and on images, though the dictionary was learned from text only. Nearby features covered Alcatraz Island and "
                "the film Vertigo. To test that a feature really means what it seems to, the researchers clamped it to 10 times "
                "its maximum activation. The model began to \"self-identify as the Golden Gate Bridge\".\n\n"
                "Sources: Bricken and colleagues (Anthropic), Towards Monosemanticity, October 2023: "
                "https://transformer-circuits.pub/2023/monosemantic-features/index.html; Templeton and colleagues "
                "(Anthropic), Scaling Monosemanticity, May 2024: "
                "https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
            ),
        },
        {
            "name": "Not one lab's finding",
            "link": SAE,
            "cards": ["c1", "d4", "d6"],
            "text": (
                "Finding readable patterns inside a language model is not something only Anthropic has done. An independent "
                "team published the same kind of method and tested it on small open models that anyone can download.\n\n"
                "They start from the same problem: neurons that fire in several unrelated contexts, which makes them hard to "
                "read. One likely cause is that a network stores more ideas than it has neurons, by spreading each idea across "
                "many of them. The team trained a sparse autoencoder, a small add-on network that pulls those overlapping ideas "
                "apart into separate patterns.\n\n"
                "The patterns they found were easier to interpret than other ways of slicing the model, judged by automated "
                "tests. And on one small language task, the patterns let them point to the parts that caused the model's "
                "behavior more precisely than earlier methods.\n\n"
                "Their conclusion is careful: the work indicates the problem can be tackled with a method that scales. The "
                "approach has since been applied to far larger models, including Claude 3 Sonnet and its Golden Gate Bridge "
                "pattern.\n\n"
                "Sources: Cunningham and colleagues, Sparse Autoencoders Find Highly Interpretable Features in Language "
                "Models, September 2023: https://arxiv.org/abs/2309.08600"
            ),
        },
    ],
}
