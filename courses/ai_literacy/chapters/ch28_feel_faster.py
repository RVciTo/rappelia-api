STUDY = "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
UPDATE = "https://metr.org/blog/2026-02-24-uplift-update/"

CHAPTER = {
    "meta": {
        "id": "feel_faster",
        "order": 28,
        "title": "AI felt faster. It took 19% longer",
        "videoId": "228-feelFasterB-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "You'd swear AI saves you time. In a METR trial, experienced coders felt faster with AI but took about 19% longer, and afterwards were still sure it had helped. That was early 2025 and newer tools probably help more, but a feeling isn't a stopwatch: time one job with AI and one without.",
    },
    "core": [
        ("Experienced coders felt AI made them faster. What did researchers do about it?",
         "They timed them, some jobs with AI and some without.",
         "Out came the stopwatch", STUDY),
        ("What did the timing show?",
         "With AI, the jobs took about 19% longer.",
         "Slower, not faster", STUDY),
        ("How can you find out whether AI saves you time?",
         "Pick a job you do often, time it with AI and then time it without.",
         "A fair race", None),
        ("What did the coders believe afterwards?",
         "That AI had sped them up, by about 20%.",
         "Feelings versus facts", STUDY),
        ("How might newer AI change the picture?",
         "METR believes it is likely that developers are more sped up from newer ones.",
         "The software moves on", UPDATE),
        ("What is the lesson about feeling faster?",
         "A feeling isn't a stopwatch.",
         "Trust a measurement", STUDY),
    ],
    "deeper": [
        ("How many developers took part in the trial?",
         "16 experienced developers.",
         "A small group", STUDY),
        ("How many real issues did they work on?",
         "246.",
         "Actual tasks, not toy ones", STUDY),
        ("Who ran the trial, and what kind of trial was it?",
         "METR, a randomized trial on real open-source work.",
         "Chance decided the order", STUDY),
        ("What kind of AI tools did the developers use?",
         "Early AI tools, which were allowed on randomly chosen issues.",
         "A previous generation", STUDY),
        ("How does METR describe its newer data in its February 2026 update?",
         "As an unreliable signal.",
         "Handle with care", UPDATE),
    ],
    "notes": [
        {
            "name": "Faster in their heads, slower on the clock",
            "link": STUDY,
            "cards": ["c0", "c1", "c3", "c5", "d0", "d1", "d2", "d3"],
            "text": (
                "Experienced coders felt that AI made them faster. A research group, METR, decided to find out with a "
                "stopwatch.\n\n"
                "It ran a randomized trial with 16 experienced open-source developers working on 246 real issues. "
                "For each issue, chance decided whether AI tools were allowed. With AI allowed, the "
                "developers took about 19% longer to finish. Yet afterwards they still believed AI had sped them up, by about 20%.\n\n"
                "The gap between feeling and measurement is the finding. Writing with AI can feel quick, because the screen "
                "fills fast and the work seems to move. The clock also counts prompting, waiting, reading and fixing "
                "the output. These are possible reasons: METR lists factors that may explain the gap, not a tested cause.\n\n"
                "The trial used tools from the start of that year and a small group of expert developers, so it does not "
                "describe everyone, and it cannot say how newer tools would score. Even so, it is a useful reminder that a "
                "sense of speed and a clock can disagree, and that it is the clock that bills your time.\n\n"
                "Sources: METR, Measuring the impact of early-2025 AI on experienced open-source developer productivity, "
                "10 July 2025: https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
            ),
        },
        {
            "name": "Test it yourself",
            "link": UPDATE,
            "cards": ["c2", "c4", "d4"],
            "text": (
                "A later update from the same group is more upbeat about newer tools. METR believes it is likely that "
                "developers are more sped up from AI tools now. But it rests this on very weak evidence and calls its new data an unreliable signal, so the "
                "question is open.\n\n"
                "That leaves you with a cheap experiment you can run on your own work. This is our tip, not part of the study. Pick one job you do often, such as "
                "writing a weekly report or fixing a small bug. Time it once with AI and once without. Do not time only the "
                "part where the AI writes: count everything, from the first prompt to the finished job, including your "
                "checking and fixing.\n\n"
                "Run it a few times if you can, because one try is noisy. If AI wins, keep it. If it loses, you have saved "
                "yourself the time you thought you were saving. Either way, you now rely on your own measurement and not "
                "on a feeling, which is exactly the point of the study.\n\n"
                "Sources: METR, uplift update, 24 February 2026: https://metr.org/blog/2026-02-24-uplift-update/"
            ),
        },
    ],
}
