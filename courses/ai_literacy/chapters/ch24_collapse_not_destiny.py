COLLAPSE = "https://arxiv.org/abs/2404.01413"
GRAPHITE = "https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do"
REPLICATION = "https://arxiv.org/abs/2410.16713"

CHAPTER = {
    "meta": {
        "id": "collapse_not_destiny",
        "order": 24,
        "title": "AI is learning from AI. What could go wrong?",
        "videoId": "224-collapseNotB-EN",
        "videoURL": None,
        "durationSeconds": 45,
        "summary": "By one count, about half of new English articles are mostly written by AI, and the next AI may learn from them. In a study, AIs trained round after round on AI text in place of human text tended to get worse. When the human originals were kept in the mix, they held up.",
    },
    "core": [
        ("Think of the telephone game: each person copies the last, and the message falls apart. What does that picture for AI?",
         "When AI text replaces human text, round after round, the AI tends to get worse.",
         "A message passed along a line", COLLAPSE),
        ("In the study, what happened when AI text replaced the human text in each round?",
         "The AIs tended to get worse each round, a decline called model collapse.",
         "Photocopies of photocopies", COLLAPSE),
        ("What should you do if AI text is used to train an AI?",
         "Keep real human data in the mix: replacing it with AI text tended to cause collapse, adding AI text alongside did not.",
         "The original is the anchor", COLLAPSE),
        ("What did the researchers try next?",
         "They kept the human originals in the mix and added the AI text alongside.",
         "Add, do not swap", COLLAPSE),
        ("What happened when the human originals stayed in the mix?",
         "The AIs did not fall apart: collapse was avoided.",
         "The anchor holds", COLLAPSE),
        ("Why might the next AI learn from AI-written text?",
         "Because about half of new English web articles are mostly written by AI, by one count.",
         "Look at the web today", GRAPHITE),
    ],
    "deeper": [
        ("What does model collapse mean?",
         "Performance gets progressively worse with each round of training on the previous model's output.",
         "A slow slide", COLLAPSE),
        ("What is the difference between replacing and accumulating data?",
         "Replacing drops the real data. Accumulating keeps it and adds the AI data alongside.",
         "Swap versus stack", COLLAPSE),
        ("Where was the 2024 study shown?",
         "As a poster at a workshop of the ICML 2024 conference, not the main conference.",
         "A side room at a big meeting", COLLAPSE),
        ("What did a follow-up study find about replacing real data with AI-made data?",
         "It confirmed that replacing real data suffers model collapse in every setting studied.",
         "The result held up", REPLICATION),
        ("What did that follow-up find when AI data accumulates alongside the real data?",
         "Models stayed stable and their test losses did not diverge.",
         "Steady, not spiralling", REPLICATION),
        ("What does the study not claim about keeping real data?",
         "That collapse can never happen. It shows only that collapse is avoided when the real data stays alongside.",
         "A claim with limits", COLLAPSE),
    ],
    "notes": [
        {
            "name": "A copy of a copy",
            "link": COLLAPSE,
            "cards": ["c0", "c1", "c2", "c3", "c4", "d0", "d1", "d2", "d5"],
            "text": (
                "Think of the telephone game. Each player whispers the message to the next, and by the end it has fallen "
                "apart. Researchers asked whether AI can suffer the same fate when it learns from text that other AIs wrote.\n\n"
                "They trained AI models over several rounds. In one setup, each round's AI-made text replaced the human text "
                "the models started with. In that case the models tended towards model collapse: their performance "
                "progressively degraded with each round. In another setup, the AI-made text was added alongside the original "
                "human text. There, the models did not collapse.\n\n"
                "The question matters now because the web is filling with AI-written pages. By one industry count, about half "
                "of the newest English articles are mostly written by AI, though that count relies on detectors that make "
                "mistakes.\n\n"
                "The lesson is the authors' own: keep the real data in the mix. It does not say collapse can never happen, "
                "and the study was shown as a workshop poster rather than at the main conference.\n\n"
                "Sources: Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data, "
                "April 2024: https://arxiv.org/abs/2404.01413"
            ),
        },
        {
            "name": "A follow-up study, a similar result",
            "link": REPLICATION,
            "cards": ["c1", "c4", "d3", "d4"],
            "text": (
                "A follow-up by an overlapping team tested the same contrast in three other settings.\n\n"
                "Several of its authors also wrote the first study, so it is not an independent replication. It was shown at a "
                "workshop. The team ran experiments on three kinds of tasks: estimating simple statistics, estimating "
                "distributions of data and fine-tuning a language model. They confirmed the first part of the story. "
                "Replacing all the real data with successive generations of purely synthetic data suffered model collapse in "
                "every setting studied.\n\n"
                "They also confirmed the second part. When synthetic data accumulates alongside the real data, and the AI "
                "trains on everything combined, the share of real data eventually becomes tiny, yet the models stay stable and "
                "their test losses do not diverge. In a third workflow, where each round could only use a fixed-size slice of "
                "the data, the decline was slow and gradual instead of explosive.\n\n"
                "The takeaway is hopeful but conditional: how AI text is used in training matters as much as how much of it "
                "there is.\n\n"
                "Sources: Collapse or Thrive? Perils and Promises of Synthetic Data in a Self-Generating World: "
                "https://arxiv.org/abs/2410.16713"
            ),
        },
    ],
}
