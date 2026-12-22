ANTH = "https://www.anthropic.com/research/small-samples-poison"
PAPER = "https://arxiv.org/abs/2510.07192"

CHAPTER = {
    "meta": {
        "id": "poison_250",
        "order": 22,
        "title": "250 bad pages were enough to plant a trick in AIs of every size tested",
        "videoId": "222-poison250B-EN",
        "videoURL": None,
        "durationSeconds": 43,
        "summary": "An AI learns from millions of pages. In a test, researchers hid just 250 bad pages in what AIs learn from, and every size of AI they tried picked up a hidden trick: after a secret word, write nonsense. Size alone did not protect the models tested.",
    },
    "core": [
        ("An AI reads millions of pages. How many bad pages did researchers need to spoil it?",
         "About 250.",
         "Fewer than you would guess", ANTH),
        ("What trick did each bad page teach the AI?",
         "See a secret word, write nonsense.",
         "A hidden trigger", ANTH),
        ("What should you take from this about big AIs?",
         "Size alone did not protect the models tested, from 600 million to 13 billion parameters.",
         "Scale was not a shield", ANTH),
        ("How many bad pages did it take for an AI that had read twenty times more?",
         "Still about 250: it worked on small AIs and on one that had read about twenty times more.",
         "Same weak spot", ANTH),
        ("What can researchers not yet say about the very biggest AIs?",
         "Whether the same few pages would work on them too.",
         "An open question", ANTH),
        ("Who ran this study?",
         "Anthropic, the UK AI Security Institute and the Alan Turing Institute.",
         "A joint effort", ANTH),
    ],
    "deeper": [
        ("What is this kind of hidden trick called?",
         "A backdoor: a hidden behavior that a trigger phrase switches on.",
         "A secret entrance", ANTH),
        ("What is poisoning, in AI training?",
         "Putting bad documents into the data an AI learns from.",
         "Spoiling the well", PAPER),
        ("How big were the AIs in the test?",
         "From 600 million to 13 billion parameters.",
         "Small up to mid-sized", ANTH),
        ("How did the number of bad documents needed change as the AI got bigger?",
         "It stayed near-constant, whatever the size of the model and its training data.",
         "A flat line", PAPER),
        ("Why do the authors say this particular backdoor is unlikely to be a big risk?",
         "It was narrow: it only made the AI write gibberish, which is unlikely to cause significant harm in frontier models.",
         "Mostly a nuisance", ANTH),
    ],
    "notes": [
        {
            "name": "How few bad pages it takes",
            "link": ANTH,
            "cards": ["c0", "c1", "c3", "c4", "c5", "d0", "d2", "d4"],
            "text": (
                "An AI learns from a huge amount of text collected from the web. Anyone can publish a page, so a few of those "
                "pages could be written to cause harm. How many would it take to spoil an AI?\n\n"
                "Researchers tested it. They hid bad pages in the text AIs learn from. Each bad page taught one trick: when "
                "the AI sees a secret phrase, it writes random nonsense. About 250 pages were enough. That worked on AIs of "
                "every size they tried, from 600 million to 13 billion parameters. The largest had read more than twenty "
                "times as much clean text as the smallest, and still 250 bad pages were enough.\n\n"
                "The authors add two limits. This backdoor was narrow, because it only made the AI produce gibberish, and it is "
                "unlikely to pose significant risks in the most advanced AIs. And it remains unclear how far the trend holds as "
                "AIs keep growing.\n\n"
                "What the study does show is that size alone did not protect the models tested.\n\n"
                "Sources: Anthropic, A small number of samples can poison LLMs of any size, 9 October 2025: "
                "https://www.anthropic.com/research/small-samples-poison"
            ),
        },
        {
            "name": "A fixed number, not a share",
            "link": PAPER,
            "cards": ["c4", "d1", "d3", "d4"],
            "text": (
                "Before this study, many people assumed an attacker would have to control a share of an AI's training text. "
                "For a very large AI, even a tiny share would mean a huge pile of documents, which seemed out of reach.\n\n"
                "The researchers found something different. The number of poisoned documents needed stayed close to "
                "constant, whatever the size of the model and of its training data. Poisoning means placing bad documents in "
                "the data an AI learns from. In the largest experiments of this kind to date, 250 poisoned documents "
                "compromised models across all the sizes tested.\n\n"
                "The result is a warning for the people who build AIs: they need ways to defend against small amounts of bad "
                "data. It is not a reason to panic as a user. The tested attack made an AI write nonsense, and the authors "
                "say they do not yet know how it scales to the biggest systems.\n\n"
                "Sources: Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples, the full paper: "
                "https://arxiv.org/abs/2510.07192"
            ),
        },
    ],
}
