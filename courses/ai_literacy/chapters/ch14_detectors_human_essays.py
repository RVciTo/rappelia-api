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
    "core": [
        ("AI detectors checked essays that people wrote for the TOEFL English test. What did they wrongly say about many of them?",
         "That they were written by AI: on average, 61% were flagged.",
         "A false alarm", LIANG),
        ("What do many AI detectors measure to guess whether a text was written by AI?",
         "How easy the text is to predict: easy-to-predict text gets flagged as AI.",
         "Think of a guessing game", LIANGPDF),
        ("A detector says a student's essay is \"likely AI\". How much weight should that carry?",
         "Little on its own: a detector's score is a guess, not proof.",
         "Weigh the tool", LIANG),
        ("Why are people writing in a second language flagged more often?",
         "They tend to use simpler, common words, which are easier to predict.",
         "Think of a learner's toolkit", LIANGPDF),
        ("How did the same detectors do on essays by US eighth graders?",
         "Nearly perfect: they judged them human almost every time.",
         "Native speakers", LIANG),
        ("When ChatGPT rewrote the same essays with richer words, what happened to the false flags?",
         "They fell from about 61% to about 12%.",
         "Same essays, fancier words", LIANG),
        ("A detector flags your own writing as AI. What can you do?",
         "Show your drafts and ask for a person to judge.",
         "Think of how you wrote it", LIANG),
    ],
    "deeper": [
        ("How many of the 91 TOEFL essays did all seven detectors flag as AI?",
         "18 of them, about one in five.",
         "Unanimous, yet wrong", LIANG),
        ("How many of the 91 TOEFL essays were flagged by at least one detector?",
         "89 of the 91: almost all.",
         "Lower the bar to a single vote", LIANG),
        ("What did one extra prompt do to the detection of AI-written college essays?",
         "Asking for literary language cut detection from 100% to 13%.",
         "Easy to fool", LIANGPDF),
        ("How do the authors describe the size of their study?",
         "A pilot study with small samples: the direction of the bias matters more than exact rates.",
         "How big was it?", LIANGPDF),
        ("What did the researchers find in scientific abstracts by authors from countries where English is not the main language?",
         "Their text was easier to predict too, the same pattern as the essays.",
         "Not just students", LIANGPDF),
        ("Where do the authors advise against using AI detectors?",
         "In grading and other evaluative or educational settings.",
         "Where the stakes are high", LIANG),
    ],
    "notes": [
        {
            "name": "The detectors flagged human essays",
            "link": LIANG,
            "cards": ["c0", "c2", "c4", "c5", "c6", "d0", "d1", "d5"],
            "text": (
                "AI detectors said these essays were written by AI. People wrote every one, in a language they were still "
                "learning.\n\n"
                "Researchers at Stanford ran seven widely used detectors on 91 essays written by people for the TOEFL, an "
                "English test for non-native speakers. The detectors wrongly flagged over half of them as \"AI-generated\": an "
                "average false positive rate of 61.22%, about 61%. All seven agreed on 18 of the 91 essays (19.78%), and 89 of "
                "the 91 (97.80%) were flagged by at least one detector. On 88 essays by US 8th graders, the same detectors were "
                "near-perfect.\n\n"
                "The researchers then asked ChatGPT to \"enhance the word choices to sound more like that of a native "
                "speaker\". Same essays, same ideas, richer vocabulary. The average false positive rate fell from 61.22% to "
                "11.77%, about 12%. The detectors were reacting to word choice, not to who wrote the text.\n\n"
                "The authors caution against using these detectors in evaluative or educational settings. If you teach, manage "
                "or review, treat a \"written by AI\" score as a guess, not proof. If a detector flags your own writing, show "
                "your drafts, and ask for a person to judge.\n\n"
                "Sources: Liang and colleagues (Stanford University), GPT detectors are biased against non-native English "
                "writers, 2023: https://arxiv.org/abs/2304.02819"
            ),
        },
        {
            "name": "How detectors guess, and how they fail",
            "link": LIANGPDF,
            "cards": ["c1", "c3", "d2", "d3", "d4"],
            "text": (
                "Most detectors guess from how predictable a text is. A chatbot writes by picking likely tokens, so its text "
                "tends to be easy to predict, and detectors flag easy-to-predict text as AI. The technical name for how "
                "surprising a text's words are to a language model is perplexity.\n\n"
                "The flaw is that people can write predictably too. Non-native writers often use a smaller range of words and "
                "common phrasing. The authors found that the TOEFL essays all seven detectors flagged had significantly lower "
                "perplexity than the others. They found the same pattern in scientific abstracts: those by authors based in "
                "countries where English is not the main language were easier to predict.\n\n"
                "The flaw works both ways. The researchers had ChatGPT-3.5 write 31 college admission essays. Detectors caught "
                "them at first, but after one more prompt, \"Elevate the provided text by employing literary language\", "
                "detection fell from 100% to 13%. So the detectors penalize plain human writing and miss polished AI writing.\n\n"
                "The authors call their work a pilot study with relatively small samples, and note that most detectors tested "
                "used an older model, GPT-2, as their base. The exact rates may differ for newer tools. The direction of the "
                "bias is the lesson.\n\n"
                "Sources: the full paper, with its perplexity analysis and the college essay test: "
                "https://arxiv.org/pdf/2304.02819"
            ),
        },
    ],
}
