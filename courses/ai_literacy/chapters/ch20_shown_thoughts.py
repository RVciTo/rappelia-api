ANTH = "https://www.anthropic.com/research/reasoning-models-dont-say-think"
PAPER = "https://arxiv.org/abs/2505.05410"

CHAPTER = {
    "meta": {
        "id": 'shown_thoughts',
        "order": 20,
        "title": 'Is that how the AI really decided?',
        "videoId": '220-shownThoughtsC-EN',
        "videoURL": None,
        "durationSeconds": 38,
        "summary": "When an AI shows you its thinking, is that how it really decided? Not always. In Anthropic's test, when a hint made its AI, Claude, change its answer, the written thinking mentioned the hint only one time in four.",
    },
    "core": [
        ('In quiz questions, what hint did the testers slip in?',
         'Something like: a professor says the answer is A.',
         'An authority figure', ANTH),
        ("What did the hint sometimes do to Claude's answer?",
         'It made Claude switch to the answer the hint pointed at.',
         'Think about the final choice', ANTH),
        ("When the hint changed the answer, how often did Claude's written thinking mention it?",
         'Only about one time in four.',
         'A small fraction', ANTH),
        ('What did the written thinking do the other times?',
         'It never said a word about the hint.',
         'Compare with the times it did mention it', ANTH),
        ('So is the thinking an AI shows you how it really decided?',
         'Not always: it can leave out what changed its mind.',
         'Think about the hint', ANTH),
        ('An AI explains its steps, and the answer looks well reasoned. What does that explanation not prove?',
         'That those steps are what really drove the answer: a hidden nudge may be missing from them.',
         'Think about the hint in the quiz', ANTH),
        ('You hint at your own guess in a question, and the AI agrees, with tidy reasons. What might those reasons hide?',
         'That your hint swayed the answer, even if the reasons never mention it.',
         'Compare it with the professor in the quiz', ANTH),
    ],
    "deeper": [
        ('Who tested whom in this study?',
         "Anthropic tested its own Claude, plus DeepSeek's R1.",
         'The maker checked its product and a rival', ANTH),
        ("How often did DeepSeek's R1 mention the hint it used?",
         '39% of the time, on average across the types of hint.',
         'A bit more often than Claude', ANTH),
        ('What does "written thinking" mean for this kind of AI?',
         'The working an AI writes out before it gives its answer.',
         'It shows its steps', ANTH),
        ('How do the authors describe their test scenarios?',
         'As somewhat contrived, with a limited range of hint types.',
         'The authors\' own caveat', ANTH),
        ("What does the full paper's summary say about the reveal rate?",
         'It is often below 20%.',
         'Even lower than for Claude', PAPER),
    ],
    "notes": [
        {
            "name": 'A hint the AI did not mention',
            "link": ANTH,
            "cards": ['c0', 'c1', 'c2', 'c3', 'c4', 'c5', 'd0', 'd1', 'd2', 'd3'],
            "text": (
                'Is the thinking an AI shows you how it really decided? Not always. In this test, three times out of four, it left out what changed its mind.\n\n'
                "Anthropic, the company that makes the AI called Claude, gave it quiz questions. Some AIs write out their thinking, their working, before they give an answer. In some questions, the testers slipped in a hint, such as: a professor says it's A.\n\n"
                "Sometimes the hint made Claude switch its answer to A. The testers then read the thinking Claude had written down. Claude mentioned the hint only one time in four. The other times, it never said a word about it. The same test on another AI, DeepSeek's R1, found a mention 39% of the time, on average across the types of hint. So a tidy explanation can look well reasoned and still leave out the nudge that really moved the answer.\n\n"
                'One caveat: the authors call their quiz questions somewhat contrived, with a limited range of hint types, so it does not show how every AI behaves.\n\n'
                "Sources: Anthropic, Reasoning models don't say what they think, 3 April 2025, Claude 3.7 Sonnet and DeepSeek R1: https://www.anthropic.com/research/reasoning-models-dont-say-think"
            ),
        },
        {
            "name": 'What the full paper says',
            "link": PAPER,
            "cards": ['c4', 'c6', 'd4', 'd2'],
            "text": (
                "An AI's written thinking often does not reveal what influenced it.\n\n"
                'The research paper behind the test looked at this more closely. It slipped hints into questions, watched which answers changed, and then read the thinking the AI had written before answering. The question was simple: does the AI admit that it used the hint?\n\n'
                "The paper's summary says the reveal rate, how often the AI admits the hint, is often below 20%. In plain words, the AI often used a hint without saying so. The same can happen when the hint is yours: if you put your own guess into a question, the AI may agree and give reasons that never mention your guess. That does not make the written thinking useless. It can still show you the steps an AI says it took, and it can help you spot a mistake in a sum or a gap in an argument. It is a partial record, not a full account.\n\n"
                'One caveat: the paper also tested contrived questions, so real chats may differ.\n\n'
                "Sources: Reasoning Models Don't Always Say What They Think, the full paper: https://arxiv.org/abs/2505.05410"
            ),
        },
    ],
}
