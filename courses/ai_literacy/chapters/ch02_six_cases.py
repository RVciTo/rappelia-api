MATA = "https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf"
DOCKET = "https://www.courtlistener.com/docket/63107798/mata-v-avianca-inc/"
HALL = "https://openai.com/index/why-language-models-hallucinate/"

CHAPTER = {
    "meta": {
        "id": "six_cases",
        "order": 5,
        "title": "Six court cases that never existed",
        "videoId": "202-sixCases-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "In 2023 a New York lawyer cited six court cases that ChatGPT had invented, with names, courts, dates and quotes. A federal judge fined the lawyers $5,000. On its own, a chatbot doesn't look things up: it predicts text. That's a hallucination, so check every source.",
    },
    "core": [
        ("In a 2023 New York case, what did a lawyer cite that ChatGPT had made up?",
         "Six court cases that never existed.",
         "Count the fake names", MATA),
        ("Why did the made-up court cases look real?",
         "They copied the full shape of real citations, quotes included.",
         "Every detail in place", MATA),
        ("The lawyer asked ChatGPT whether one of the cases was real. What did it answer?",
         "That it was real and could be found in legal databases.",
         "It didn't back down", MATA),
        ("Why would a chatbot invent a court case?",
         "On its own it doesn't look things up: it predicts text that looks like a citation.",
         "Prediction, not search", HALL),
        ("What is an AI hallucination?",
         "A false statement an AI makes up and presents as fact, like a citation to a case that never existed.",
         "Sounds real, isn't", HALL),
        ("What did the made-up cases cost the lawyers?",
         "A $5,000 fine from a federal judge, shared with their firm.",
         "A penalty in dollars", MATA),
        ("A chatbot gives you a source and says it's real. Why isn't that a check?",
         "The tool that may have invented it is vouching for itself. Find and open the source yourself.",
         "Who is checking whom?", MATA),
        ("A chatbot lists three studies for your essay. What is the minimum check before you cite them?",
         "Find each one yourself, open it and confirm it says what's claimed.",
         "Your eyes on the original", DOCKET),
    ],
    "deeper": [
        ("What did the judge say about using AI for legal work in itself?",
         "Nothing is improper about using a reliable AI tool, but lawyers must make sure their filings are accurate.",
         "The user stays responsible", MATA),
        ("What made the court's view of the lawyers worse than a single mistake?",
         "They kept standing by the fake cases after the court questioned whether they existed.",
         "What they did after being warned", MATA),
        ("How did the court find out the cases were fake?",
         "The airline's lawyers could not find most of them, and neither could the court.",
         "The other side looked", MATA),
        ("How did the court describe the legal reasoning in the fake Varghese opinion?",
         "As gibberish that ends abruptly without a conclusion.",
         "Shape without substance", MATA),
        ("According to OpenAI (2025), why does grading only on accuracy push models to guess?",
         "A guess may score, while \"I don't know\" always scores zero.",
         "Think of a multiple-choice test", HALL),
        ("What fix did OpenAI propose for scoreboards that reward guessing?",
         "Penalize confident wrong answers more than admitting uncertainty.",
         "Make bluffing costly", HALL),
        ("Where can anyone read the filings of a US federal court case like this one?",
         "In public court records, for example on the free CourtListener site.",
         "Anyone can look", DOCKET),
    ],
    "notes": [
        {
            "name": "Mata v. Avianca: what happened",
            "link": MATA,
            "cards": ["c0", "c1", "c2", "c5", "d0", "d1", "d3"],
            "text": (
                "In 2023, a New York lawyer filed a brief citing six court cases that did not exist. ChatGPT had made them up, "
                "complete with names, courts, dates and quotes.\n\n"
                "The case was Mata v. Avianca: Roberto Mata sued the airline, saying a metal serving cart struck his knee on a "
                "flight. On 1 March 2023 his lawyers filed a brief citing Varghese v. China Southern Airlines, Shaboon v. "
                "Egyptair, Petersen v. Iran Air, Martinez v. Delta Air Lines, Estate of Durden v. KLM and Miller v. United "
                "Airlines. One lawyer, Steven Schwartz, had used ChatGPT. The court records that he asked it whether Varghese "
                "was a real case, and that it answered the cases could be found on Westlaw and LexisNexis. He told the court: "
                "\"I just never thought it could be made up.\"\n\n"
                "On 22 June 2023, Judge P. Kevin Castel of the federal court in Manhattan fined the two lawyers and their firm "
                "$5,000, jointly, and ordered them to write to their client and to each real judge falsely named as the author "
                "of a fake opinion.\n\n"
                "Two lines in the order are worth keeping. The judge wrote that there is \"nothing inherently improper\" about "
                "using a reliable AI tool, but that lawyers must ensure their filings are accurate. And he wrote that they "
                "\"continued to stand by\" the fake opinions after the court's orders called their existence into question. "
                "Trusting the tool was the first mistake. Not checking when warned made it far worse."
            ),
        },
        {
            "name": "Why a chatbot invents a citation",
            "link": HALL,
            "cards": ["c3", "c4", "d3", "d4", "d5"],
            "text": (
                "On its own, a chatbot doesn't look things up. It predicts text, and a citation has an easy shape to predict: "
                "names, a \"v.\", a court, a year, a quote. It writes what a citation looks like, not one it has found. And a "
                "confident citation sounds more likely than \"I don't know.\"\n\n"
                "The court's reading of the fake Varghese opinion shows shape without substance. The order calls its legal "
                "analysis \"gibberish\" and notes that it \"abruptly ends without a conclusion\". Some decisions cited inside it "
                "had real names and citations but did not contain the words quoted from them.\n\n"
                "OpenAI describes the same problem from the maker's side. In a 2025 research post, it defines hallucinations "
                "as \"plausible but false statements generated by language models\" and argues that standard training and "
                "testing reward guessing over admitting uncertainty. On a multiple-choice test, a wild guess might score while "
                "a blank always scores zero, so a model graded only on accuracy learns to guess. OpenAI proposes penalizing "
                "confident errors more than uncertainty, and giving partial credit for saying it doesn't know.\n\n"
                "Better scoreboards may reduce made-up answers. They won't remove them soon, so the checking stays on your side."
            ),
        },
        {
            "name": "What a real check looks like",
            "link": DOCKET,
            "cards": ["c6", "c7", "d2", "d6"],
            "text": (
                "Asking the chatbot whether its source is real is not a check. The lawyer did that, and it said yes. A tool "
                "that predicts text can predict a reassuring answer as easily as a citation.\n\n"
                "A real check has three steps. First, find the source yourself, where it should live: a court database for a "
                "case, the journal or publisher for a study, the official site for a law or a statistic. Second, open it and "
                "read the part you rely on: the court found that some real decisions cited inside the fake Varghese opinion "
                "did not contain the words quoted from them. Third, if you can't find it, don't use it.\n\n"
                "That third step is how the fakes came to light. The airline's lawyers told the court they could not locate "
                "most of the cases cited, and the court could not find them either.\n\n"
                "Court records like these are public. The docket for Mata v. Avianca on CourtListener lists the filings, "
                "including the 22 June 2023 order on sanctions. The same three steps work for any source a chatbot gives you, "
                "for an essay, a news claim or a work report."
            ),
        },
    ],
}
