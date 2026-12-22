BLOG = "https://blog.google/technology/ai/google-synthid-ai-content-detector/"
DEEPMIND = "https://deepmind.google/discover/blog/watermarking-ai-generated-text-and-video-with-synthid/"

CHAPTER = {
    "meta": {
        "id": "ai_watermarks",
        "order": 29,
        "title": "No AI mark found? That proves nothing",
        "videoId": "229-synthIdMissingB-EN",
        "videoURL": None,
        "durationSeconds": 39,
        "summary": "You run a text through an AI checker and it finds no hidden mark. That does not mean a person wrote it. Google hides an invisible mark in text from its own AI tools, and its checker looks only for that mark. A text with no mark could be from a person or another AI.",
    },
    "core": [
        ("A checker finds no hidden AI mark in a text. What can you say about who wrote it?",
         "Nothing: it could be a person, or it could be another AI.",
         "Absence of a clue", BLOG),
        ("What does Google hide in text its AI writes?",
         "An invisible watermark, called SynthID.",
         "A mark you cannot see", BLOG),
        ("What should you conclude when a checker finds no mark?",
         "Nothing: no mark found proves nothing about who wrote the text.",
         "A blank result", BLOG),
        ("What does Google's checker look for?",
         "That one mark, in text made with Google's AI tools.",
         "A single signature", BLOG),
        ("What about text from another company's AI?",
         "It may come up clean, because it may carry no mark at all.",
         "A different brand", BLOG),
        ("What happens to the mark if Google's text is heavily rewritten or translated?",
         "It gets much harder to find: detection confidence can be greatly reduced.",
         "Edits blur the trace", DEEPMIND),
    ],
    "deeper": [
        ("What does Google's detector portal scan?",
         "Text created using Google's AI tools.",
         "A narrow remit", BLOG),
        ("How does Google DeepMind describe the effect of rewriting on detection?",
         "Confidence can be greatly reduced when text is thoroughly rewritten or translated.",
         "Words that change hands", DEEPMIND),
        ("When did Google announce its detector portal?",
         "In May 2025.",
         "Spring announcement", BLOG),
        ("What kind of content did Google's watermarking cover, according to its May 2024 notes?",
         "AI-generated text and video.",
         "More than words", DEEPMIND),
        ("What does a missing watermark tell you about the text?",
         "Nothing about who wrote it.",
         "Silence is not an answer", DEEPMIND),
    ],
    "notes": [
        {
            "name": "Why no mark proves nothing",
            "link": BLOG,
            "cards": ["c0", "c1", "c2", "c3", "c4", "d0", "d2", "d4"],
            "text": (
                "You run a text through an AI checker and it reports no hidden mark. So a person wrote it, right? Not so fast.\n\n"
                "Google puts an invisible watermark, called SynthID, in text that its own AI tools write. Its checker is built "
                "to look for that one mark, and the detector portal it announced in May for early testers scans text that was created using Google's AI "
                "tools. Google itself says SynthID is not a silver bullet. "
                "Text written by another company's AI may carry no mark at all, so it can come up clean.\n\n"
                "The result you get from such a checker is therefore one-sided. A mark found points to a text from "
                "Google's AI tools. No mark found proves nothing, because it fits a text written by a person, a text "
                "written by another AI, and a Google text whose mark was lost.\n\n"
                "Treat a clean result as an unanswered question, not an answer. It is the same logic as a smoke alarm that stays "
                "silent: it tells you it did not detect smoke, not that the building is safe.\n\n"
                "Sources: Google, SynthID Detector, a portal to help identify AI-generated content, 20 May 2025: "
                "https://blog.google/technology/ai/google-synthid-ai-content-detector/"
            ),
        },
        {
            "name": "Rewriting and translation",
            "link": DEEPMIND,
            "cards": ["c5", "d1", "d3", "d4"],
            "text": (
                "Even where a mark exists, it can fade, and that is a second reason a clean result proves nothing. A watermark in text lives in the wording itself, so changing the "
                "wording can disturb it.\n\n"
                "Google DeepMind's notes on SynthID say that detection confidence can be greatly reduced when text is "
                "thoroughly rewritten or translated into another language. In plain words: if someone rewrites a Google "
                "text heavily, or runs it through a translation, the mark gets much harder to find.\n\n"
                "The same notes cover watermarking for AI-generated text and video. The tool is meant to help people "
                "recognise content from Google's own systems, not to settle the question of who wrote any text on the "
                "internet.\n\n"
                "So the conclusion has two parts. Finding a mark is informative, because it tells you where a text came from. Not finding one proves nothing about whether "
                "a person, another AI or a rewritten Google text is behind the words.\n\n"
                "Sources: Google DeepMind, Watermarking AI-generated text and video with SynthID, 14 May 2024: "
                "https://deepmind.google/discover/blog/watermarking-ai-generated-text-and-video-with-synthid/"
            ),
        },
    ],
}
