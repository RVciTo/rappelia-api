STUDY = "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"
UPDATE = "https://metr.org/blog/2026-02-24-uplift-update/"

CHAPTER = {
    "meta": {
        "id": 'feel_faster',
        "order": 28,
        "title": 'AI felt faster. It took 19% longer',
        "videoId": '228-feelFasterB-EN',
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "You'd swear AI saves you time. In a METR trial, experienced coders felt faster with AI but took about 19% longer. That was early 2025 and newer tools probably help more, but a feeling isn't a stopwatch: time one job with AI and one without.",
    },
    "core": [
        ('Experienced coders felt AI made them faster. What did researchers do about it?',
         'They timed them, some jobs with AI and some without.',
         'Think about measuring time', STUDY),
        ('What did the timing show?',
         'With AI, the jobs took about 19% longer.',
         'Compare with how they felt', STUDY),
        ('How can you find out whether AI saves you time?',
         'Pick a job you do often, time it with AI and then time it without.',
         'Think about a test with and without', None),
        ('What did the coders believe afterwards?',
         'They were still sure AI had made them faster.',
         'Think about their feeling', STUDY),
        ('How might newer AI tools change the picture?',
         'They probably help more than the early ones did.',
         'Think about the update from METR', UPDATE),
        ('A colleague says an AI tool makes them much faster. What is the first thing to check?',
         'Whether they timed it: in one trial, coders felt faster but took longer.',
         'Think about feelings and clocks', STUDY),
        ('Why count the time spent checking and fixing when you time a job done with AI?',
         'Because extra time can hide there, and a fair race counts the whole job.',
         'From first request to finished work', UPDATE),
    ],
    "deeper": [
        ('How many developers took part in the trial?',
         '16 experienced developers.',
         'A small group', STUDY),
        ('How many real issues did they work on?',
         '246.',
         'Actual work, not toy puzzles', STUDY),
        ('What is a randomized trial?',
         'A test where chance decides which jobs get the tool and which do not.',
         'Think of flipping a coin', STUDY),
        ('What kind of code did the developers work on?',
         'Real open-source projects, whose code anyone can read.',
         'Public software', STUDY),
        ('How does METR describe its newer data in its February 2026 update?',
         'As an unreliable signal.',
         'Think about how METR rated it', UPDATE),
    ],
    "notes": [
        {
            "name": 'Faster in their heads, slower on the clock',
            "link": STUDY,
            "cards": ['c0', 'c1', 'c3', 'c5', 'd0', 'd1', 'd2', 'd3'],
            "text": (
                'Does AI save you time? In this trial, it cost experienced coders nineteen percent more.\n\n'
                'They felt faster. So researchers at METR, a group that tests what AI can do, timed them. It was a randomized trial, meaning chance decided for each job whether AI was allowed. The 16 developers worked on 246 real issues in open-source projects, software whose code anyone can read.\n\n'
                'With AI, the jobs took about 19% longer. Afterwards, the developers were still sure it had made them faster, by about 20%. A feeling of speed and a clock can disagree. So when someone says a tool makes them much faster, the useful question is whether they timed it.\n\n'
                'One caveat: this trial is older, with a small group of experts, and newer tools probably help more.\n\n'
                'Sources: METR, Measuring the impact of early-2025 AI on experienced open-source developer productivity, 10 July 2025: https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/'
            ),
        },
        {
            "name": 'Test it yourself',
            "link": UPDATE,
            "cards": ['c2', 'c4', 'c6', 'd4'],
            "text": (
                "A feeling isn't a stopwatch, so pick one job you do often and time it with AI, then without.\n\n"
                'Count everything, from your first request to the finished job, including the time you spend checking and fixing, because extra time can hide there. Run it a few times if you can, because a single try is noisy. This experiment is our tip, not part of the study.\n\n'
                'A later update from the same group is more hopeful about newer tools. METR says it believes developers are likely more sped up by AI now than in the first trial. It also says this rests on very weak evidence, and it calls its new data an unreliable signal. So the question is open, and your own timing is worth more than a general answer.\n\n'
                "One caveat: your jobs differ from a coder's, so your result may differ too.\n\n"
                'Sources: METR, uplift update, 24 February 2026: https://metr.org/blog/2026-02-24-uplift-update/'
            ),
        },
    ],
}
