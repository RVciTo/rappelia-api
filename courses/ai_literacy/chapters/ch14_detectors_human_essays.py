LIANG = "https://arxiv.org/abs/2304.02819"
LIANGPDF = "https://arxiv.org/pdf/2304.02819"

CHAPTER = {
    "meta": {
        "id": "detectors_human_essays",
        "order": 13,
        "title": "The detectors flagged human essays",
        "videoId": "214-humanEssays-EN",
        "videoURL": None,
        "durationSeconds": 45,
        "summary": "AI-text detectors guess, and their guesses are unfair to some writers. In a 2023 Stanford study, seven popular detectors wrongly flagged, on average, 61.22% of 91 essays by non-native English speakers as AI-generated. A \"written by AI\" score is not proof.",
    },
    "cards": [
        ("In the 2023 Stanford study, who wrote the essays that AI detectors flagged as AI-generated?",
         "Humans: people learning English, writing essays for the TOEFL English exam.",
         "Every one by a person", LIANG),
        ("How many TOEFL essays did the seven detectors read?",
         "91.",
         "Just under a hundred", LIANG),
        ("On average, what share of the human TOEFL essays did the detectors wrongly flag as AI-generated?",
         "61.22%, about 61%.",
         "More than half", LIANG),
        ("How many of the 91 TOEFL essays did all seven detectors flag as AI-written?",
         "18 of the 91 (19.78%).",
         "About one in five", LIANG),
        ("How many of the 91 TOEFL essays were flagged by at least one detector?",
         "89 of the 91 (97.80%).",
         "Almost all", LIANG),
        ("How did the detectors do on 88 essays by US 8th graders?",
         "Near-perfect: they judged them human almost every time. The gap followed the writers' language background.",
         "Native speakers", LIANG),
        ("What do many AI detectors measure to guess whether a text was written by AI?",
         "How easy the text is to predict (perplexity). Detectors flag text that's easy to predict as AI.",
         "Surprise in the words", LIANGPDF),
        ("Why are non-native writers more likely to be flagged by such detectors?",
         "They tend to use simpler, common words, and simpler, common words are easier to predict.",
         "Limited vocabulary", LIANGPDF),
        ("When an AI, ChatGPT, rewrote the TOEFL essays with richer words, what happened to the false flags?",
         "They fell from 61.22% to 11.77%: from about 61% to about 12%.",
         "The same essays, fancier words", LIANG),
        ("What did one extra prompt do to the detection of AI-written college essays in the same study?",
         "Asking ChatGPT to use literary language cut detection from 100% to 13%.",
         "Easy to fool", LIANGPDF),
        ("How do the authors describe the size of their study?",
         "A pilot study with relatively small samples. The direction of the bias matters more than the exact rate.",
         "Small, but telling", LIANGPDF),
        ("A detector says a student's essay is \"likely AI\". Is that proof?",
         "No. A detector's score is a guess, not proof, and it is wrong more often for non-native writers.",
         "A score is not proof", LIANG),
        ("A detector flags your own writing as AI. What can you do?",
         "Show your drafts, and ask for a person to judge.",
         "The video's closing advice", LIANG),
    ],
    "notes": [
        {
            "name": "The detectors flagged human essays",
            "link": LIANG,
            "cards": [0, 1, 2, 3, 4, 5, 8, 11, 12],
            "text": (
                "AI detectors said these essays were written by AI. Humans wrote every one. In \"GPT detectors are biased "
                "against non-native English writers\" (Liang and colleagues, Stanford, 2023), researchers ran seven widely "
                "used detectors on 91 essays written by people for the TOEFL, an English test for non-native speakers.\n\n"
                "The detectors misclassified over half of them as \"AI-generated\": an average false positive rate of 61.22%, about 61%. "
                "All seven agreed on 18 of the 91 essays (19.78%), wrongly calling them AI-written. And 89 of the 91 (97.80%) "
                "were flagged by at least one detector. On 88 essays by US 8th graders, the same detectors were near-perfect: they judged them human almost every time.\n\n"
                "The researchers then asked ChatGPT to \"enhance the word choices to sound more like that of a native "
                "speaker\". Same essays, same ideas, richer vocabulary. The average false positive rate fell from 61.22% to "
                "11.77%, about 12%. The detectors were reacting to word choice, not to who wrote the text.\n\n"
                "The authors caution against using these detectors in evaluative or educational settings. If you teach, "
                "manage or review, treat a \"written by AI\" score as a guess, not proof. If a detector flags your own writing, show your "
                "drafts, and ask for a person to judge."
            ),
        },
        {
            "name": "How detectors guess, and how they fail",
            "link": LIANGPDF,
            "cards": [6, 7, 9, 10],
            "text": (
                "Most of the detectors in the study rely on perplexity: how surprising a text's word choices are to a language "
                "model. A model writes by picking likely word pieces, so its text tends to be predictable, with low perplexity. "
                "A detector flags predictable text as AI.\n\n"
                "The flaw is that people can write predictably too. Non-native writers often use a more limited range of words "
                "and common phrasing. The authors found that the TOEFL essays all seven detectors flagged had significantly "
                "lower perplexity than the others. They also found the same pattern in scientific abstracts: those by authors "
                "based in non-native English-speaking countries had lower perplexity.\n\n"
                "The flaw works both ways. The researchers had ChatGPT-3.5 write 31 college admission essays. Detectors caught "
                "them at first, but after one more prompt, \"Elevate the provided text by employing literary language\", "
                "detection fell from 100% to 13%. So the detectors penalize plain human writing and miss polished AI writing.\n\n"
                "The authors call their work a pilot study with relatively small samples, and note most detectors tested used "
                "GPT-2 as their backbone. The exact rates may differ for newer tools. The direction of the bias is the lesson."
            ),
        },
    ],
}
