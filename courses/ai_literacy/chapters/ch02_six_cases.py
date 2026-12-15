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
    "cards": [
        ("In Mata v. Avianca, how many court cases that never existed did the lawyer cite?",
         "Six.",
         "Count the names on the court's list", MATA),
        ("Which AI tool generated the fake cases in Mata v. Avianca?",
         "ChatGPT. One of the lawyers had used it to find cases for the brief.",
         "A well-known chatbot", MATA),
        ("Name the fake case the lawyer asked ChatGPT about directly.",
         "Varghese v. China Southern Airlines, presented as an 11th Circuit decision from 2019.",
         "The first case on the video's list", MATA),
        ("The lawyer asked ChatGPT, \"Is Varghese a real case?\" What did it answer?",
         "Yes. It said the case was real and could be found in legal databases such as Westlaw and LexisNexis.",
         "It didn't back down", MATA),
        ("Besides case names, what details made the fake citations look real?",
         "Each came with a court, a date and quotes.",
         "What any real citation contains", MATA),
        ("What penalty did the federal judge impose in June 2023?",
         "A $5,000 penalty, owed jointly by the two lawyers and their firm.",
         "Dollars, four digits", MATA),
        ("Besides the penalty, who did the court order the lawyers to write to?",
         "Their client, and each real judge falsely named as the author of a fake opinion.",
         "Who was misled, and who was misnamed?", MATA),
        ("Did the judge in Mata v. Avianca say that using AI for legal work is improper in itself?",
         "No. He wrote there is nothing inherently improper about using a reliable AI tool, but lawyers must ensure their filings are accurate.",
         "Read the order's first paragraph", MATA),
        ("What made the court's view of the lawyers worse than a single mistake?",
         "They continued to stand by the fake opinions after the court's orders called their existence into question.",
         "What they did after being warned", MATA),
        ("Why would a chatbot invent a court case?",
         "On its own it doesn't look things up: it predicts text, and a confident citation sounds more likely than \"I don't know.\"",
         "Recall how a chatbot writes", HALL),
        ("Complete the video's line: \"It writes what a citation looks like, not...\"",
         "...one it has found.",
         "Looks like versus...", HALL),
        ("What is an AI hallucination?",
         "A plausible but false statement a model generates with confidence, like a citation to a case that never existed.",
         "The video's name for invented answers", HALL),
        ("According to OpenAI (2025), why does accuracy-only grading push models to guess?",
         "A guess can score while \"I don't know\" always scores zero, so guessing looks better on the scoreboard than admitting uncertainty.",
         "Think of a multiple-choice test", HALL),
        ("A chatbot gives you a source. You ask it, \"Is this real?\" and it says yes. Is that a check?",
         "No. ChatGPT said yes about a fake case in Mata v. Avianca. Find and open the source yourself.",
         "Who is checking whom?", MATA),
        ("A chatbot lists three studies for your essay. What is the minimum check before you cite them?",
         "Find each one yourself at the publisher or in a database, open it and confirm it says what's claimed.",
         "The video's closing advice", DOCKET),
    ],
    "notes": [
        {
            "name": "Mata v. Avianca: what happened",
            "link": MATA,
            "cards": [0, 1, 2, 3, 4, 5, 6, 7, 8],
            "text": (
                "In 2022, Roberto Mata sued the airline Avianca, saying a metal serving cart struck his knee on a flight to New "
                "York. On 1 March 2023 his lawyers filed a brief that cited court cases that never existed. The video lists six: "
                "Varghese v. China Southern Airlines, Shaboon v. Egyptair, Petersen v. Iran Air, Martinez v. Delta Air Lines, "
                "Estate of Durden v. KLM and Miller v. United Airlines. Each came with a court, a date and quotes.\n\n"
                "One lawyer, Steven Schwartz, had used ChatGPT. The court records that he asked it \"Is Varghese a real case\" "
                "and that ChatGPT answered it had supplied real authorities that could be found on Westlaw and LexisNexis. He "
                "told the court: \"I just never thought it could be made up.\"\n\n"
                "On 22 June 2023, Judge P. Kevin Castel of the federal court in New York (Southern District of New York) imposed "
                "a $5,000 penalty on the two lawyers and their firm, jointly. He also ordered them to send letters to their "
                "client and to each real judge falsely named as the author of a fake opinion.\n\n"
                "Two details in the order are worth remembering. First, the judge wrote that there is \"nothing inherently "
                "improper\" about using a reliable AI tool for assistance; the rules give lawyers a gatekeeping role to ensure "
                "their filings are accurate. Second, he wrote that they submitted the fake opinions and then \"continued to stand "
                "by\" them after judicial orders called their existence into question. Trusting the tool was the first mistake. "
                "Not checking when warned made it far worse."
            ),
        },
        {
            "name": "Why a chatbot invents a citation",
            "link": HALL,
            "cards": [9, 10, 11, 12],
            "text": (
                "Why would an AI invent a court case? The video's answer: on its own, it doesn't look things up. It predicts "
                "text. A citation has a recognizable shape: names, a \"v.\", a court, a year, a quote. The model writes what a "
                "citation looks like, not one it has found. And a confident citation sounds more likely than \"I don't know.\"\n\n"
                "The court's own reading of the fake Varghese opinion shows this shape without substance. The order calls its "
                "legal analysis \"gibberish\" and notes that it \"abruptly ends without a conclusion\". Some decisions cited "
                "inside it had correct names and citations but did not contain the language quoted. Real-looking pieces, "
                "stitched into something that never existed.\n\n"
                "OpenAI describes the same problem. In a 2025 research post, it defines hallucinations as \"plausible but false "
                "statements generated by language models\" and argues that models hallucinate partly because standard training "
                "and evaluation reward guessing over acknowledging uncertainty. Its comparison is a multiple-choice test: a wild "
                "guess might score, a blank always scores zero, so a model graded only on accuracy learns to guess. OpenAI "
                "proposes penalizing confident errors more than uncertainty, and giving partial credit for saying it doesn't "
                "know.\n\n"
                "That's what the video calls a hallucination. The fix on your side doesn't wait for better scoreboards: check "
                "every source it gives you."
            ),
        },
        {
            "name": "Check every source: what a real check looks like",
            "link": DOCKET,
            "cards": [3, 7, 13, 14],
            "text": (
                "Check every source. That's the video's advice, and Mata v. Avianca shows what a real check looks like.\n\n"
                "Asking the chatbot is not a check. Schwartz asked ChatGPT whether Varghese was real, and it said yes. A tool "
                "that predicts text can predict a reassuring answer as easily as a citation. The check has to happen outside "
                "the chat.\n\n"
                "A real check has three steps. First, find the source yourself, in the place it should live: a court database "
                "for a case, the journal or publisher for a study, the official site for a law or a statistic. Second, open it "
                "and read the part you rely on: the court found that some real decisions cited inside the fake Varghese did not "
                "contain the words quoted from them. Third, if you can't find it, don't use it. In Mata v. Avianca, the "
                "airline's lawyers told the court they were unable to locate most of the cases cited, and the court could not "
                "find them either. That's how the fakes came to light.\n\n"
                "Court records like these are public, which makes this kind of check possible for anyone. The docket for Mata v. "
                "Avianca on CourtListener lists the filings in the case, including the 22 June 2023 order on sanctions. The habit "
                "works far beyond law: sources a chatbot gives you for an essay, a news claim or a work report deserve the same "
                "three steps. A lawyer trusted it once."
            ),
        },
    ],
}
