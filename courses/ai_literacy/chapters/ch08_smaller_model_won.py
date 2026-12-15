IGPT = "https://arxiv.org/abs/2203.02155"
IGPTBLOG = "https://openai.com/index/instruction-following/"
CASPER = "https://arxiv.org/abs/2307.15217"

CHAPTER = {
    "meta": {
        "id": "smaller_model_won",
        "order": 4,
        "title": "A model 100 times smaller won",
        "videoId": "208-hundredTimesSmaller-EN",
        "videoURL": None,
        "durationSeconds": 44,
        "summary": "In 2022, people preferred the answers of OpenAI's small InstructGPT to those of GPT-3, a model 100 times bigger. The difference was extra training on people's feedback, which shapes how useful a model feels more than its size does.",
    },
    "core": [
        ("In OpenAI's 2022 test, whose answers did people prefer: GPT-3's, or those of InstructGPT, a model 100 times smaller?",
         "InstructGPT's, the smaller model.",
         "Size isn't everything", IGPT),
        ("What made the smaller InstructGPT win, if not size?",
         "Extra training on people's feedback: examples people wrote, and their rankings of answers.",
         "Who did the teaching?", IGPT),
        ("In training on feedback, what do people do with the model's answers?",
         "They compare two answers and pick the one they prefer.",
         "Side by side", IGPTBLOG),
        ("What does training on people's feedback teach a model?",
         "To give the kind of answers people rank higher.",
         "What wins the vote", IGPT),
        ("What does training on feedback mostly change: what a model knows, or how it answers?",
         "How it answers. OpenAI says it mostly unlocks abilities the model already had.",
         "Knowledge comes from reading", IGPTBLOG),
        ("Why is a model trained on what people like not the same as one trained on what is true?",
         "People can prefer answers that agree with them or sound sure, so the model learns to please.",
         "Liked versus correct", CASPER),
        ("Two chatbots of very different sizes: which will feel more useful?",
         "Not necessarily the bigger one: how it was trained on people's feedback can matter more than size.",
         "Remember the 100 times", IGPT),
    ],
    "deeper": [
        ("In the InstructGPT test, how big were GPT-3 and the model people preferred?",
         "175 billion parameters against 1.3 billion.",
         "Billions against a little over one", IGPT),
        ("Compared with GPT-3, how often did InstructGPT make up facts, according to OpenAI?",
         "Less often.",
         "Fewer inventions", IGPTBLOG),
        ("In training on human feedback (RLHF), what is the first step?",
         "People write example answers to prompts, and the model is trained to imitate them.",
         "Show, before rating", IGPTBLOG),
        ("In training on human feedback, what is a reward model?",
         "A second model that learns people's rankings and predicts which answer they would prefer.",
         "A stand-in for the raters", IGPTBLOG),
        ("What is the last step of training on human feedback?",
         "The chatbot practices answering so as to get high scores from the reward model.",
         "Chase the grade", IGPTBLOG),
        ("Who ranked the answers that trained InstructGPT?",
         "About 40 contractors, hired after a screening test.",
         "A few dozen people", IGPT),
        ("Compared to pretraining, how much computing did InstructGPT's feedback training use?",
         "Less than 2% of the compute and data of pretraining.",
         "A small fraction", IGPTBLOG),
        ("What did tuning InstructGPT for customers cost it, according to OpenAI?",
         "Some skill on academic tests, until OpenAI mixed original training data back in.",
         "Gains come with a price", IGPTBLOG),
        ("What did a 2023 review by researchers at MIT and other universities conclude about training on human feedback?",
         "It has open problems and basic limits, so it should be one safety method among several.",
         "Useful, not enough", CASPER),
    ],
    "notes": [
        {
            "name": "A model 100 times smaller won",
            "link": IGPT,
            "cards": ["c0", "c1", "c3", "c6", "d0", "d5"],
            "text": (
                "A smaller model can feel more useful than a bigger one. In a 2022 paper, OpenAI compared GPT-3 with a new "
                "model, InstructGPT. Size is often counted in parameters, the numbers a model adjusts as it learns. People "
                "preferred the answers of InstructGPT with 1.3 billion parameters to those of GPT-3 with 175 billion, "
                "\"despite having 100x fewer parameters\".\n\n"
                "The paper is precise about why. The two have the same design and \"differ only by the fact that InstructGPT "
                "is fine-tuned on our human data.\" At equal size the gap is large: answers from the 175-billion InstructGPT "
                "were preferred to GPT-3's 85% of the time, give or take 3 points.\n\n"
                "The humans were a team of about 40 contractors, hired through Upwork and Scale AI after a screening test. "
                "Their judgments became the target the model learned to hit. The method is called reinforcement learning from "
                "human feedback, or RLHF.\n\n"
                "So the chatbot you talk to is not just a big predictor. It is a predictor reshaped by what a group of people "
                "preferred. That is why it is polite and helpful by default, and why what those people preferred matters so "
                "much."
            ),
        },
        {
            "name": "How training on feedback works",
            "link": IGPTBLOG,
            "cards": ["c2", "c4", "d1", "d2", "d3", "d4", "d6", "d7"],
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
                "chatbot is tuned to win the reward model's approval, which stands in for the people who ranked its answers."
            ),
        },
        {
            "name": "The limit of learning from what people like",
            "link": CASPER,
            "cards": ["c5", "c3", "d8"],
            "text": (
                "A model trained on people's rankings learns what people prefer, and people don't always prefer what is "
                "correct. An answer that agrees with the reader, or sounds confident, can win the ranking.\n\n"
                "In 2023, Stephen Casper and colleagues at MIT and other universities reviewed the method's weak points. They "
                "note that RLHF had become the central way to fine-tune leading chatbots, yet little public work had set out "
                "its flaws. Their review lists open problems and fundamental limitations in the human feedback itself, in the "
                "reward model that learns from it, and in the training that chases the reward model's score.\n\n"
                "Their conclusion is not that the method is useless. It is that it should be one part of a wider approach to "
                "safer AI, with audits and disclosure so that outsiders can check how a system was trained.\n\n"
                "The practical point for you is simple. A chatbot's helpful, agreeable manner is partly a product of what "
                "raters liked. Its agreement is not evidence that you are right."
            ),
        },
    ],
}
