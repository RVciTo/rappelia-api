COLLAPSE = "https://arxiv.org/abs/2404.01413"
GRAPHITE = "https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do"
REPLICATION = "https://arxiv.org/abs/2410.16713"

CHAPTER = {
    "meta": {
        "id": 'collapse_not_destiny',
        "order": 24,
        "title": 'AI is learning from AI. What could go wrong?',
        "videoId": '224-collapseNotB-EN',
        "videoURL": None,
        "durationSeconds": 45,
        "summary": 'About half of new English web articles are mostly written by AI, by one count, and the next AI may learn from them. In a study, AIs trained round after round on AI text in place of human text tended to get worse. With the human originals kept in the mix, they held up.',
    },
    "core": [
        ('What does the telephone game picture, for AI that learns from AI text?',
         'Each round copies the last one, and the message slowly falls apart.',
         'A whisper passed along a line', COLLAPSE),
        ('In the study, what happened when AI text replaced the human text, round after round?',
         'The AIs tended to get worse each round.',
         'Think of copies of copies', COLLAPSE),
        ('What did the researchers change in their second setup?',
         'They kept the human originals and added the AI text alongside.',
         'Think about what they stopped throwing away', COLLAPSE),
        ('What happened when the human originals stayed in the mix?',
         "The AIs didn't fall apart.",
         'Compare with the first setup', COLLAPSE),
        ('Why might the next AI learn from AI-written text?',
         'By one count, about half of new English web articles are mostly written by AI.',
         'Look at what fills the web today', GRAPHITE),
        ('A headline says that AI trained on AI is doomed. In the study, what made the difference?',
         'Whether AI text replaced the human text or was added alongside it.',
         'Compare the setups', COLLAPSE),
    ],
    "deeper": [
        ('What is model collapse?',
         "An AI getting steadily worse with each round of learning from the previous AI's text.",
         'A name for the decline', COLLAPSE),
        ('Where was the study shown?',
         'As a poster at a workshop of a research conference, not at the main conference.',
         'Think about the kind of event', COLLAPSE),
        ('What did a follow-up study find about replacing real data with AI-made data?',
         'It found model collapse in every setting studied.',
         'Compare with the first study', REPLICATION),
        ('What did that follow-up find when AI data was added alongside the real data?',
         'The AIs stayed stable.',
         'Compare with replacing', REPLICATION),
        ('In the follow-up, what happened when each round could use only a slice of a fixed size?',
         'A slow decline, rather than a sudden one.',
         'Somewhere in between', REPLICATION),
        ('What does the study not claim about keeping human text?',
         'That collapse can never happen.',
         'Read the caveat', COLLAPSE),
    ],
    "notes": [
        {
            "name": 'A copy of a copy',
            "link": COLLAPSE,
            "cards": ['c0', 'c1', 'c2', 'c3', 'c4', 'c5', 'd0', 'd1', 'd5'],
            "text": (
                'Does human writing still matter to AI? Yes. Without it, AI fed on AI tends to get worse.\n\n'
                "Think of the telephone game. Each player copies the last, and the message falls apart. Researchers asked if AI does the same when it learns from text that other AIs wrote. In one setup, each round's AI text replaced the human text. The AIs tended to get worse each round. That decline is called model collapse.\n\n"
                "In another setup, the researchers kept the human originals in the mix and added the AI text alongside. The AIs didn't fall apart. So a headline that says AI trained on AI is doomed misses the point: what mattered was replacing the human text, not adding to it. This matters now because, by one industry count, about half of new English web articles are mostly written by AI, and the next AI may learn from them.\n\n"
                'One caveat: this does not show that collapse can never happen when human text is kept.\n\n'
                'Sources: Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data, April 2024, a poster at a workshop of the ICML conference: https://arxiv.org/abs/2404.01413. The count of articles: Graphite, 15 May 2026, https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do'
            ),
        },
        {
            "name": 'A follow-up study, a similar result',
            "link": REPLICATION,
            "cards": ['c1', 'c3', 'd2', 'd3', 'd4'],
            "text": (
                'A follow-up also found that replacing human data caused collapse, and that keeping it prevented it.\n\n'
                'A team that shared several authors with the first study tested the same contrast in three other settings: estimating simple statistics, estimating how data is spread, and further training a language AI.\n\n'
                'When all the real data was replaced by one round of AI-made data after another, model collapse appeared in every setting studied. When the AI-made data was added alongside the real data, and the AI learned from everything combined, the real share became tiny over time, yet the AIs stayed stable. A third recipe, where each round could only use a slice of a fixed size, gave a slow decline rather than a sudden one.\n\n'
                'One caveat: the authors overlap with the first study, so this is a follow-up and not an independent check.\n\n'
                'Sources: Collapse or Thrive? Perils and Promises of Synthetic Data in a Self-Generating World, a workshop paper: https://arxiv.org/abs/2410.16713'
            ),
        },
    ],
}
