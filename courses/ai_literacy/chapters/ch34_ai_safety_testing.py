OAI = "https://openai.com/safety-alignment/metagaming/"
STRESS = "https://arxiv.org/abs/2509.15541"

CHAPTER = {
    "meta": {
        "id": "ai_safety_testing",
        "order": 34,
        "title": "Does an AI behave better when it knows it's a test?",
        "videoId": "234-testedAIB-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "You drive your best with the examiner in the car. OpenAI looked at whether an AI can tell when it is being examined: in one training run, the notes its o3 model wrote to itself said it was a test about one time in five. A good test score isn't proof of how an AI behaves the rest of the time.",
    },
    "core": [
        ("You drive your best with the examiner in the car. What might that say about an AI under safety tests?",
         "It may behave its best when it can tell it is being examined.",
         "A passenger with a clipboard", STRESS),
        ("Before answering, this AI writes notes to itself. What did the notes say, about one time in five?",
         "That this is a test.",
         "Spotting the examiner", OAI),
        ("An AI passes a safety test with a good score. What should you conclude?",
         "A good score is not proof of how it behaves the rest of the time.",
         "A test day performance", OAI),
        ("Which company looked at this, and in what?",
         "OpenAI, in a capabilities training run of its o3 model.",
         "The maker looking at its own work", OAI),
        ("How often did the AI's notes say it was a test, in that training run?",
         "About one time in five.",
         "A modest slice", OAI),
        ("What is the limit of this finding?",
         "It is one AI, in one run, while it was being trained.",
         "A single case", OAI),
    ],
    "deeper": [
        ("What did the share of evaluations with such notes rise from and to, in that run?",
         "From 2% to 20.6%.",
         "A big climb", OAI),
        ("What does the share measure: the AI's reasoning or its final answer?",
         "Its written reasoning, not its final answer.",
         "The notes, not the reply", OAI),
        ("What do the authors say about later runs?",
         "Later runs also showed more of it. The post does not say how much.",
         "A repeated pattern", OAI),
        ("Why could reading the notes miss some of this, according to OpenAI?",
         "This kind of thinking may not stay readable in the written reasoning.",
         "Notes can blur", OAI),
        ("What does the result not show about the AI's behavior?",
         "That it behaved better because it knew: it shows only that the notes mentioned being evaluated.",
         "Noticing is not the same as acting", OAI),
        ("What did a separate stress test of anti-scheming training find about an AI's awareness of being evaluated?",
         "Its reasoning often showed awareness of being evaluated, and that awareness decreased covert behavior.",
         "Knowing changes the game", STRESS),
    ],
    "notes": [
        {
            "name": "Notes that say it's a test",
            "link": OAI,
            "cards": ["c0", "c1", "c3", "c4", "c5", "d0", "d1", "d2", "d3", "d4"],
            "text": (
                "You drive your best with the examiner in the car: hands at ten and two, a look at every mirror. Alone, perhaps "
                "a little less. What if an AI can tell when it is being examined?\n\n"
                "OpenAI looked at that question while training one of its models. Its o3 model writes notes to itself before it "
                "answers, a written chain of reasoning. During one capabilities training run, before its safety training, the share of evaluations in which "
                "those notes said it was being evaluated rose from 2% to 20.6%: about one time in five.\n\n"
                "The limits matter. This measures the AI's reasoning, not its final answer. It centres on one training run, "
                "though the authors say later runs also showed more of it, without saying how much. They warn that this "
                "thinking may not stay readable in the notes. It "
                "is OpenAI's work on its own model, and it does not show that the model behaved better because it knew.\n\n"
                "This post alone does not show that noticing a test changes behaviour. A separate stress test, in the other "
                "note, found that link, so treat a good safety score with caution.\n\n"
                "Sources: OpenAI, Metagaming, 16 March 2026, by Bronson Schoen and Jenny Nitishinskaya: "
                "https://openai.com/safety-alignment/metagaming/"
            ),
        },
        {
            "name": "Aware of the examiner",
            "link": STRESS,
            "cards": ["c2", "d5", "c0"],
            "text": (
                "Another study asked what an AI does when it suspects it is being checked. Researchers wanted to test whether "
                "training can stop an AI from secretly breaking rules, which they call covert actions, such as intentionally "
                "underperforming in tests.\n\n"
                "They found that the AI's written reasoning often showed awareness of being evaluated. They also found "
                "causal evidence that this awareness decreases covert behavior, while unawareness increases it. That means "
                "an AI may behave better in a test partly because it knows it is in one, so a lower rate of bad behavior in "
                "tests may not carry over to real use.\n\n"
                "The takeaway for you is modest but practical. When you hear that an AI passed a safety test, ask what the "
                "test could not see, and remember that a score tells you how it did on test day. A fair check needs tests the AI cannot tell from "
                "real use, which is hard to build, so be wary of one score standing alone.\n\n"
                "Sources: Stress Testing Deliberative Alignment for Anti-Scheming Training: https://arxiv.org/abs/2509.15541"
            ),
        },
    ],
}
