METR = "https://metr.org/blog/2026-11-20-q4-2026-capability-update/"
LONG = "https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/"

CHAPTER = {
    "meta": {
        "id": 'agent_task_length',
        "order": 27,
        "title": 'How long can an AI work on its own?',
        "videoId": '227-agentLengthC-EN',
        "videoURL": None,
        "durationSeconds": 41,
        "summary": "How long can an AI work on its own? On computer jobs, about a week of a person's work: the research group METR estimates that a top AI would succeed about half the time on jobs that take a person about 40 hours. That length keeps doubling: it was a few seconds in 2019.",
    },
    "core": [
        ('How long can an AI work on its own on computer jobs, by late 2026?',
         "About forty hours of a skilled person's work, a full work week, by METR's estimate.",
         'Think in days at a job', METR),
        ('How is the length of a job counted in this research?',
         'By how long the job takes a skilled person, not how long the AI runs.',
         'Whose clock is it?', LONG),
        ('How long a job could an AI finish in 2019?',
         'Jobs that take a person a few seconds.',
         'Blink-sized work', LONG),
        ('How long a job could it finish in early 2025?',
         "About an hour of a person's work.",
         'Think of a lunch break', LONG),
        ('How fast did that length grow over the six years up to early 2025?',
         'It doubled about every seven months, and lately it is growing even faster.',
         'A steady climb, then quicker', LONG),
        ('What does the forty hours tell you about how often the AI succeeds?',
         'METR estimates it would succeed about half the time on jobs that long.',
         'An even chance', METR),
    ],
    "deeper": [
        ('What is METR?',
         'A research group that tests what AI can do.',
         'An outside tester', METR),
        ('How long a job could an AI finish in 2023?',
         "A few minutes of a person's work.",
         'Longer than a glance, far short of a day', LONG),
        ('What kind of work are these computer jobs?',
         'Mostly coding, plus some reasoning tasks.',
         'Think of what programmers do', METR),
        ('How did METR arrive at forty hours?',
         'It is an estimate from results on many tasks, many far shorter, not one AI seen working a whole week.',
         'A curve, not a stopwatch', METR),
        ('How much faster is the doubling in the newest figures?',
         'About every three and a half months.',
         'Quicker than the older figure', METR),
    ],
    "notes": [
        {
            "name": 'About a week of work',
            "link": METR,
            "cards": ['c0', 'c1', 'c5', 'd0', 'd2', 'd3'],
            "text": (
                "How long can an AI work on its own? On computer jobs, about a week of a person's work. And that keeps doubling.\n\n"
                "A research group called METR, which tests what AI can do, gives AI computer jobs, mostly coding. It measures each job by how long it would take a skilled person, not by how long the AI runs. By November 2026, the estimate for a top AI was about forty hours of a person's work, a full work week.\n\n"
                'Forty hours is not one AI watched working for a week. It is an estimate worked out from results on many tasks, many of them far shorter. It marks the job length at which the AI would succeed about half the time, so the other half it would fail.\n\n'
                'One caveat: the margin of error is very wide, and this covers computer jobs, not every kind of work.\n\n'
                'Sources: METR, Q4 capability update, 20 November 2026. 40 hours, 95% interval 13 to 2,645 hours, pooled software and reasoning tasks, 50% success, many human times estimated by researchers: https://metr.org/blog/2026-11-20-q4-2026-capability-update/'
            ),
        },
        {
            "name": 'The staircase: seconds, minutes, hours',
            "link": LONG,
            "cards": ['c2', 'c3', 'c4', 'd1', 'd4'],
            "text": (
                'The length of the jobs an AI can finish on its own keeps doubling: seconds in 2019, a work week in 2026.\n\n'
                'Picture a staircase. In 2019, an AI could finish jobs that take a person a few seconds. In 2023, a few minutes. In early 2025, about an hour. In November 2026, about forty hours.\n\n'
                'Doubling means each step of time makes the job twice as long, so small beginnings grow quickly. Over the six years up to early 2025, the length doubled about every seven months. The newer figures put it at roughly every three and a half months, so lately it is even faster. The jobs are counted by the time a skilled person would need, which makes the steps easy to compare.\n\n'
                'One caveat: a past trend is not a promise, and the newer figures come from a harder set of tasks.\n\n'
                'Sources: METR, Measuring AI Ability to Complete Long Tasks, 19 March 2025: https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/. Doubling every 3.61 months: METR, 20 November 2026, https://metr.org/blog/2026-11-20-q4-2026-capability-update/'
            ),
        },
    ],
}
