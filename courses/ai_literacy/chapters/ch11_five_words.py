KOJIMA = "https://arxiv.org/abs/2205.11916"
KOJIMAPDF = "https://arxiv.org/pdf/2205.11916"

CHAPTER = {
    "meta": {
        "id": "five_words",
        "order": 10,
        "title": "Five words that improved its math",
        "videoId": "211-stepByStep-EN",
        "videoURL": None,
        "durationSeconds": 41,
        "summary": "How you ask changes what you get. In 2022, adding \"Let's think step by step\" raised InstructGPT (text-davinci-002) from 17.7% to 78.7% on the MultiArith word problems. Asking for steps often helps on multi-step problems, but it doesn't make the reasoning reliable.",
    },
    "core": [
        ("16 balls, half are golf balls, half of those are blue. Asked straight, a model said 8. What did \"Let's think step by step\" make it answer?",
         "It worked it out: 8 golf balls, so 4 blue, the right answer.",
         "Halve it, then halve again", KOJIMAPDF),
        ("Why can asking for steps help a model that writes one token at a time?",
         "Each written step becomes text the next prediction can build on.",
         "Think of a staircase", KOJIMAPDF),
        ("You need help with a multi-step problem. How can you phrase the request?",
         "Give the context and ask it to work through the problem step by step.",
         "Think of briefing a tutor", KOJIMA),
        ("Which five words made an AI much better at math word problems?",
         "\"Let's think step by step.\"",
         "Think of a math teacher's request", KOJIMA),
        ("How much did \"Let's think step by step\" help on simple math word problems?",
         "Accuracy rose from under one in five to nearly four in five.",
         "Compare before and after", KOJIMA),
        ("A chatbot shows neat steps that lead to an answer. What should you still do?",
         "Check the steps as well as the answer: a tidy chain can hide a wrong step.",
         "Think of a forged receipt", KOJIMAPDF),
        ("What does the step-by-step study show about how you ask?",
         "How you ask changes what you get: one sentence changed the same model's answers.",
         "Think of asking directions", KOJIMA),
    ],
    "deeper": [
        ("On the harder GSM8K grade-school problems, what did the same phrase do?",
         "Raised accuracy from 10.4% to 40.7%.",
         "Grade-school, but harder", KOJIMA),
        ("What is \"zero-shot chain of thought\"?",
         "Asking a model to reason in steps without giving it any worked examples.",
         "Read the name closely", KOJIMA),
        ("What is \"few-shot chain of thought\"?",
         "Showing the model a few worked examples with steps before asking the question.",
         "The older approach", KOJIMA),
        ("How did the five-word phrase compare with giving carefully crafted worked examples?",
         "It scored lower than crafted examples, but far above asking the plain question.",
         "Think of a ranking", KOJIMAPDF),
        ("In the study, how was the final answer pulled out after the model wrote its reasoning?",
         "With a second prompt, such as \"Therefore, the answer (arabic numerals) is\".",
         "How to get a clean number out", KOJIMAPDF),
        ("Besides OpenAI's model, which model also gained from the phrase?",
         "Google's very large PaLM model.",
         "Think of another big lab", KOJIMA),
    ],
    "notes": [
        {
            "name": "Five words that improved its math",
            "link": KOJIMA,
            "cards": ["c0", "c3", "c4", "c6", "d0", "d1", "d2", "d5"],
            "text": (
                "One sentence in a prompt made an AI about four times better at math word problems: \"Let's think step by "
                "step.\" Take a juggler with 16 balls, where half are golf balls and half of those are blue. Asked straight, "
                "the model answered 8. With the phrase, it reasoned: 8 golf balls, so 4 blue.\n\n"
                "The example comes from a study by researchers at the University of Tokyo and Google Research. With "
                "InstructGPT (text-davinci-002), accuracy on 600 MultiArith word problems rose from 17.7% to 78.7%. On the "
                "harder GSM8K grade-school problems, it rose from 10.4% to 40.7%. They found similar gains with another large "
                "model, Google's 540-billion-parameter PaLM.\n\n"
                "The technique is called zero-shot chain of thought. A chain of thought is a written series of reasoning steps. "
                "An earlier approach, few-shot chain of thought, gave the model a few worked examples with steps before the "
                "question. \"Zero-shot\" means no examples at all: the same single phrase works across many tasks.\n\n"
                "The lesson goes beyond math: how you ask changes what you get. The same model, with the same knowledge, gave "
                "very different answers depending on one sentence in the prompt.\n\n"
                "Sources: Kojima and colleagues (University of Tokyo and Google Research), Large Language Models are "
                "Zero-Shot Reasoners, NeurIPS 2022: https://arxiv.org/abs/2205.11916"
            ),
        },
        {
            "name": "Why steps help, and their limit",
            "link": KOJIMAPDF,
            "cards": ["c0", "c1", "c2", "c5", "d3", "d4"],
            "text": (
                "A chatbot writes one token at a time, each chosen from the text so far. Asked for the answer straight away, it "
                "must predict the final number in one jump. Asked to think step by step, it first writes in-between steps, and "
                "each step becomes text the next prediction can build on.\n\n"
                "The paper's method has two prompts. The first adds \"Let's think step by step\" and lets the model write its "
                "reasoning. The second feeds that reasoning back with a phrase like \"Therefore, the answer (arabic numerals) "
                "is\" to pull out a clean final answer. It still scored below carefully crafted worked examples, but far above "
                "asking the plain question.\n\n"
                "Steps are not proof. A model can write tidy steps with a wrong one in the middle, or reach a right answer by a "
                "wrong path. So read the steps as well as the answer, and run numbers that matter through a calculator.\n\n"
                "Other basics help in the same way, because they give the model better text to predict from: say who the answer "
                "is for, give the context it needs, state the format you want, and ask one thing at a time. Newer chatbots "
                "often reason step by step on their own, but a clear question still gets a better answer.\n\n"
                "Sources: the full paper, with its two-stage prompting method: https://arxiv.org/pdf/2205.11916"
            ),
        },
    ],
}
