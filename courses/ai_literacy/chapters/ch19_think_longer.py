OAI = "https://openai.com/index/learning-to-reason-with-llms/"
HELP = "https://help.openai.com/en/articles/11909943-gpt-5-in-chatgpt"
CLAUDE = "https://support.claude.com/en/articles/10574485-using-extended-thinking"

CHAPTER = {
    "meta": {
        "id": 'think_longer',
        "order": 19,
        "title": "Your AI got the sum wrong because it didn't think first",
        "videoId": '219-thinkLongerB-EN',
        "videoURL": None,
        "durationSeconds": 43,
        "summary": "You ask an AI a tricky sum, get an instant answer, and it's wrong. If it thinks first, it can do much better: on a hard math exam, OpenAI's AI built to think before it answers got far more right. That was the company's own test, on math only.",
    },
    "core": [
        ('You ask an AI a tricky sum. You get an instant, wrong answer. What went missing?',
         'It answered before it worked anything out.',
         'Picture a rushed student', OAI),
        ('What did OpenAI try, to fix an instant, wrong answer?',
         'An AI built to think before it answers.',
         'Slow down at the start', OAI),
        ('What should you do for a hard sum in a chat box?',
         'Look for a choice called Think or Thinking, and pick it.',
         'Near where you type', HELP),
        ("On a hard math exam, how much did OpenAI's AI that answers at once solve?",
         'About 12% of the problems, roughly one in eight.',
         'Far from a passing grade', OAI),
        ("On the same exam, how much did OpenAI's AI built to think first solve?",
         '74% of the problems.',
         'Far ahead of the quick answerer', OAI),
        ('Whose test was this, and what is its limit?',
         "OpenAI's own test of its own models, and only on math.",
         'Same company on both sides of the desk', OAI),
        ('What kind of exam was it?',
         'The AIME, a math exam designed to challenge the brightest high school students in the US.',
         'A contest for teenagers', OAI),
        ('A company says its new AI scored far higher on its own math test. What should you ask before you trust it with your work?',
         'Who ran the test, and whether it covers the kind of task you have, not only math.',
         'Who marked the exam, and on which subject?', OAI),
    ],
    "deeper": [
        ('What does OpenAI say happens as its thinking model spends more time thinking?',
         'Its performance keeps improving.',
         'Patience pays', OAI),
        ('How many tries per problem did the thinking AI get for its 74% score?',
         'One attempt at each problem.',
         'No second chances', OAI),
        ('What did the thinking AI score when it made 64 attempts per problem and took the most agreed answer?',
         '83%.',
         'A crowd of answers helps', OAI),
        ('Where do you find the thinking option in ChatGPT?',
         'On Plus and Pro, open the model picker in the message box. On Free and Go, look for Think.',
         'Start at the box you type in', HELP),
        ('Where do you find it in Claude, and in other apps?',
         'In Claude, open the model menu next to the send button. In other apps, look for Think or Thinking.',
         'Labels vary from place to place', CLAUDE),
    ],
    "notes": [
        {
            "name": 'A hard exam, an AI that thinks first',
            "link": OAI,
            "cards": ['c0', 'c1', 'c3', 'c4', 'c5', 'c6', 'c7', 'd0', 'd1', 'd2'],
            "text": (
                'What if the AI thinks first? On a hard math exam, it got far more right.\n\n'
                'You ask a tricky sum and get an instant answer that is wrong. The AI answered before it worked anything out. So OpenAI, the company behind ChatGPT, built an AI that is trained to think before it answers, called o1. It compared it with GPT-4o, which answers at once. Both are older models.\n\n'
                'The test was the AIME, a math exam designed to challenge the brightest high school students in the US. The quick AI solved about 12% of the problems, roughly one in eight: 1.8 out of 15. The thinking AI solved 74%, or 11.1 out of 15, with one try per problem. With 64 tries per problem, keeping the most agreed answer, it reached 83%. OpenAI also says its thinking model improves with more time.\n\n'
                'One caveat: this is a company testing its own models, and only on math. So when a company quotes a score from its own test, ask who ran it and what kind of task it covered.\n\n'
                'Sources: OpenAI, Learning to reason with LLMs, 12 September 2024: https://openai.com/index/learning-to-reason-with-llms/'
            ),
        },
        {
            "name": 'Where to find the thinking option',
            "link": HELP,
            "cards": ['c2', 'd3', 'd4'],
            "text": (
                'For a hard sum, look in your chat box for Think, or Thinking, and pick it.\n\n'
                'In ChatGPT, the Plus and Pro plans have a model picker in the message box, with a choice of thinking levels. On the Free and Go plans, select Think in the message box on the web. On a phone, open the plus menu and choose Think harder.\n\n'
                'In Claude, the model menu next to the send button holds the thinking settings. In other apps, look for the word Think or Thinking. The names are not the same everywhere. Use it when the answer matters and the problem has several steps, such as a sum or a schedule. For a quick question, the instant answer is usually enough. This habit is our tip, drawn from the result: the exam did not test it.\n\n'
                'One caveat: apps change their menus often, so treat these as starting points.\n\n'
                'Sources: OpenAI Help Center, Choosing a model in ChatGPT, checked 22 December 2026: https://help.openai.com/en/articles/11909943-gpt-5-in-chatgpt. Claude Help Center, checked 22 December 2026: https://support.claude.com/en/articles/10574485-using-extended-thinking'
            ),
        },
    ],
}
