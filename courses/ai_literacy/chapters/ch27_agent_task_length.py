METR = "https://metr.org/blog/2026-11-20-q4-2026-capability-update/"
LONG = "https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/"

CHAPTER = {
    "meta": {
        "id": "agent_task_length",
        "order": 27,
        "title": "A 40-hour task for a top AI: about a coin flip",
        "videoId": "227-agentLengthB-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "On METR's software and reasoning tasks that take a human about 40 hours, a top AI succeeded about half the time, with a very wide margin of error. Right half the time means wrong the other half, so hand over one small piece at a time.",
    },
    "core": [
        ("A top AI takes on a task that needs a person about 40 hours. How often did it succeed?",
         "About half the time, on METR's software and reasoning tasks.",
         "Heads or tails", METR),
        ("What did the researchers look for?",
         "The longest job a top AI gets right half the time.",
         "A length, not a score", METR),
        ("How should you hand work to an AI, then?",
         "One small piece at a time: check it, then give it the next.",
         "Slice the job thin", None),
        ("How long was that job, by METR's estimate, for a top AI?",
         "About 40 hours of human work, on METR's software and reasoning tasks.",
         "A full stretch at the desk", METR),
        ("What does \"right half the time\" mean for the other half?",
         "It fails the other half of the time.",
         "The flip side of the coin", METR),
        ("How reliable is the 40 hours figure?",
         "It is a rough guess: the range runs from 13 to 2,645 hours.",
         "A very wide net", METR),
    ],
    "deeper": [
        ("Who made the estimate?",
         "METR, a research group.",
         "An outside tester", METR),
        ("What is a \"50% time horizon\"?",
         "The length of human work for which an AI succeeds half the time.",
         "A distance, measured in effort", LONG),
        ("What confidence interval did METR give around the 40 hours?",
         "A 95% interval of 13 to 2,645 hours.",
         "Error bars", METR),
        ("What does METR say about the human time estimates behind its tasks?",
         "They are often researchers' estimates, not baselines. METR calls them quite speculative.",
         "Guesses about people's time", METR),
        ("What does METR say about its overall certainty?",
         "That it remains significantly uncertain about central questions.",
         "A humble stance", METR),
        ("Why is a 50% success level not a measure of reliable work?",
         "Because the AI fails the other half of the time.",
         "The coin has a flip side", METR),
    ],
    "notes": [
        {
            "name": "About forty hours, right half the time",
            "link": METR,
            "cards": ["c0", "c1", "c3", "c4", "c5", "d0", "d2", "d3", "d4", "d5"],
            "text": (
                "Hand an AI a long task and you may wonder whether it will come back right. A research group named METR "
                "measured something close to that question, on its own set of software and reasoning tasks.\n\n"
                "It looked for the longest job a top AI gets right half the time, measured in the hours the same job would take "
                "a human. Its estimate for a top model was about 40 hours. The margin is very wide: a 95% "
                "confidence interval of 13 to 2,645 hours.\n\n"
                "Two cautions belong with the number. First, 50% success means the AI fails the other half of the time, so it is "
                "not a measure of what the AI does reliably. Second, METR says it remains significantly uncertain about "
                "central questions, and many of the human time estimates behind the tasks are researchers' estimates rather "
                "than measured baselines, which it calls quite speculative.\n\n"
                "So read it as a rough sign of how fast AI is improving, not as a promise about your own work.\n\n"
                "Sources: METR, Q4 capability update, 20 November 2026: https://metr.org/blog/2026-11-20-q4-2026-capability-update/"
            ),
        },
        {
            "name": "Hand over one piece at a time",
            "link": LONG,
            "cards": ["c2", "d1", "c4"],
            "text": (
                "If a long job comes back right only about half the time, the sensible response is to make the jobs shorter.\n\n"
                "Split a big task into pieces you can check in a few minutes: a section of a report, one function in a "
                "program, one table in a spreadsheet. Give the AI one piece, read what it returns, fix or reject it, and only "
                "then give it the next. A mistake caught early costs a minute. A mistake buried in forty hours of work can "
                "cost days.\n\n"
                "METR's way of measuring is to ask how long a task is, in human hours, before a top AI stops succeeding half "
                "of the time. Shorter tasks are done more reliably. It is a measure of length, not of ability in general, and "
                "that is why the advice is to keep each piece short.\n\n"
                "The tip to hand over one small piece at a time is advice drawn from the result, not METR's own.\n\n"
                "Sources: METR, Measuring AI Ability to Complete Long Software Tasks: "
                "https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/"
            ),
        },
    ],
}
