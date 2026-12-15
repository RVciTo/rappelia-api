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
        ("A New York lawyer filed a brief citing court cases that ChatGPT had found. What was wrong with them?",
         "They never existed: ChatGPT had invented all six, quotes included.",
         "Try looking them up", MATA),
        ("Why would a chatbot invent a court case?",
         "On its own, it doesn't look things up: it predicts text shaped like a citation.",
         "Remember how a chatbot writes", HALL),
        ("A chatbot lists three studies for your essay. What should you do before you cite them?",
         "Find each one yourself, open it and confirm it says what's claimed.",
         "Think like a librarian", DOCKET),
        ("The lawyer asked ChatGPT whether one of the cases was real. What did it answer?",
         "That it was real and could be found in legal databases.",
         "It didn't back down", MATA),
        ("A chatbot gives you a source and says it's real. Why isn't that a check?",
         "The tool that may have invented the source is vouching for itself.",
         "Who is checking whom?", MATA),
        ("What is an AI hallucination?",
         "A false statement an AI makes up and presents as fact, like a case that never existed.",
         "Think of a mirage", HALL),
        ("Why did the made-up court cases look real?",
         "They copied the full shape of real citations, quotes included.",
         "A perfect costume", MATA),
        ("What did the made-up cases cost the lawyers?",
         "A $5,000 fine from a federal judge, shared with their firm.",
         "What the court ordered", MATA),
    ],
    "deeper": [
        ("What did the judge say about using AI for legal work in itself?",
         "Nothing is improper about using a reliable AI tool, but lawyers must make sure their filings are accurate.",
         "Whose name is on the brief?", MATA),
        ("What made the court's view of the lawyers worse than a single mistake?",
         "They kept standing by the fake cases after the court questioned whether they existed.",
         "Think of the second chance", MATA),
        ("How did the court find out the cases were fake?",
         "The airline's lawyers could not find most of them, and neither could the court.",
         "Who reads a brief?", MATA),
        ("How did the court describe the legal reasoning in one of the fake opinions?",
         "As gibberish that ends abruptly without a conclusion.",
         "Read the judge's tone", MATA),
        ("Why does grading a model only on accuracy push it to guess?",
         "A guess may score, while \"I don't know\" always scores zero.",
         "Think of a multiple-choice test", HALL),
        ("What fix did OpenAI propose for scoreboards that reward guessing?",
         "Penalize confident wrong answers more than admitting uncertainty.",
         "Think of exam scoring rules", HALL),
        ("Where can anyone read the filings of a US federal court case like this one?",
         "In public court records, for example on the free CourtListener site.",
         "Where would a reporter look?", DOCKET),
    ],
    "notes": [
        {
            "name": "Six cases that never existed: what happened",
            "link": MATA,
            "cards": ["c0", "c3", "c6", "c7", "d0", "d1", "d3"],
            "text": (
                "A New York lawyer filed a brief citing six court cases that did not exist. ChatGPT had made them up, "
                "complete with names, courts, dates and quotes.\n\n"
                "A passenger was suing the airline Avianca, saying a metal serving cart struck his knee on a flight. His "
                "lawyers' brief cited cases against other airlines, such as China Southern, Egyptair, Iran Air, Delta, KLM and "
                "United. One of the lawyers had used ChatGPT. The court records that he asked it whether one case was real, "
                "and that it answered the cases could be found on Westlaw and LexisNexis, two big legal databases. He told "
                "the court: \"I just never thought it could be made up.\"\n\n"
                "A federal judge in Manhattan fined the two lawyers and their firm $5,000, jointly, and ordered them to write "
                "to their client and to each real judge falsely named as the author of a fake opinion.\n\n"
                "Two lines in the order are worth keeping. The judge wrote that there is \"nothing inherently improper\" about "
                "using a reliable AI tool, but that lawyers must ensure their filings are accurate. And he wrote that they "
                "\"continued to stand by\" the fake opinions after the court's orders called their existence into question. "
                "Trusting the tool was the first mistake. Not checking when warned made it far worse.\n\n"
                "Sources: Mata v. Avianca, Inc., opinion and order on sanctions by Judge P. Kevin Castel, US District Court "
                "for the Southern District of New York, 22 June 2023 (the brief was filed on 1 March 2023; the lawyer quoted "
                "is Steven Schwartz): "
                "https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf"
            ),
        },
        {
            "name": "Why a chatbot invents a citation",
            "link": HALL,
            "cards": ["c1", "c5", "d3", "d4", "d5"],
            "text": (
                "On its own, a chatbot doesn't look things up. It predicts text, and a citation has an easy shape to predict: "
                "names, a \"v.\", a court, a year, a quote. It writes what a citation looks like, not one it has found. And a "
                "confident citation sounds more likely than \"I don't know.\"\n\n"
                "The court's reading of one fake opinion shows shape without substance. The order calls its legal analysis "
                "\"gibberish\" and notes that it \"abruptly ends without a conclusion\". Some decisions cited inside it had "
                "real names and citations but did not contain the words quoted from them.\n\n"
                "OpenAI describes the same problem from the maker's side. In a research post, it defines hallucinations as "
                "\"plausible but false statements generated by language models\" and argues that standard training and "
                "testing reward guessing over admitting uncertainty. On a multiple-choice test, a wild guess might score while "
                "a blank always scores zero, so a model graded only on accuracy learns to guess. OpenAI proposes penalizing "
                "confident errors more than uncertainty, and giving partial credit for saying it doesn't know.\n\n"
                "Better scoreboards may reduce made-up answers. They won't remove them soon, so the checking stays on your "
                "side.\n\n"
                "Sources: OpenAI, Why language models hallucinate, September 2025: "
                "https://openai.com/index/why-language-models-hallucinate/; the court's order of 22 June 2023, on the fake "
                "Varghese v. China Southern Airlines opinion: "
                "https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf"
            ),
        },
        {
            "name": "What a real check looks like",
            "link": DOCKET,
            "cards": ["c2", "c4", "d2", "d6"],
            "text": (
                "Asking the chatbot whether its source is real is not a check. The lawyer did that, and it said yes. A tool "
                "that predicts text can predict a reassuring answer as easily as a citation.\n\n"
                "A real check has three steps. First, find the source yourself, where it should live: a court database for a "
                "case, the journal or publisher for a study, the official site for a law or a statistic. Second, open it and "
                "read the part you rely on: the court found that some real decisions cited inside one fake opinion did not "
                "contain the words quoted from them. Third, if you can't find it, don't use it.\n\n"
                "That third step is how the fakes came to light. The airline's lawyers told the court they could not locate "
                "most of the cases cited, and the court could not find them either.\n\n"
                "Court records like these are public. The case's docket on CourtListener, a free site, lists the filings, "
                "including the order on sanctions. The same three steps work for any source a chatbot gives you, for an "
                "essay, a news claim or a work report.\n\n"
                "Sources: CourtListener, docket of Mata v. Avianca, Inc. (US District Court, Southern District of New York): "
                "https://www.courtlistener.com/docket/63107798/mata-v-avianca-inc/"
            ),
        },
    ],
}
