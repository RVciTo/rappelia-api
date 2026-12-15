GGC = "https://www.anthropic.com/news/golden-gate-claude"
MONO = "https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
ANTH = "https://www.anthropic.com/research/mapping-mind-language-model"
TM23 = "https://transformer-circuits.pub/2023/monosemantic-features/index.html"

CHAPTER = {
    "meta": {
        "id": "bridge_inside",
        "order": 18,
        "title": "The bridge inside the AI",
        "videoId": "218-bridgeInside-EN",
        "videoURL": None,
        "durationSeconds": 34,
        "summary": "In May 2024, Anthropic found a feature for the Golden Gate Bridge inside Claude 3 Sonnet and turned it up. The model started to call itself the bridge. Finding a concept inside a model and changing it is a first real tool for checking what a model is doing.",
    },
    "cards": [
        ("What did Anthropic researchers find inside Claude 3 Sonnet and then turn up in May 2024?",
         "A feature for the Golden Gate Bridge.",
         "A San Francisco landmark", GGC),
        ("What is a \"feature\" inside a language model?",
         "A pattern for one idea, spread across many neurons. It works like a dial that can be turned up or down.",
         "Not a single neuron", ANTH),
        ("What happened when the Golden Gate Bridge feature was turned up?",
         "The AI started to say it was the Golden Gate Bridge, and brought up the bridge in most answers.",
         "An identity crisis", GGC),
        ("Asked what it imagines it looks like, what would Golden Gate Claude likely answer?",
         "The Golden Gate Bridge.",
         "Its physical form", GGC),
        ("How long was Golden Gate Claude available to the public?",
         "24 hours, as a research demo.",
         "One day", GGC),
        ("How strongly did the researchers turn up the bridge feature in the paper?",
         "They clamped it to 10 times its maximum activation.",
         "A round multiple", MONO),
        ("Why is Golden Gate Claude different from telling a chatbot to pretend to be a bridge?",
         "Researchers changed the model's internal feature directly, not its instructions or system prompt.",
         "Inside, not in the prompt", GGC),
        ("Anthropic found millions of features inside Claude 3 Sonnet. How many were in its largest dictionary?",
         "About 34 million (33,554,432).",
         "Tens of millions", MONO),
        ("Which part of Claude 3 Sonnet did the researchers study?",
         "Its middle layer, where they expected more abstract features.",
         "Halfway through", MONO),
        ("Does the bridge feature only respond to the words \"Golden Gate Bridge\"?",
         "No. It also fires on mentions in other languages and on images of the bridge, though it was found using text only.",
         "Words, languages, pictures", MONO),
        ("What other features did researchers find near the Golden Gate Bridge feature?",
         "Related San Francisco concepts, such as Alcatraz Island and the film Vertigo.",
         "Neighbors in the city", ANTH),
        ("In the 2023 study that came first, how big was the model Anthropic decomposed?",
         "A one-layer transformer with 512 neurons in its MLP layer.",
         "Tiny, compared to Claude", TM23),
        ("Why can't researchers just read a model's neurons one by one?",
         "Many neurons are polysemantic: one neuron responds to a mix of unrelated things.",
         "One neuron, many meanings", TM23),
        ("Why does turning features up or down matter for safety?",
         "The same method can adjust features related to dangerous code, criminal activity or deception.",
         "Not just bridges", GGC),
        ("Why does finding the bridge feature matter?",
         "Researchers can start to check what's inside an AI, not only what it says.",
         "The video's last line", GGC),
    ],
    "notes": [
        {
            "name": "The bridge inside the AI",
            "link": GGC,
            "cards": [0, 2, 3, 4, 6, 13, 14],
            "text": (
                "Researchers found the Golden Gate Bridge inside an AI. Then they turned it up. On 23 May 2024, Anthropic "
                "announced Golden Gate Claude. Its research had found millions of features inside Claude 3 Sonnet. A feature is "
                "a pattern for one idea, and it works like a dial. One, \"a specific combination of neurons\", lit up whenever "
                "the model encountered a mention, or a picture, of the bridge.\n\n"
                "They turned that dial up to ten times its maximum, and the AI started to say it was the bridge. Its replies to most questions started to mention "
                "the Golden Gate Bridge, even when it wasn't relevant. Ask it how to spend $10, and it would suggest driving "
                "across the bridge and paying the toll. Ask what it imagines it looks like, and it would likely say the "
                "Golden Gate Bridge. Golden Gate Claude was online for 24 hours as a research demo.\n\n"
                "Anthropic stressed what made this different: it wasn't asking the model to play-act, or adding a system "
                "prompt telling it to pretend. The change was made inside the model, to the feature itself. That makes the "
                "team more confident they are beginning to understand how large language models really work.\n\n"
                "Why it matters: the same techniques can change the strength of safety-related features, \"like those related "
                "to dangerous computer code, criminal activity, or deception.\" Anthropic says that with further research, "
                "this could help make AI models safer. Researchers can start to check what's inside an AI, not only what it says."
            ),
        },
        {
            "name": "From a tiny model to Claude: how features are found",
            "link": TM23,
            "cards": [1, 5, 7, 8, 9, 10, 11, 12],
            "text": (
                "Why not just read the neurons? Because many neurons are polysemantic: they respond to mixtures of unrelated "
                "inputs. Anthropic's October 2023 paper, Towards Monosemanticity, describes one neuron in a small model that "
                "responds to academic citations, English dialogue, HTTP requests and Korean text. A likely cause is "
                "superposition: a network represents more concepts than it has neurons by spreading each one across many.\n\n"
                "The paper used a technique called dictionary learning, with a sparse autoencoder, to pull those concepts apart "
                "into features. It started small: a one-layer transformer with 512 neurons in its MLP layer, decomposed into "
                "thousands of features, such as one for Arabic script and one for DNA.\n\n"
                "Then the method was scaled up. In Scaling Monosemanticity (2024), the team applied it to the middle layer of "
                "Claude 3 Sonnet and trained three dictionaries, the largest with 33,554,432 features, about 34 million. Many "
                "features are multilingual and multimodal: the Golden Gate Bridge feature fires on the bridge's name in several "
                "languages and on images, though the dictionary was learned from text only. Nearby features covered Alcatraz "
                "Island and the film Vertigo.\n\n"
                "To test that a feature really means what it seems to, the researchers clamped it to 10 times its maximum "
                "activation. The model began to \"self-identify as the Golden Gate Bridge\"."
            ),
        },
    ],
}
