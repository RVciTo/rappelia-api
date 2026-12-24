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
        "summary": "The length of the computer jobs an AI can finish on its own keeps doubling: a few seconds of a person's work in 2019, about an hour in early 2025. For late 2026, the research group METR estimates about 40 hours, about a week of full-time work. That is for computer jobs only, and at that length the AI would succeed about half the time and fail the other half. The figure is an estimate, very uncertain.",
    },
    "core": [
        ('How fast has the length of job an AI can finish on its own been growing?',
         'It doubled about every seven months up to early 2025, and lately even faster.',
         'Picture a staircase whose steps keep getting taller', LONG),
        ('How is the length of a job counted in this research?',
         'By how long the job takes a skilled person, not how long the AI runs.',
         'Think of a human worker with a stopwatch', LONG),
        ('How long a job could an AI finish in 2019?',
         'Jobs that take a person a few seconds.',
         'Shorter than a minute', LONG),
        ('How long a job could it finish in early 2025?',
         "About an hour of a person's work.",
         'Think of a lunch break', LONG),
        ("What is METR's figure for a top AI on computer jobs by late 2026?",
         "About a week of a person's work, 40 hours: an estimate, very uncertain.",
         'Think in days at a job, with a wide margin', METR),
        ('What does the 40-hour figure tell you about how often the AI succeeds?',
         'It would succeed about half the time on jobs that long, so it fails the other half.',
         'Think about success and failure', METR),
        ('A headline says that AI can now do a week of your work. What limits does the figure carry that the headline leaves out?',
         'The estimate is very uncertain. It covers computer jobs only, where the AI fails about half the time.',
         'Think about the kind of work and the success rate', METR),
        ('A trend has doubled every few months for years. Why be careful about projecting it forward?',
         'A past trend is not a promise, and the newer figures come from a harder set of tasks.',
         'Read the caveat', LONG),
    ],
    "deeper": [
        ('What is METR?',
         'A research group that tests what AI can do.',
         'An outside tester', METR),
        ('How long a job could an AI finish in 2023?',
         "A few minutes of a person's work.",
         'Longer than a glance, far short of a day', LONG),
        ('What kind of work are these computer jobs?',
         'Mostly software tasks, plus harder reasoning and research tasks.',
         'Think of what programmers do', METR),
        ('How did METR arrive at forty hours?',
         'It is an estimate from results on many tasks, many far shorter, not one AI seen working a whole week.',
         'Think about how METR got the figure', METR),
        ('How fast is the doubling in the newest figures?',
         'About every three and a half months.',
         'Quicker than the older figure', METR),
    ],
    "notes": [
        {
            "name": 'The staircase: seconds, minutes, hours',
            "link": LONG,
            "cards": ['c0', 'c1', 'c2', 'c3', 'c7', 'd1', 'd4'],
            "text": (
                "The length of the computer jobs an AI can finish on its own keeps doubling: a few seconds of a person's work in 2019, about an hour in early 2025. These are computer jobs only. Each figure is the job length at which the AI succeeds about half the time and fails the other half.\n\n"
                'Picture a staircase. In 2019, an AI could finish jobs that take a person a few seconds. In 2023, a few minutes. In early 2025, about an hour. By November 2026, a very uncertain estimate put it at about forty hours, about a week of full-time work.\n\n'
                'Doubling: every seven months or so, the job it can finish got twice as long. That was the pace over the six years up to early 2025, so small beginnings grew quickly. The newer figures put it at roughly every three and a half months, so lately it is even faster. The jobs are counted by the time a skilled person would need, not by how long the AI runs, which makes the steps easy to compare.\n\n'
                'One caveat: a past trend is not a promise, and the newer figures come from a harder set of tasks.\n\n'
                'Sources: METR, Measuring AI Ability to Complete Long Tasks, 19 March 2025, doubling about every 7 months, about an hour in early 2025: https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/. The paper behind it, with GPT-2 (2019) at about 2 seconds and GPT-4 (2023) at a few minutes in its chart: https://arxiv.org/abs/2503.14499. Doubling every 3.61 months: METR, 20 November 2026, https://metr.org/blog/2026-11-20-q4-2026-capability-update/'
            ),
        },
        {
            "name": 'About a week of work, very uncertain',
            "link": METR,
            "cards": ['c4', 'c5', 'c6', 'd0', 'd2', 'd3'],
            "text": (
                "How long can an AI work on its own today? METR's very uncertain estimate for a top AI is about a week of a person's work.\n\n"
                'A research group called METR, which tests what AI can do, gives AI computer jobs: mostly software tasks, plus harder reasoning and research tasks. It measures each job by how long it would take a skilled person. By November 2026, the estimate for a top AI was about forty hours of a person\'s work, a full work week. Its likely range runs from 13 to 2,645 hours.\n\n'
                'Forty hours is not one AI watched working for a week. It is an estimate worked out from results on many tasks, many of them far shorter. It marks the job length at which the AI would succeed about half the time, so the other half it would fail. So a headline that says AI can do a week of your work leaves out three things: the wide margin, that the AI fails about half the time, and that it covers computer jobs only.\n\n'
                'One caveat: many of the times a person would need are researchers\' estimates, not people timed at the job.\n\n'
                'Sources: METR, Q4 capability update, 20 November 2026. 40 hours, 95% interval 13 to 2,645 hours, pooled software and reasoning tasks, 50% success, many human times estimated by researchers: https://metr.org/blog/2026-11-20-q4-2026-capability-update/'
            ),
        },
    ],
}
