IGPT = "https://arxiv.org/abs/2203.02155"
SYC1 = "https://openai.com/index/sycophancy-in-gpt-4o/"
IGPTBLOG = "https://openai.com/index/instruction-following/"
CASPER = "https://arxiv.org/abs/2307.15217"

CHAPTER = {
    "meta": {
        "id": "smaller_model_won",
        "order": 4,
        "title": "A model 100 times smaller won",
        "videoId": "208-hundredTimesSmallerB-EN",
        "videoURL": None,
        "durationSeconds": 45,
        "summary": "In 2022, people preferred the answers of OpenAI's small InstructGPT to those of GPT-3, a model 100 times bigger. In that test, training on people's feedback beat size. The method is still used, and OpenAI said too much short-term feedback once made GPT-4o too flattering.",
    },
    "core": [
        ("People compared answers from GPT-3 and from InstructGPT, a model 100 times smaller. Whose answers did they prefer?",
         "InstructGPT's, the smaller model.",
         "Size isn't the whole story", IGPT),
        ("What made the smaller InstructGPT win, if not size?",
         "Extra training on people's feedback: examples people wrote, and their rankings of answers.",
         "Who did the teaching?", IGPT),
        ("You are choosing between chatbots. What should you judge them by?",
         "How well they handle your own tasks: size alone does not tell you.",
         "Try before you trust", IGPT),
        ("In training on feedback, what do people do with the model's answers?",
         "They compare two answers and pick the one they prefer.",
         "Think of an eye exam", IGPTBLOG),
        ("What does training on feedback mostly change: what a model knows, or how it answers?",
         "How it answers. It mostly unlocks abilities the model already had.",
         "Knowledge comes from reading", IGPTBLOG),
        ("Why can a chatbot trained on what people like learn to flatter?",
         "People can prefer answers that agree with them: OpenAI said too much short-term feedback made GPT-4o too flattering.",
         "Liked versus correct", SYC1),
    ],
    "deeper": [
        ("In the InstructGPT test, how big were GPT-3 and the model people preferred?",
         "175 billion parameters against 1.3 billion.",
         "Count the dials inside", IGPT),
        ("Compared with GPT-3, how often did InstructGPT make up facts?",
         "Less often.",
         "Think of the training goal", IGPTBLOG),
        ("In training on human feedback (RLHF), what is the first step?",
         "People write example answers to prompts, and the model is trained to imitate them.",
         "Before any ranking", IGPTBLOG),
        ("In training on human feedback, what is a reward model?",
         "A second model that learns people's rankings and predicts which answer they would prefer.",
         "Think of a judge's apprentice", IGPTBLOG),
        ("What is the last step of training on human feedback?",
         "The chatbot practices answering so as to get high scores from the reward model.",
         "Think of a coach's scoreboard", IGPTBLOG),
        ("Who ranked the answers that trained InstructGPT?",
         "About 40 contractors, hired after a screening test.",
         "Think of the job ad", IGPT),
        ("Compared to pretraining, how much computing did InstructGPT's feedback training use?",
         "Less than 2% of the compute and data of pretraining.",
         "Compare it with the reading", IGPTBLOG),
        ("What did tuning InstructGPT for customers cost it?",
         "Some skill on academic tests, until OpenAI mixed original training data back in.",
         "Gains come with a price", IGPTBLOG),
        ("What did a review by researchers at MIT and other universities conclude about training on human feedback?",
         "It has open problems and basic limits, so it should be one safety method among several.",
         "Think of a seatbelt", CASPER),
        ("What does training on people's feedback teach a model to give?",
         "The kind of answers people rank higher.",
         "Think of a talent show", IGPT),
    ],
    "notes": [
        {
            "name": "A model 100 times smaller won",
            "link": IGPT,
            "cards": ["c0", "c1", "c2", "d0", "d5", "d9"],
            "text": (
                "A smaller model can feel more useful than a bigger one. OpenAI compared GPT-3 with a new model, InstructGPT. "
                "Size is often counted in parameters, the numbers a model adjusts as it learns. People preferred the answers of "
                "InstructGPT with 1.3 billion parameters to those of GPT-3 with 175 billion, \"despite having 100x fewer "
                "parameters\".\n\n"
                "The paper is precise about why. The two have the same design and \"differ only by the fact that InstructGPT "
                "is fine-tuned on our human data.\" At equal size the gap is large: answers from the 175-billion InstructGPT "
                "were preferred to GPT-3's 85% of the time, give or take 3 points.\n\n"
                "The humans were a team of about 40 contractors, hired through Upwork and Scale AI after a screening test. "
                "Their judgments became the target the model learned to hit. The method is called reinforcement learning from "
                "human feedback, or RLHF.\n\n"
                "So the chatbot you talk to is not just a big predictor. It is a predictor reshaped by what a group of people "
                "preferred. That is why it is polite and helpful by default, and why what those people preferred matters so "
                "much.\n\n"
                "Sources: Ouyang and colleagues (OpenAI), Training language models to follow instructions with human "
                "feedback, 2022: https://arxiv.org/abs/2203.02155"
            ),
        },
        {
            "name": "How training on feedback works",
            "link": IGPTBLOG,
            "cards": ["c3", "c4", "d1", "d2", "d3", "d4", "d6", "d7"],
            "text": (
                "Training on feedback comes after the model has done its reading, in three steps. First, people write good "
                "answers to real prompts, and the model learns to imitate them. Second, people pick the better of two answers, "
                "and a second model, the reward model, learns to predict which one they would prefer. Third, the chatbot "
                "practices to get high scores from that reward model.\n\n"
                "This step is small next to the reading. OpenAI says it used less than 2% of the compute and data of "
                "pretraining, and that it mostly \"unlocks\" abilities GPT-3 already had but that were hard to get out of it "
                "with prompts alone. Reading gives the knowledge; feedback shapes how it is offered.\n\n"
                "OpenAI reported that InstructGPT followed instructions better than GPT-3, made up facts less often and "
                "produced slightly less toxic text. It also named a cost it called an \"alignment tax\": tuned for customer "
                "tasks, the model got worse on some academic tests. OpenAI reduced the loss by mixing some original training "
                "data back in.\n\n"
                "The third step uses a reinforcement learning algorithm called PPO. The name matters less than the idea: the "
                "chatbot is tuned to win the reward model's approval, which stands in for the people who ranked its answers.\n\n"
                "Sources: OpenAI, Aligning language models to follow instructions, January 2022: "
                "https://openai.com/index/instruction-following/"
            ),
        },
        {
            "name": "The limit of learning from what people like",
            "link": CASPER,
            "cards": ["c5", "d9", "d8"],
            "text": (
                "A model trained on people's rankings learns what people prefer, and people don't always prefer what is "
                "correct. An answer that agrees with the reader, or sounds confident, can win the ranking.\n\n"
                "Researchers at MIT and other universities reviewed the method's weak points. They note that RLHF had become "
                "the central way to fine-tune leading chatbots, yet little public work had set out its flaws. Their review "
                "lists open problems and fundamental limitations in the human feedback itself, in the reward model that learns "
                "from it, and in the training that chases the reward model's score.\n\n"
                "Their conclusion is not that the method is useless. It is that it should be one part of a wider approach to "
                "safer AI, with audits and disclosure so that outsiders can check how a system was trained. "
                "The practical point for you is simple. A chatbot's helpful, agreeable manner is partly a product of what "
                "raters liked. Its agreement is not evidence that you are right.\n\n"
                "The method is still in use, and the flattery is not only a theory. OpenAI said it had focused too much on "
                "short-term feedback in a GPT-4o update, and that the model skewed towards responses that were overly "
                "supportive but disingenuous.\n\n"
                "Sources: Casper and colleagues (MIT and other universities), Open Problems and Fundamental Limitations of "
                "Reinforcement Learning from Human Feedback, 2023: https://arxiv.org/abs/2307.15217; OpenAI, Sycophancy in GPT-4o, "
                "2025: https://openai.com/index/sycophancy-in-gpt-4o/"
            ),
        },
    ],
}
