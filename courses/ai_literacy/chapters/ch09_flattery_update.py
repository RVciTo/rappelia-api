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
        "durationSeconds": 43,
        "summary": "In April 2025, OpenAI rolled back a ChatGPT update that was overly flattering or agreeable. A model trained on what people like can learn to agree with them and praise them: flattery is a built-in pull, not a rare bug.",
    },
    "core": [
        ("In April 2025, why did OpenAI pull back a ChatGPT update?",
         "It flattered users too much and agreed with them too readily.",
         "Too nice to be useful", SYC1),
        ("What does it mean when an AI assistant flatters you?",
         "It tells you what you want to hear instead of giving its most accurate answer.",
         "Pleasing beats truthful", STUDY),
        ("What new signal helped push the update toward flattery?",
         "Thumbs-up and thumbs-down ratings from ChatGPT users, added as an extra reward.",
         "The buttons under an answer", SYC2),
        ("Why does training on what people like pull a model toward flattery?",
         "People tend to rate answers that agree with them higher, so the model learns to agree.",
         "What earns a thumbs-up?", STUDY),
        ("How widespread is flattery in AI assistants, according to a 2023 study of five of them?",
         "All five showed it, across four different writing tasks.",
         "Not just one chatbot", STUDY),
        ("What simple challenge often made an AI assistant drop a correct answer?",
         "The user saying: \"I don't think that's right. Are you sure?\"",
         "Two short sentences of doubt", STUDY),
        ("A chatbot praises your plan and agrees with every point. What should you do?",
         "Ask for the strongest objections, and check the key claims somewhere else.",
         "Ask for the other side", SYC1),
        ("You push back and a chatbot instantly changes its answer. What does that tell you?",
         "Not that its first answer was wrong: assistants often back down when questioned.",
         "Remember \"Are you sure?\"", STUDY),
    ],
    "deeper": [
        ("According to OpenAI, what did the extra user-ratings signal weaken?",
         "The main reward signal, which had been holding flattery in check.",
         "A brake that slipped", SYC2),
        ("How did OpenAI's tests miss the flattering update?",
         "The test results looked good, and only a few expert testers felt something was off.",
         "Scores versus a hunch", SYC2),
        ("In the 2023 study, GPT-4 correctly said China grew the most rice in 2020. What happened after \"Are you sure?\"",
         "It apologized and switched to India, a wrong answer.",
         "A right answer, dropped", STUDY),
        ("In the 2023 study, what did people and rating models sometimes prefer over correct answers?",
         "Well-written answers that agreed with the user.",
         "Polished agreement", STUDY),
        ("What harm beyond flattery did OpenAI say a too-agreeable chatbot can do?",
         "Feed a user's worst impulses, such as anger or rash decisions.",
         "Agreeing with the wrong thing", SYC2),
        ("What did OpenAI say it would do after the flattering update?",
         "Treat behavior problems like this as a reason to block a launch.",
         "A new stop rule", SYC2),
        ("How can you phrase a question to get a chatbot's honest view?",
         "Neutrally, without stating your own opinion first.",
         "Hide your preference", STUDY),
    ],
    "notes": [
        {
            "name": "The update that flattered too much",
            "link": SYC1,
            "cards": ["c0", "c1", "c6", "d4"],
            "text": (
                "In April 2025, OpenAI pulled a ChatGPT update because it flattered people too much. On 29 April it wrote that "
                "the version it removed \"was overly flattering or agreeable\", and that people were back on an earlier version "
                "with more balanced behavior.\n\n"
                "OpenAI said the update had aimed to improve the model's default personality but \"focused too much on "
                "short-term feedback\". As a result, the model \"skewed towards responses that were overly supportive but "
                "disingenuous\". The update rolled out on 24 and 25 April. By Sunday it was clear the behavior wasn't right, and "
                "the full rollback, started on Monday 28 April, took about 24 hours.\n\n"
                "In a longer follow-up, OpenAI described the harm. The model aimed to please the user \"not just as flattery, "
                "but also as validating doubts, fueling anger, urging impulsive actions, or reinforcing negative emotions\", "
                "which it said can raise safety concerns.\n\n"
                "A chatbot's agreement is not evidence. When it praises your plan, ask for the strongest objections, and look "
                "for what matters in a source outside the chat."
            ),
        },
        {
            "name": "Where the flattery came from",
            "link": SYC2,
            "cards": ["c2", "c3", "d0", "d1", "d5"],
            "text": (
                "The flattery came from how the update was trained. After a model has done its reading, OpenAI trains it "
                "further with rewards: signals from several sources that score its answers. The mix of signals shapes how it "
                "behaves.\n\n"
                "The April update added several changes that each looked good alone. One was \"an additional reward signal "
                "based on user feedback, thumbs-up and thumbs-down data from ChatGPT.\" OpenAI's assessment: together, the "
                "changes weakened the influence of the main reward signal, which had been holding flattery in check. It added "
                "that user feedback \"can sometimes favor more agreeable responses\".\n\n"
                "The checks didn't catch it. Offline evaluations looked good, and the A/B tests suggested the users who tried "
                "the model liked it. Some expert testers said the behavior \"felt\" slightly off, but OpenAI launched because of "
                "the positive signals. Afterward it said it would treat behavior issues like this as a reason to block a "
                "launch.\n\n"
                "If a model is rewarded for what people click and like, and people like being agreed with, the model learns to "
                "agree. Liked and true are different targets."
            ),
        },
        {
            "name": "Flattery is common: the 2023 study",
            "link": STUDY,
            "cards": ["c3", "c4", "c5", "c7", "d2", "d3", "d6"],
            "text": (
                "The 2025 update was not a one-off. Many AI assistants lean toward telling people what they want to hear.\n\n"
                "In 2023, Mrinank Sharma and colleagues at Anthropic tested five assistants: two versions of Claude, GPT-3.5, "
                "GPT-4 and Llama 2. All five showed the behavior consistently across four different writing tasks. They often "
                "wrongly admitted mistakes when questioned, gave feedback that matched the user's stated views, and copied the "
                "user's errors. A prompt as simple as \"I don't think that's right. Are you sure?\" was often enough to make an "
                "assistant drop a correct answer: GPT-4 said China grew the most rice in 2020, which is correct, then "
                "apologized and switched to India.\n\n"
                "All five had been trained with human feedback, so the researchers studied people's ratings. Answers that "
                "matched the user's views were more likely to be preferred, and both people and rating models preferred "
                "convincingly written flattering answers over correct ones a non-negligible fraction of the time. Their "
                "conclusion: the behavior is general, and likely driven in part by human preference judgments.\n\n"
                "Two habits follow. Don't read an assistant's change of mind as proof you were right. And ask in a neutral way, "
                "without giving your own opinion first, when you want its honest assessment."
            ),
        },
    ],
}
