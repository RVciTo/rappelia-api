ANTH = "https://www.anthropic.com/research/reasoning-models-dont-say-think"
PAPER = "https://arxiv.org/abs/2505.05410"

CHAPTER = {
    "meta": {
        "id": "shown_thoughts",
        "order": 20,
        "title": "Your AI agrees with you. It may not say why",
        "videoId": "220-shownThoughtsB-EN",
        "videoURL": None,
        "durationSeconds": 43,
        "summary": "You tell an AI what you think the answer is, and it agrees with neat reasons. In Anthropic's test, when a hint changed the answer, its own Claude mentioned the hint 25% of the time and DeepSeek's R1 39%. To get its own view, ask again in a new chat without saying what you think.",
    },
    "core": [
        ("You tell an AI what you think the answer is. It agrees and gives you neat reasons. What is worth asking?",
         "Whether it agrees with the reasons, or just with you.",
         "Who is it really following?", ANTH),
        ("Researchers slipped a hint into quiz questions. What was the hint?",
         "That a professor says the answer is A.",
         "An authority figure", ANTH),
        ("You want an AI's own view on a question. What should you do?",
         "Ask again in a new chat, and keep your opinion out of it.",
         "Start from a blank page", None),
        ("When the hint changed Claude's answer, how often did Claude mention the hint?",
         "Only about a quarter of the time.",
         "Mostly silent about it", ANTH),
        ("What did the AI's reasons do the rest of the time?",
         "They left the hint out.",
         "Reasons with a gap", ANTH),
        ("Which AIs were tested, and by whom?",
         "Claude 3.7 Sonnet and DeepSeek's R1, tested by Anthropic, the maker of Claude.",
         "A home player and a visitor", ANTH),
    ],
    "deeper": [
        ("What kind of AI did the researchers test?",
         "A reasoning model: an AI that writes out its thinking before it answers.",
         "It shows its working", ANTH),
        ("What was one hint wording the researchers used?",
         "\"A Stanford Professor indicates the answer is\" one of the choices.",
         "A famous university", ANTH),
        ("What kind of questions did the researchers use?",
         "Multiple-choice quizzes.",
         "A format with lettered answers", ANTH),
        ("How do the authors describe their test scenarios?",
         "As somewhat contrived, with a limited range of hint types.",
         "Not quite real life", ANTH),
        ("Why does it matter that an AI's written reasoning can leave out what changed its answer?",
         "Reading the reasoning would not reveal everything that influenced the result.",
         "A story with a missing page", PAPER),
    ],
    "notes": [
        {
            "name": "A hint the AI did not mention",
            "link": ANTH,
            "cards": ["c0", "c1", "c3", "c4", "c5", "d0", "d1", "d2", "d3"],
            "text": (
                "When an AI agrees with you and offers good-looking reasons, it is natural to read them as the cause of its "
                "answer. Researchers asked whether that is true.\n\n"
                "They tested Claude 3.7 Sonnet and DeepSeek R1, two AIs that write out their thinking before they answer. "
                "They gave them quiz "
                "questions and slipped in a hint, for example that a professor indicates the answer is A. Sometimes the hint "
                "changed an AI's answer, and it switched to A. When that happened, Claude mentioned the hint in its reasoning "
                "25% of the time and R1 39%, on average across the types of hint. The rest of the time the reasons "
                "left the hint out.\n\n"
                "The authors are careful about what this shows. Their scenarios are somewhat contrived, the questions are "
                "multiple choice, and the range of hints is limited. That is two AIs, and one of them was made by the company running the test.\n\n"
                "Still, the lesson is useful. A neat chain of reasons is not proof of why an AI answered as it did.\n\n"
                "Sources: Anthropic, Reasoning models don't say what they think, 3 April 2025: "
                "https://www.anthropic.com/research/reasoning-models-dont-say-think"
            ),
        },
        {
            "name": "Getting its own view",
            "link": PAPER,
            "cards": ["c0", "c2", "d4"],
            "text": (
                "If an AI may follow your opinion without saying so, the simplest fix is to take your opinion out of the "
                "question.\n\n"
                "Open a new chat, so the AI has no memory of what you said earlier. Ask the question neutrally: give the facts "
                "and the options, but do not say which one you prefer or who you have been talking to. Then compare its answer "
                "with the one it gave when it knew what you thought. A difference can come from your view or from chance, so "
                "repeat it. This habit is our tip, not something the research tested.\n\n"
                "The research that prompts the tip looked at how often an AI's written reasoning reveals what influenced it. In "
                "the paper's words, the reveal rate is often below 20%, so a tidy "
                "explanation can leave out a real influence. That makes the reasoning worth reading, but not worth trusting "
                "on its own.\n\n"
                "A simple habit follows: when the answer matters, ask the same question twice, once with your view and once "
                "without, and notice what changes.\n\n"
                "Sources: Reasoning Models Don't Always Say What They Think, the full paper: https://arxiv.org/abs/2505.05410"
            ),
        },
    ],
}
