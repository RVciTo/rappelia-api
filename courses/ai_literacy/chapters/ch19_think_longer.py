OAI = "https://openai.com/index/learning-to-reason-with-llms/"
HELP = "https://help.openai.com/en/articles/11909943-gpt-5-in-chatgpt"
CLAUDE = "https://support.claude.com/en/articles/10574485-using-extended-thinking"

CHAPTER = {
    "meta": {
        "id": "think_longer",
        "order": 19,
        "title": "Your AI got the sum wrong because it didn't think first",
        "videoId": "219-thinkLongerB-EN",
        "videoURL": None,
        "durationSeconds": 43,
        "summary": "An AI that answers at once can get a tricky sum wrong. On a hard math exam, OpenAI's AI built to think before it answers solved far more problems than one that answers at once. It was OpenAI's own test, on math only: for a hard sum, switch on the thinking option.",
    },
    "core": [
        ("You ask an AI a tricky sum and it answers at once, wrongly. What went missing?",
         "It answered before it worked anything out.",
         "Picture a rushed student", OAI),
        ("What did OpenAI try to fix an instant, wrong answer?",
         "An AI built to think before it answers.",
         "Slow down to speed up", OAI),
        ("What should you do for a hard sum in a chat box?",
         "Look for a choice called Think or Thinking, and pick it.",
         "Near where you type", HELP),
        ("On a hard math exam, what share of problems did OpenAI's AI that answers at once solve?",
         "About 12%, roughly one problem in eight.",
         "A small slice", OAI),
        ("On the same exam, what share did OpenAI's AI built to think first solve?",
         "74% on average, with a single try per problem.",
         "Quite a leap", OAI),
        ("Whose test was this, and what is its limit?",
         "OpenAI's own test of its own models, and only on math.",
         "Picture marking your own homework", OAI),
        ("What kind of exam was it?",
         "The AIME, a math exam designed to challenge the brightest high school students in the US.",
         "A contest for teenagers", OAI),
    ],
    "deeper": [
        ("What does OpenAI say happens as its thinking model spends more time thinking?",
         "Its performance keeps improving as it spends more time.",
         "Patience pays", OAI),
        ("Out of 15 exam problems, how many did each AI solve on average?",
         "The instant-answer AI solved 1.8 and the thinking AI solved 11.1.",
         "Fractions of a problem", OAI),
        ("What does \"a single sample per problem\" mean for the 74% result?",
         "The AI got one attempt at each problem.",
         "No second chances", OAI),
        ("What did the thinking AI score when it made 64 attempts per problem and took the consensus?",
         "83%.",
         "A crowd of answers", OAI),
        ("Where do you find the thinking option in ChatGPT?",
         "On Plus and Pro, open the model picker in the message box. On Free and Go, look for Think.",
         "Start at the box you type in", HELP),
        ("Where do you find it in Claude, and in other apps?",
         "In Claude, open the model menu next to the send button. In other apps, look for Think or Thinking.",
         "Labels vary from place to place", CLAUDE),
    ],
    "notes": [
        {
            "name": "A hard exam, an AI that thinks first",
            "link": OAI,
            "cards": ["c0", "c1", "c3", "c4", "c5", "c6", "d0", "d1", "d2", "d3"],
            "text": (
                "Ask an AI a tricky sum and it may answer in a flash and get it wrong. It did not work anything out: it wrote "
                "the first answer that fit.\n\n"
                "OpenAI tried another way. It built an AI that is trained to think before it answers, called o1, and compared "
                "it with GPT-4o, which answers at once. Both are older models. The test was a hard "
                "math exam, the AIME, which is designed to challenge the brightest high school students in the US. The AI that "
                "answers at once solved about 12% of the problems, on average 1.8 out of 15. The AI built to think first "
                "averaged 74%, or 11.1 out of 15, with a single try per problem. With 64 tries per problem and a consensus "
                "between them, it reached 83%.\n\n"
                "OpenAI also reports that its thinking model improves with more time, both while it is trained and while it "
                "answers.\n\n"
                "Keep the limit in view. This is OpenAI testing its own models, on math, where answers can be checked. It does "
                "not show the same gain on every kind of question. The tip to choose a thinking option on a hard sum is advice "
                "drawn from the result, not something the test measured.\n\n"
                "Sources: OpenAI, Learning to reason with LLMs, 12 September 2024: https://openai.com/index/learning-to-reason-with-llms/"
            ),
        },
        {
            "name": "Where to find the thinking option",
            "link": HELP,
            "cards": ["c2", "d4", "d5"],
            "text": (
                "Most chat apps now let you choose how long the AI works before it answers. The choice is not always labelled "
                "the same way, so look for a word like Think or Thinking.\n\n"
                "In ChatGPT, the Plus and Pro plans have a model picker in the message box, with a choice of thinking levels. On "
                "the Free and Go plans, select Think in the message box on the web, or open the plus menu and choose Think "
                "harder on a phone. In Claude, the model menu next to the send button holds the thinking settings. In other "
                "apps, such as Gemini, look for the word Think or Thinking.\n\n"
                "Apps change their menus often, so treat these as starting points rather than fixed steps. If you cannot find "
                "the option, the help pages of the app say where it lives today.\n\n"
                "Use it when the answer matters and the problem has several steps: a sum, a schedule, a comparison with "
                "numbers. For a quick question, the instant answer is usually enough.\n\n"
                "Sources: OpenAI Help Center, Choosing a model in ChatGPT, checked 22 December 2026: "
                "https://help.openai.com/en/articles/11909943-gpt-5-in-chatgpt. Claude Help Center, Change the model, effort, "
                "and thinking settings, checked 22 December 2026: https://support.claude.com/en/articles/10574485-using-extended-thinking"
            ),
        },
    ],
}
