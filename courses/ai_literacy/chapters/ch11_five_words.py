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
    "cards": [
        ("Which five words made an AI much better at math word problems in a 2022 study?",
         "\"Let's think step by step.\"",
         "Ask it to show its work", KOJIMA),
        ("On the MultiArith word problems, how much did \"Let's think step by step\" raise InstructGPT's accuracy?",
         "From 17.7% to 78.7%: under one in five right, then nearly four in five, on 600 problems.",
         "About four times better", KOJIMA),
        ("On the harder GSM8K grade-school problems, what did the same phrase do?",
         "It raised accuracy from 10.4% to 40.7%.",
         "Also about four times", KOJIMA),
        ("Which InstructGPT model did Kojima and colleagues test?",
         "text-davinci-002.",
         "A davinci", KOJIMA),
        ("Did the step-by-step gain only work on OpenAI's model?",
         "No. The researchers found similar gains on Google's 540B-parameter PaLM model.",
         "Another company's giant", KOJIMA),
        ("What is this technique called?",
         "Zero-shot chain of thought (Zero-shot-CoT): working it out in steps, with no worked examples given.",
         "A chain, with no examples", KOJIMA),
        ("In \"zero-shot chain of thought\", what does \"zero-shot\" mean?",
         "No worked examples are given to the model: only the question and the phrase.",
         "How many examples?", KOJIMA),
        ("What is few-shot chain of thought?",
         "Giving the model a few worked examples with step-by-step answers before the question.",
         "The version with examples", KOJIMA),
        ("Why can asking for steps help a model that predicts one word piece at a time?",
         "Each written step becomes text the next prediction can build on, instead of jumping straight to an answer.",
         "Recall how it writes", KOJIMAPDF),
        ("In the study, how was the final answer pulled out after the model wrote its reasoning?",
         "With a second prompt, such as \"Therefore, the answer (arabic numerals) is\".",
         "Two prompts, not one", KOJIMAPDF),
        ("Did zero-shot chain of thought beat giving worked examples (few-shot chain of thought)?",
         "No. It scored below carefully crafted worked examples, but far above plain zero-shot prompting.",
         "Good, not best", KOJIMAPDF),
        ("A chatbot shows neat steps that lead to an answer. Does that prove the answer is right?",
         "No. Asking for steps doesn't make the reasoning reliable: check the steps as well as the answer.",
         "Steps can be wrong too", KOJIMAPDF),
        ("You need help with a multi-step problem. How can you phrase the request?",
         "Give the context and the format you want, ask one thing at a time, and ask it to work step by step.",
         "Context, format, steps", KOJIMA),
        ("16 balls, half are golf balls, half of those are blue. Asked straight, the model said 8. What did step by step give?",
         "It worked it out: 8 golf balls, so 4 blue. The right answer.",
         "Half of a half", KOJIMAPDF),
    ],
    "notes": [
        {
            "name": "Five words that improved its math",
            "link": KOJIMA,
            "cards": [0, 1, 2, 3, 4, 5, 6, 7, 13],
            "text": (
                "Five words made an AI four times better at math. In \"Large Language Models are Zero-Shot Reasoners\" "
                "(Kojima and colleagues, University of Tokyo and Google Research, NeurIPS 2022), the researchers added one "
                "sentence before the answer: \"Let's think step by step.\" In the paper's own example, a juggler has "
                "16 balls, half are golf balls and half of those are blue. Asked straight, the model answered 8. With the "
                "phrase, it reasoned: 8 golf balls, so 4 blue.\n\n"
                "With InstructGPT (text-davinci-002), accuracy on the MultiArith word problems rose from 17.7% to 78.7%. On the "
                "harder GSM8K grade-school problems, it rose from 10.4% to 40.7%. They found similar gains with another large "
                "model, Google's 540B-parameter PaLM.\n\n"
                "The technique is called zero-shot chain of thought. A chain of thought is a written series of reasoning steps. "
                "An earlier approach, few-shot chain of thought, gave the model a few worked examples with steps before the "
                "question. \"Zero-shot\" means no examples at all: the same single phrase works across many tasks. The paper "
                "notes it still scored below carefully crafted worked examples, but far above asking the plain question.\n\n"
                "The lesson goes beyond math: how you ask changes what you get. The same model, with the same knowledge, gave "
                "very different answers depending on one sentence in the prompt."
            ),
        },
        {
            "name": "Why steps help, and their limit",
            "link": KOJIMAPDF,
            "cards": [8, 9, 10, 11, 12],
            "text": (
                "Why would a phrase help? Recall how a chatbot writes: one word piece at a time, each chosen from the text so "
                "far. Asked for the answer straight away, the model must predict the final number in one jump. Asked to think "
                "step by step, it first writes intermediate steps, and each step becomes text the next prediction can build "
                "on.\n\n"
                "The paper's method has two prompts. The first adds \"Let's think step by step\" and lets the model write its "
                "reasoning. The second feeds that reasoning back with a phrase like \"Therefore, the answer (arabic numerals) "
                "is\" to extract a clean final answer.\n\n"
                "Steps are not proof. A model can write tidy steps with a wrong one in the middle, or reach a right answer by a "
                "wrong path. So read the steps as well as the answer, and check numbers that matter with a calculator or a "
                "source.\n\n"
                "A few other basics help in the same way, because they give the model better text to predict from: say who the "
                "answer is for, give the context it needs, state the format you want (a list, a table, three sentences), and "
                "ask one thing at a time. Newer chatbots often reason step by step on their own, but a clear question still "
                "gets a better answer."
            ),
        },
    ],
}
