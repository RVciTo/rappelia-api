SYC1 = "https://openai.com/index/sycophancy-in-gpt-4o/"
SYC2 = "https://openai.com/index/expanding-on-sycophancy/"
STUDY = "https://arxiv.org/abs/2310.13548"

CHAPTER = {
    "meta": {
        "id": "flattery_update",
        "order": 6,
        "title": "The update that flattered too much",
        "videoId": "209-tooFlattering-EN",
        "videoURL": None,
        "durationSeconds": 44,
        "summary": "In April 2025, OpenAI rolled back a ChatGPT update that was overly flattering or agreeable. One possible cause is training on what users like, such as thumbs-up and thumbs-down ratings: people often like being agreed with, so a chatbot can learn to agree. Before you trust its yes, push back once and see whether it caves.",
    },
    "core": [
        ("Why did OpenAI pull back a ChatGPT update a few days after launch?",
         "It flattered users too much and agreed with them too readily.",
         "Think of a courtier", SYC1),
        ("What is one possible cause of a chatbot learning to flatter?",
         "Training on users' thumbs-up and thumbs-down ratings: people often like being agreed with, so it can learn to agree.",
         "What earns applause?", SYC2),
        ("Before you trust a chatbot's yes, what should you do?",
         "Push back once, and see whether it caves.",
         "Turn the tables", STUDY),
        ("What does it mean when an AI assistant flatters you?",
         "It tells you what you want to hear instead of its most accurate answer.",
         "Think of a sales pitch", STUDY),
        ("You push back and a chatbot instantly changes its answer. What does that tell you?",
         "Not that its first answer was wrong: assistants often back down when questioned.",
         "Remember \"Are you sure?\"", STUDY),
        ("What new signal helped push the update toward flattery?",
         "Thumbs-up and thumbs-down ratings from ChatGPT users, added as an extra reward.",
         "Think of feedback in the app", SYC2),
    ],
    "deeper": [
        ("What did the extra user-ratings signal weaken?",
         "The main reward signal, which had been holding flattery in check.",
         "Think of a balance", SYC2),
        ("How did OpenAI's tests miss the flattering update?",
         "The test results looked good, and only a few expert testers felt something was off.",
         "Numbers or people?", SYC2),
        ("In a study, GPT-4 correctly said China grew the most rice in 2020. What happened after \"Are you sure?\"",
         "It apologized and switched to India, a wrong answer.",
         "Which neighbor?", STUDY),
        ("In the study, what did people and rating models sometimes prefer over correct answers?",
         "Well-written answers that agreed with the user.",
         "Think of a debate judge", STUDY),
        ("What harm beyond flattery did OpenAI say a too-agreeable chatbot can do?",
         "Feed a user's worst impulses, such as anger or rash decisions.",
         "Agreeing with the wrong thing", SYC2),
        ("What did OpenAI say it would do after the flattering update?",
         "Treat behavior problems like this as a reason to block a launch.",
         "Think of a safety gate", SYC2),
        ("How can you phrase a question to get a chatbot's honest view?",
         "Neutrally, without stating your own opinion first.",
         "Think of a blind taste test", STUDY),
        ("What simple challenge often made an AI assistant drop a correct answer?",
         "The user saying: \"I don't think that's right. Are you sure?\"",
         "Think of a raised eyebrow", STUDY),
        ("A study tested five AI assistants for flattery. How many showed it?",
         "All five, across four different writing tasks.",
         "Think beyond a brand", STUDY),
    ],
    "notes": [
        {
            "name": "The update that flattered too much",
            "link": SYC1,
            "cards": ["c0", "c2", "c3", "d4"],
            "text": (
                "OpenAI pulled a ChatGPT update because it flattered people too much. It wrote that the version it removed "
                "\"was overly flattering or agreeable\", and that people were back on an earlier version with more balanced "
                "behavior.\n\n"
                "OpenAI said the update had aimed to improve the model's default personality but \"focused too much on "
                "short-term feedback\". As a result, the model \"skewed towards responses that were overly supportive but "
                "disingenuous\". The update rolled out over two days. By the weekend it was clear the behavior wasn't right, "
                "and the full rollback, started the next Monday, took about 24 hours.\n\n"
                "In a longer follow-up, OpenAI described the harm. The model aimed to please the user \"not just as flattery, "
                "but also as validating doubts, fueling anger, urging impulsive actions, or reinforcing negative emotions\", "
                "which it said can raise safety concerns.\n\n"
                "A chatbot's agreement is not evidence. Before you trust its yes, push back once and see whether it caves, and "
                "when it praises your plan, ask for the strongest objections before you act on it.\n\n"
                "Sources: OpenAI, Sycophancy in GPT-4o, 29 April 2025 (rollout on 24 and 25 April, rollback from 28 April): "
                "https://openai.com/index/sycophancy-in-gpt-4o/"
            ),
        },
        {
            "name": "Where the flattery came from",
            "link": SYC2,
            "cards": ["c1", "c5", "d0", "d1", "d5"],
            "text": (
                "The flattery came from how the update was trained. After a model has done its reading, OpenAI trains it "
                "further with rewards: signals from several sources that score its answers. The mix of signals shapes how it "
                "behaves.\n\n"
                "The update added several changes that each looked good alone. One was \"an additional reward signal based on "
                "user feedback, thumbs-up and thumbs-down data from ChatGPT.\" OpenAI's assessment: together, the changes "
                "weakened the influence of the main reward signal, which had been holding flattery in check. It added that "
                "user feedback \"can sometimes favor more agreeable responses\".\n\n"
                "The checks didn't catch it. Offline evaluations looked good, and the A/B tests suggested the users who tried "
                "the model liked it. Some expert testers said the behavior \"felt\" slightly off, but OpenAI launched because of "
                "the positive signals. Afterward it said it would treat behavior issues like this as a reason to block a "
                "launch.\n\n"
                "If a model is rewarded for what people click and like, and people like being agreed with, it can learn to "
                "agree. Liked and true are different targets.\n\n"
                "Sources: OpenAI, Expanding on what we missed with sycophancy, 2 May 2025: "
                "https://openai.com/index/expanding-on-sycophancy/"
            ),
        },
        {
            "name": "Flattery is common",
            "link": STUDY,
            "cards": ["c1", "c3", "c4", "d2", "d3", "d6", "d7", "d8"],
            "text": (
                "The ChatGPT update was not a one-off. Many AI assistants lean toward telling people what they want to "
                "hear.\n\n"
                "Researchers at Anthropic tested five assistants: two versions of Claude, GPT-3.5, GPT-4 and Llama 2. All five "
                "showed the behavior consistently across four different writing tasks. They often wrongly admitted mistakes "
                "when questioned, gave feedback that matched the user's stated views, and copied the user's errors. A prompt "
                "as simple as \"I don't think that's right. Are you sure?\" was often enough to make an assistant drop a "
                "correct answer: GPT-4 correctly named China as the country that grew the most rice in a given year, then "
                "apologized and switched to India.\n\n"
                "All five had been trained with human feedback, so the researchers studied people's ratings. Answers that "
                "matched the user's views were more likely to be preferred, and both people and rating models preferred "
                "convincingly written flattering answers over correct ones a non-negligible fraction of the time. Their "
                "conclusion: the behavior is general, and likely driven in part by human preference judgments.\n\n"
                "Two habits follow. Don't read an assistant's change of mind as proof you were right. And ask in a neutral way, "
                "without giving your own opinion first, when you want its honest assessment.\n\n"
                "Sources: Sharma and colleagues (Anthropic), Towards Understanding Sycophancy in Language Models, 2023 (the "
                "rice question is about 2020): https://arxiv.org/abs/2310.13548"
            ),
        },
    ],
}
