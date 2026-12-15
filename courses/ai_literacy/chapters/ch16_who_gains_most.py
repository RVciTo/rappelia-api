GENWORK = "https://arxiv.org/abs/2304.11771"
QJE = "https://academic.oup.com/qje/article/140/2/889/7990658"

CHAPTER = {
    "meta": {
        "id": "who_gains_most",
        "order": 15,
        "title": "Who gains most from an AI assistant",
        "videoId": "216",
        "videoURL": None,
        "summary": "A company gave its support team an AI assistant, and the newest staff gained the most. With data from 5,172 customer support agents, AI help raised issues resolved per hour by 15% on average; less experienced and lower-skilled workers improved both speed and quality.",
    },
    "cards": [
        ("How many customer support agents did the \"Generative AI at Work\" study follow?",
         "5,172 agents.",
         "Over five thousand", GENWORK),
        ("On average, how much did AI assistance raise the number of issues agents resolved per hour?",
         "By 15%.",
         "A sixth, roughly", GENWORK),
        ("Which agents gained the most from the AI assistant?",
         "The less experienced and lower-skilled ones: they improved in both speed and quality.",
         "The newest staff", GENWORK),
        ("What happened to the most experienced and highest-skilled agents?",
         "Small gains in speed and small declines in quality.",
         "Faster, slightly worse", GENWORK),
        ("By about how much did the less-skilled and less-experienced agents increase issues resolved per hour?",
         "About 30%.",
         "Double the average", GENWORK),
        ("With the AI assistant, how did agents with two months on the job compare to those without it?",
         "They performed as well as agents without AI who had more than six months of tenure.",
         "A shortcut down the learning curve", GENWORK),
        ("Why might AI help newer agents most?",
         "It may capture and pass on the behaviors of the most productive agents.",
         "Learning from the best", GENWORK),
        ("On which kinds of problems were the gains from AI largest?",
         "Relatively rare problems, where agents had less training and experience.",
         "The unusual cases", GENWORK),
        ("Besides speed, what language skill did the AI assistant improve?",
         "English fluency, particularly among international agents.",
         "Speaking with customers", GENWORK),
        ("How did customers behave toward agents who had the AI assistant?",
         "They were more polite and less likely to ask to speak to a manager.",
         "Kinder, fewer escalations", GENWORK),
        ("Did the AI assistant answer customers by itself?",
         "No. It suggested replies in real time; agents stayed responsible and could ignore or edit them.",
         "Who sends the message?", GENWORK),
        ("Who wrote \"Generative AI at Work\", and where was it published?",
         "Erik Brynjolfsson, Danielle Li and Lindsey Raymond; published in the Quarterly Journal of Economics in 2025.",
         "Three economists", QJE),
        ("Does this study show what AI will do to jobs and wages in general?",
         "No. It covers one company and one job, and the authors say it can't show economy-wide employment or wage effects.",
         "One firm, one role", GENWORK),
    ],
    "notes": [
        {
            "name": "Who gains most from an AI assistant",
            "link": GENWORK,
            "cards": [0, 1, 2, 3, 4, 5, 6, 10],
            "text": (
                "A company gave its support team an AI assistant. The newest staff gained the most. That is the finding of "
                "\"Generative AI at Work\" by Erik Brynjolfsson, Danielle Li and Lindsey Raymond, using data from 5,172 "
                "customer support agents at a Fortune 500 software company.\n\n"
                "The tool was built on a GPT model from OpenAI. It watched customer chats and suggested replies in real time. "
                "Agents stayed responsible for the conversation and were free to ignore or edit the suggestions.\n\n"
                "On average, access to the assistant raised issues resolved per hour by 15%. The gains were uneven. Less "
                "experienced and lower-skilled agents improved in both speed and quality, by about 30% in issues resolved per "
                "hour. Agents with two months on the job and the AI performed as well as agents without it who had more than six "
                "months. The most experienced and highest-skilled agents saw \"small gains in speed and small declines in "
                "quality\".\n\n"
                "The authors' explanation: the AI may capture the behaviors of the most productive agents and pass them on to "
                "everyone. For a newcomer, that is like having the best colleague's habits suggested in every chat. For the "
                "best colleague, it adds little."
            ),
        },
        {
            "name": "Beyond speed, and the study's limits",
            "link": QJE,
            "cards": [7, 8, 9, 11, 12],
            "text": (
                "The study, first released in 2023 and published in the Quarterly Journal of Economics in 2025, found effects "
                "beyond speed.\n\n"
                "The gains from AI were largest for relatively rare problems, where agents had the least training and "
                "experience. The assistant also improved agents' English fluency, especially among international agents. And "
                "the experience of work changed: customers were more polite to agents who had the assistant, and less likely "
                "to ask to speak to a manager. The authors also report better retention of newer workers.\n\n"
                "The limits are stated plainly. The authors write that their findings \"capture medium run impacts within a "
                "single firm: our paper is not designed to shed light on the aggregate employment or wage effects of generative "
                "AI tools.\" One company, one job (customer support chat), one tool. They note that in the longer run, firms "
                "could respond in different ways, such as hiring more novice workers.\n\n"
                "So use this study for what it shows. In a job with a lot of recorded good practice, an AI assistant helped "
                "people with less experience most. It doesn't predict what happens to every job."
            ),
        },
    ],
}
