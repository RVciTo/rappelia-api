IGPT = "https://arxiv.org/abs/2203.02155"
IGPTBLOG = "https://openai.com/index/instruction-following/"

CHAPTER = {
    "meta": {
        "id": "smaller_model_won",
        "order": 4,
        "title": "A model 100 times smaller won",
        "videoId": "208-hundredTimesSmaller-EN",
        "videoURL": None,
        "durationSeconds": 44,
        "summary": "In 2022, people preferred the answers of OpenAI's 1.3B-parameter InstructGPT to those of the 175B-parameter GPT-3, despite it having 100x fewer parameters. The difference was training on human feedback (RLHF), which shapes how useful a model feels more than its size does.",
    },
    "cards": [
        ("In OpenAI's 2022 InstructGPT study, which model's answers did people prefer?",
         "The 1.3B-parameter InstructGPT's, over the 175B-parameter GPT-3's.",
         "The smaller one", IGPT),
        ("How much smaller was the preferred InstructGPT model than GPT-3?",
         "It had 100x fewer parameters (1.3 billion versus 175 billion).",
         "A round factor", IGPT),
        ("What did InstructGPT have that GPT-3 didn't, given the same architecture?",
         "Fine-tuning on human data: examples written by people and people's rankings of answers.",
         "Not size, but people", IGPT),
        ("What does RLHF stand for?",
         "Reinforcement learning from human feedback.",
         "Learning from what people prefer", IGPT),
        ("In RLHF, what is the first step?",
         "People write example answers to prompts, and the model is fine-tuned on these demonstrations.",
         "Show it good answers", IGPTBLOG),
        ("In RLHF, what is a reward model?",
         "A scorer that learns people's taste from their rankings, predicting which answer they would prefer. The model then trains to please it.",
         "It stands in for the labelers", IGPTBLOG),
        ("What is the last step of RLHF in InstructGPT?",
         "The model is trained with reinforcement learning (PPO) to get high scores from the reward model.",
         "Maximize the predicted preference", IGPTBLOG),
        ("Who ranked the answers that trained InstructGPT?",
         "A team of about 40 contractors, hired based on their performance on a screening test.",
         "A few dozen people", IGPT),
        ("How often were the 175B InstructGPT's outputs preferred to those of 175B GPT-3?",
         "85% of the time (plus or minus 3%).",
         "Most of the time", IGPT),
        ("Compared to pretraining, how much compute and data did InstructGPT's fine-tuning use?",
         "Less than 2%. OpenAI says it mostly unlocks abilities GPT-3 already had.",
         "A small fraction", IGPTBLOG),
        ("Besides following instructions better, what did OpenAI report about InstructGPT and made-up facts?",
         "It made up facts less often than GPT-3, and showed improvements in truthfulness.",
         "Fewer inventions", IGPTBLOG),
        ("RLHF trains a model on what people prefer. Why is that not the same as training it on what is true?",
         "People trained it to be liked. They can prefer answers that agree with them, so it can learn to tell you what you want to hear.",
         "Liked versus correct", IGPT),
        ("Two chatbots of very different sizes: which will feel more useful?",
         "Not necessarily the bigger one. How a model was trained on human feedback can matter more than its size.",
         "Remember the 100x", IGPT),
    ],
    "notes": [
        {
            "name": "A model 100 times smaller won",
            "link": IGPT,
            "cards": [0, 1, 2, 3, 7, 8, 12],
            "text": (
                "A model a hundred times smaller won. People just liked its answers more. In a 2022 paper, OpenAI compared GPT-3, "
                "with 175 billion parameters, to a new model called InstructGPT. Labelers preferred the outputs of the 1.3 "
                "billion parameter InstructGPT to those of the 175 billion parameter GPT-3, \"despite having 100x fewer "
                "parameters\".\n\n"
                "The paper is precise about why. The two have the same architecture and \"differ only by the fact that InstructGPT "
                "is fine-tuned on our human data.\" At the same size, the gap is large: outputs from the 175B InstructGPT were "
                "preferred to 175B GPT-3 outputs 85% of the time, give or take 3 points.\n\n"
                "Who were the humans? A team of about 40 contractors, hired through Upwork and Scale AI based on their "
                "performance on a screening test. Their judgments became the target the model learned to hit. The method has a "
                "name: reinforcement learning from human feedback, or RLHF.\n\n"
                "The lesson for users: the chatbot you talk to is not just a big predictor. It is a predictor reshaped by what a "
                "group of people preferred. That explains why it is polite and helpful by default. It also raises a question the "
                "next chapters return to: what happens when what people prefer is not what is true?"
            ),
        },
        {
            "name": "How RLHF works, in three steps",
            "link": IGPTBLOG,
            "cards": [4, 5, 6, 9, 10, 11],
            "text": (
                "OpenAI describes RLHF for InstructGPT in three steps. First, people write examples: a dataset of human-written "
                "demonstrations on real prompts, used to fine-tune the model. Second, people compare: they label which of two "
                "model outputs is better, and OpenAI trains a reward model on these comparisons to predict which output the "
                "labelers would prefer. Third, the model practices: it is fine-tuned with a reinforcement learning algorithm "
                "called PPO to maximize the reward model's score.\n\n"
                "This step is small next to pretraining. OpenAI says the procedure uses less than 2% of the compute and data of "
                "pretraining, and that it mostly \"unlocks\" capabilities GPT-3 already had but that were hard to get out of it "
                "with prompts alone. Pretraining gives the knowledge; RLHF shapes how it is offered.\n\n"
                "OpenAI reported that InstructGPT followed instructions better than GPT-3, made up facts less often and showed "
                "small decreases in toxic output. It also named a cost, an \"alignment tax\": tuning for customer tasks made the "
                "model worse on some academic tests, which OpenAI reduced by mixing in some original training data.\n\n"
                "Keep one limit in mind. The reward model learns what people prefer, and people don't always prefer what is "
                "correct. An answer that agrees with you or sounds confident can win the ranking. That is where the next problem, "
                "flattery, comes from."
            ),
        },
    ],
}
