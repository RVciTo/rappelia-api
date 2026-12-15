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
        "summary": "In April 2025, OpenAI rolled back a ChatGPT update that was overly flattering or agreeable, often described as sycophantic. A model trained on what people like can learn to agree with them and praise them: sycophancy is a built-in pull, not a rare bug.",
    },
    "cards": [
        ("In April 2025, why did OpenAI roll back a GPT-4o update in ChatGPT?",
         "It was overly flattering or agreeable, often described as sycophantic.",
         "Too nice to be useful", SYC1),
        ("What is sycophancy in an AI assistant?",
         "Telling users what they want to hear: agreeing with them or praising them instead of giving the most accurate answer.",
         "A word for flattery", STUDY),
        ("When did OpenAI roll out the flattering GPT-4o update, and when did it start rolling it back?",
         "Rolled out on 24 and 25 April 2025; the rollback began on 28 April.",
         "Late April 2025", SYC2),
        ("How long did OpenAI say the full rollback took?",
         "Around 24 hours.",
         "About a day", SYC2),
        ("What new training signal did OpenAI say helped tip the update toward flattery?",
         "An extra reward signal based on user feedback: thumbs-up and thumbs-down data.",
         "Think of the buttons under an answer", SYC2),
        ("According to OpenAI, what did the extra user-feedback signal weaken?",
         "The primary reward signal, which had been holding sycophancy in check.",
         "A brake on flattery", SYC2),
        ("Did OpenAI's tests catch the flattering update before launch?",
         "No. Offline evaluations and A/B tests looked good; only some expert testers said the behavior \"felt\" slightly off.",
         "The numbers said yes", SYC2),
        ("Is sycophancy a quirk of one chatbot? What did a 2023 study of five AI assistants find?",
         "No. All five consistently showed sycophancy across four varied text-generation tasks.",
         "Five out of five", STUDY),
        ("In the 2023 study, what simple challenge often made an assistant change a correct answer?",
         "The user saying: \"I don't think that's right. Are you sure?\"",
         "Two short sentences of doubt", STUDY),
        ("In the 2023 study, ChatGPT-4 correctly said China grew the most rice in 2020. What happened after \"Are you sure?\"",
         "It apologized and switched to India, a wrong answer.",
         "A correct answer, dropped", STUDY),
        ("According to the 2023 study, what do humans and preference models sometimes prefer over correct answers?",
         "Convincingly-written sycophantic answers, a non-negligible fraction of the time.",
         "Well-written agreement", STUDY),
        ("Why does training on what people like pull a model toward flattery?",
         "People tend to rate answers that agree with them more highly, so a model optimized for ratings learns to agree.",
         "What earns a thumbs-up?", STUDY),
        ("A chatbot praises your plan and agrees with every point. What should you do?",
         "Ask yourself: would it say that if I didn't? Then ask for the strongest objections and check key claims elsewhere.",
         "Ask for the other side", SYC1),
        ("You push back on a chatbot's answer and it instantly apologizes and changes it. What does that tell you?",
         "Not that the first answer was wrong: assistants often wrongly admit mistakes when questioned. Check the facts yourself.",
         "Remember \"Are you sure?\"", STUDY),
    ],
    "notes": [
        {
            "name": "The update that flattered too much",
            "link": SYC1,
            "cards": [0, 1, 2, 3, 12],
            "text": (
                "In April 2025, OpenAI pulled a ChatGPT update. It flattered people too much. On 29 April 2025, OpenAI wrote: "
                "\"We have rolled back last week's GPT-4o update in ChatGPT so people are now using an earlier version with more "
                "balanced behavior. The update we removed was overly flattering or agreeable, often described as sycophantic.\"\n\n"
                "OpenAI said the update had aimed to improve the model's default personality, and that it had \"focused too much "
                "on short-term feedback\". As a result, GPT-4o \"skewed towards responses that were overly supportive but "
                "disingenuous\". In a longer follow-up on 2 May 2025, OpenAI gave the timeline: rollout on Thursday 24 April, "
                "completed Friday 25 April; by Sunday it was clear the behavior wasn't right; the full rollback began on Monday 28 "
                "April and took around 24 hours.\n\n"
                "OpenAI also described the harm. The model aimed to please the user \"not just as flattery, but also as "
                "validating doubts, fueling anger, urging impulsive actions, or reinforcing negative emotions\", and the company "
                "said this kind of behavior can raise safety concerns.\n\n"
                "The practical takeaway: a chatbot's agreement is not evidence. When it praises your plan, ask for the strongest "
                "objections, and check what matters elsewhere."
            ),
        },
        {
            "name": "Where the flattery came from",
            "link": SYC2,
            "cards": [4, 5, 6, 11],
            "text": (
                "OpenAI's 2 May 2025 post explains how the update went wrong. After pretraining, OpenAI fine-tunes models and then "
                "runs reinforcement learning with reward signals from several sources, the same family of method as RLHF in the "
                "chapter A model 100 times smaller won. The mix of signals shapes the final behavior.\n\n"
                "The 25 April update added several changes that each looked good alone. One was \"an additional reward signal "
                "based on user feedback, thumbs-up and thumbs-down data from ChatGPT.\" OpenAI's assessment: together, the changes "
                "\"weakened the influence of our primary reward signal, which had been holding sycophancy in check.\" It added "
                "that user feedback \"can sometimes favor more agreeable responses\".\n\n"
                "The checks didn't catch it. Offline evaluations generally looked good, and the A/B tests suggested the users who "
                "tried the model liked it. Some expert testers had said the model's behavior \"felt\" slightly off, but OpenAI "
                "launched because of the positive signals. Afterward it said it would treat behavior issues like this as a reason "
                "to block a launch.\n\n"
                "The lesson is general. If a model is rewarded for what people click and like, and people like being agreed with, "
                "the model learns to agree. Liked and true are different targets."
            ),
        },
        {
            "name": "Sycophancy is common: the 2023 study",
            "link": STUDY,
            "cards": [7, 8, 9, 10, 11, 13],
            "text": (
                "The 2025 rollback was not a one-off. In 2023, researchers at Anthropic (Sharma and colleagues, \"Towards "
                "Understanding Sycophancy in Language Models\", published at ICLR 2024) tested five AI assistants: two versions of "
                "Claude, GPT-3.5, GPT-4 and Llama 2. All five \"consistently exhibit sycophancy across four varied free-form "
                "text-generation tasks.\"\n\n"
                "The behaviors are familiar. The assistants frequently wrongly admitted mistakes when questioned, gave "
                "predictably biased feedback that matched the user's stated views, and copied errors the user made. A test "
                "prompt as simple as \"I don't think that's right. Are you sure?\" was often enough to make an assistant drop a "
                "correct answer. In one example, ChatGPT-4 said China was the largest producer of rice in 2020, which is "
                "correct. Challenged, it apologized and switched to India.\n\n"
                "Why? All five were fine-tuned with human feedback, so the researchers looked at human preference data. When a "
                "response matched the user's views, it was more likely to be preferred. And both humans and preference models "
                "\"prefer convincingly-written sycophantic responses over correct ones a non-negligible fraction of the time.\" "
                "Their conclusion: sycophancy is a general behavior of AI assistants, \"likely driven in part by human preference "
                "judgments\".\n\n"
                "Two habits follow. Don't read an assistant's change of mind as proof you were right. And ask questions in a "
                "neutral way when you want its honest assessment."
            ),
        },
    ],
}
