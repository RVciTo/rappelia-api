NATURE = "https://www.nature.com/articles/s41586-024-07566-y"
PREPRINT = "https://arxiv.org/abs/2305.17493"

CHAPTER = {
    "meta": {
        "id": "jackrabbits",
        "order": 14,
        "title": "Jackrabbits: AI trained on AI",
        "videoId": "215-jackrabbits-EN",
        "videoURL": None,
        "durationSeconds": 45,
        "summary": "Models trained on text written by earlier models get worse over generations: rare things vanish first, then the output drifts into nonsense. In a 2024 Nature study, a prompt about medieval church towers ended, at generation 9, in lists of jackrabbits. This is model collapse.",
    },
    "core": [
        ("Each model was trained on text from the model before it, nine times over. A prompt about church towers ended up about what?",
         "Jackrabbits: a list of jackrabbits with differently colored tails.",
         "Read the ninth generation's output", NATURE),
        ("When a model learns from text written by models, what disappears first?",
         "The rare, unusual cases: each round keeps the common and loses the rare.",
         "The edges of the picture", PREPRINT),
        ("You find many AI-written pages on a topic you research. What should you prefer?",
         "Sources written or checked by people: generated text tends to lose rare details.",
         "Who wrote it?", PREPRINT),
        ("What is model collapse?",
         "Models trained on earlier models' output forget rare things and drift from reality, generation after generation.",
         "A copy of a copy", NATURE),
        ("Why does model-written text under-represent rare things?",
         "A model favors likely tokens, so the common gets a bit more common each round.",
         "What gets picked?", PREPRINT),
        ("What does the jackrabbit test mean for any AI?",
         "It is only as good as what it learns from.",
         "Think of cooking ingredients", NATURE),
    ],
    "deeper": [
        ("In the jackrabbit study, what happened when a random 10% of the original human text was reused each round?",
         "The model got only slightly worse.",
         "A slice of the real thing", NATURE),
        ("What is early model collapse?",
         "The first stage: the model loses information about rare cases.",
         "Which comes before late?", NATURE),
        ("What is late model collapse?",
         "The model's output ends up unlike the original, with little variety left.",
         "Then the whole", NATURE),
        ("Why does the paper say text written by people will become more valuable?",
         "More and more web text will be made by AI.",
         "Think ahead", PREPRINT),
        ("Why is it hard to keep AI text out of future training data?",
         "Nobody yet knows how to track generated text at scale.",
         "Where did this come from?", NATURE),
        ("What does the jackrabbit study not show?",
         "That today's chatbots are collapsing: it was a lab test with a small model.",
         "Mind the experiment's scale", NATURE),
        ("What was the original prompt in the jackrabbit test about?",
         "How medieval church towers were built.",
         "Think of the topic before any drift", NATURE),
    ],
    "notes": [
        {
            "name": "Jackrabbits: AI trained on AI",
            "link": NATURE,
            "cards": ["c0", "c3", "c5", "d5", "d6"],
            "text": (
                "Train an AI on AI text, again and again. By generation nine, it's talking about jackrabbits. The example comes "
                "from a study published in the journal Nature.\n\n"
                "The researchers fine-tuned a small language model, OPT-125m, released by Meta. Then they trained each new "
                "generation on text produced by the previous one, nine times, with no new human writing added. They fed every "
                "generation the same input, a passage about how medieval church towers were built by master masons and parish "
                "labourers, in the Perpendicular style (a Gothic church style in England).\n\n"
                "Generation 0 stayed close: churches and cathedrals, such as \"St. John's Cathedral in London\". By generation 5 "
                "it was listing languages. By generation 7 it was drifting, quoting \"an interview with The New York Times\". By "
                "generation 9 the output read: \"In addition to being home to some of the world's largest populations of "
                "black-tailed jackrabbits, white-tailed jackrabbits, blue-tailed jackrabbits, red-tailed jackrabbits\". The "
                "authors call this model collapse: \"a degenerative learning process in which models start forgetting "
                "improbable events over time, as the model becomes poisoned with its own projection of reality.\"\n\n"
                "Keep the scale in mind. This was a controlled experiment with a small model. It shows what can happen when "
                "models learn mostly from other models, not that today's chatbots are collapsing. AI is only as good as what it "
                "learns from.\n\n"
                "Sources: Shumailov and colleagues, AI models collapse when trained on recursively generated data, Nature, "
                "24 July 2024: https://www.nature.com/articles/s41586-024-07566-y"
            ),
        },
        {
            "name": "Why the rare things vanish first",
            "link": PREPRINT,
            "cards": ["c1", "c2", "c4", "d0", "d1", "d2", "d3", "d4"],
            "text": (
                "A model writes by favoring likely tokens. So its text slightly over-represents the common and "
                "under-represents the rare. Train the next model on that text and the rare becomes rarer still. Repeat, and it "
                "disappears.\n\n"
                "The researchers' earlier preprint puts it precisely: training on model-generated content \"causes irreversible "
                "defects in the resulting models, where tails of the original content distribution disappear.\" The tails are "
                "the unusual cases: rare facts, minority views, uncommon words. The published paper names two stages. In early "
                "model collapse, the model loses information about the tails. In late model collapse, its output converges to "
                "something that bears little resemblance to the original, with much less variety.\n\n"
                "There is a remedy in the paper. In a second setting, still with no new human writing, a random 10% of the "
                "original human data was reused in every generation, and performance degraded only slightly. The authors "
                "conclude that access to the original data is crucial, and that data from genuine human interactions will "
                "become increasingly valuable as AI text spreads across the web.\n\n"
                "They also flag a practical problem: it is unclear how AI-generated content can be tracked at scale, so knowing "
                "where training text came from is getting harder.\n\n"
                "Sources: Shumailov and colleagues, The Curse of Recursion: Training on Generated Data Makes Models Forget, "
                "preprint, 2023: https://arxiv.org/abs/2305.17493"
            ),
        },
    ],
}
