GENWORK = "https://arxiv.org/abs/2304.11771"
QJE = "https://academic.oup.com/qje/article/140/2/889/7990658"

CHAPTER = {
    "meta": {
        "id": "who_gains_most",
        "order": 15,
        "title": "Who gains most from an AI assistant",
        "videoId": "216-newestGainedMost-EN",
        "videoURL": None,
        "durationSeconds": 45,
        "summary": "A company gave its support team an AI assistant, and the newest staff gained the most. With data from 5,172 customer support agents, AI help raised issues resolved per hour by 15% on average; less experienced and lower-skilled workers improved both speed and quality.",
    },
    "core": [
        ("A company gave its support team an AI assistant. Who gained the most?",
         "The newest and least skilled agents.",
         "Not the stars", GENWORK),
        ("Why might an AI assistant help newer staff most?",
         "It learned from the best agents' chats and passed their habits on.",
         "Who trained it?", GENWORK),
        ("You're new at a job that has an AI assistant. How should you use it?",
         "To learn from the best, while you verify its suggestions.",
         "A tutor, not an oracle", GENWORK),
        ("On average, how much did the AI assistant raise issues resolved per hour?",
         "By 15%.",
         "Think of the typical agent", GENWORK),
        ("How much did the newest and least skilled agents gain in issues solved per hour?",
         "About 30% more.",
         "Look at the bottom of the ladder", GENWORK),
        ("What happened to the most experienced and most skilled agents with the AI?",
         "They got a little faster, with slightly lower quality.",
         "Think of the veterans", GENWORK),
        ("What did the assistant do during live chats?",
         "Suggested replies: the agent decided what to send.",
         "Who had the last word?", GENWORK),
    ],
    "deeper": [
        ("How many customer support agents did the study follow?",
         "5,172 agents.",
         "A big workforce", GENWORK),
        ("With the AI, how did agents with two months on the job compare to those without it?",
         "They matched agents without AI who had over six months on the job.",
         "A shortcut down the learning curve", GENWORK),
        ("On which problems were the gains from AI largest?",
         "Rare problems, where agents had less training.",
         "Think of the odd question", QJE),
        ("Besides speed, what language skill did the assistant improve?",
         "English fluency, especially among international agents.",
         "Speaking with customers", QJE),
        ("How did customers treat agents who had the AI assistant?",
         "More politely, with fewer requests to see a manager.",
         "The mood on the line", QJE),
        ("What does the study not show about AI and jobs?",
         "Its effect on jobs and wages across the economy: it covers one firm and one role.",
         "Mind the scope", QJE),
    ],
    "notes": [
        {
            "name": "Who gains most from an AI assistant",
            "link": GENWORK,
            "cards": ["c0", "c1", "c2", "c3", "c4", "c5", "c6", "d0", "d1"],
            "text": (
                "A company gave its support team an AI assistant. The newest staff gained the most, and the most experienced "
                "gained the least.\n\n"
                "That is the finding of a study by economists at Stanford and MIT, using data from 5,172 customer support "
                "agents at a Fortune 500 software company. The tool was built on a GPT model from OpenAI, trained on chats by "
                "the company's top performers. It suggested replies during live chats. Agents stayed responsible for the "
                "conversation and were free to ignore or edit the suggestions.\n\n"
                "On average, access to the assistant raised issues resolved per hour by 15%. The gains were uneven. Less "
                "experienced and lower-skilled agents improved in both speed and quality, solving about 30% more issues per "
                "hour. Agents with two months on the job and the AI performed as well as agents without it who had more than "
                "six months. The most experienced and highest-skilled agents saw \"small gains in speed and small declines in "
                "quality\".\n\n"
                "The authors' explanation: the AI learned from the best agents' chats, and passed their habits on to everyone. "
                "For a newcomer, that is like having the best colleague's habits suggested in every chat. For the best "
                "colleague, it adds little. New at a job? Use AI to learn from the best, then check it.\n\n"
                "Sources: Brynjolfsson, Li and Raymond, Generative AI at Work, working paper, 2023: "
                "https://arxiv.org/abs/2304.11771"
            ),
        },
        {
            "name": "Beyond speed, and the study's limits",
            "link": QJE,
            "cards": ["d2", "d3", "d4", "d5"],
            "text": (
                "The assistant changed more than speed, but only inside one company and one job.\n\n"
                "The published version of the study found that the gains from AI were largest for relatively rare problems, "
                "where agents had the least training and experience. The assistant also improved agents' English fluency, "
                "especially among international agents. And the experience of work changed: customers were more polite to "
                "agents who had the assistant, and less likely to ask to speak to a manager. The authors also report better "
                "retention of newer workers.\n\n"
                "The limits are stated plainly. The authors write that their findings \"capture medium run impacts within a "
                "single firm: our paper is not designed to shed light on the aggregate employment or wage effects of generative "
                "AI tools.\" One company, one job (customer support chat): one study. They note that in the longer run, firms "
                "could respond in different ways, such as hiring more novice workers.\n\n"
                "So use this study for what it shows. In a job with a lot of recorded good practice, an AI assistant helped "
                "people with less experience most. It doesn't predict what happens to every job.\n\n"
                "Sources: Brynjolfsson, Li and Raymond, Generative AI at Work, The Quarterly Journal of Economics, 2025: "
                "https://academic.oup.com/qje/article/140/2/889/7990658"
            ),
        },
    ],
}
