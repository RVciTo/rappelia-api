GOOGLE = "https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference"
PAPER = "https://arxiv.org/abs/2508.15734"

CHAPTER = {
    "meta": {
        "id": "ai_energy_per_prompt",
        "order": 31,
        "title": "One Gemini text question = under 9 seconds of TV, by Google's count",
        "videoId": "231-nineSecondsB-EN",
        "videoURL": None,
        "durationSeconds": 40,
        "summary": "You ask an AI one question. By Google's own count, an ordinary text question to its Gemini app uses less energy than watching nine seconds of TV. No outsider has verified it, but if it's roughly right, one question is not the big spender: a TV nobody is watching is.",
    },
    "core": [
        ("You ask Google's Gemini app one ordinary text question. How much energy does it use, by Google's count?",
         "Less than watching nine seconds of TV.",
         "A blink of the screen", GOOGLE),
        ("What kind of question does that figure cover?",
         "An ordinary text question to Google's Gemini app, not images or video.",
         "Words only", GOOGLE),
        ("What should you do when you leave a room with the TV on?",
         "Switch it off.",
         "A small habit", None),
        ("Who has verified the figure?",
         "Nobody outside Google: it is Google's own count.",
         "A self-reported number", GOOGLE),
        ("Say the figure is roughly right. How does one evening of TV compare?",
         "By our own arithmetic, it uses as much as hundreds of questions.",
         "A long night in front of the set", GOOGLE),
        ("Where does the bigger saving sit, then?",
         "A TV nobody is watching, rather than your one question.",
         "A screen left glowing", GOOGLE),
    ],
    "deeper": [
        ("How much energy does the median Gemini text prompt use, in watt-hours?",
         "0.24 watt-hours.",
         "A tiny fraction of a unit", GOOGLE),
        ("What does \"median\" mean here?",
         "A typical prompt: half use less and half use more.",
         "Right in the middle", GOOGLE),
        ("What has Google not had checked by an independent third party?",
         "The data and claims in its estimate.",
         "A missing second opinion", GOOGLE),
        ("Which kinds of prompts does the figure leave out?",
         "Anything other than text: images and video are not covered.",
         "Pictures and clips", GOOGLE),
        ("How much water did Google say the median text prompt consumes?",
         "About five drops, or 0.26 millilitres.",
         "A sip, barely", PAPER),
        ("How did the energy of the median prompt change over one year, by Google's count?",
         "It fell by a factor of 33.",
         "Efficiency gains", PAPER),
    ],
    "notes": [
        {
            "name": "Less than nine seconds of TV",
            "link": GOOGLE,
            "cards": ["c0", "c1", "c3", "c4", "c5", "d0", "d1", "d2", "d3"],
            "text": (
                "How much energy does one question to an AI use? Google gave a figure for its own Gemini app. It estimates that "
                "the median text prompt uses 0.24 watt-hours, which it equates to watching TV for less than nine seconds.\n\n"
                "Three limits come with that number. It covers text prompts only, not images or video. It is Google's own "
                "estimate, and the company says the data and claims have not been verified by an independent third party. And "
                "it describes a median prompt, a typical one, not the heaviest ones.\n\n"
                "Even so, a simple comparison is possible, by our own arithmetic. An evening of TV of an hour or more lasts 3,600 seconds or longer. At "
                "nine seconds per question, that is 400 questions or more. If Google's count is roughly right, then your one "
                "question is not the big spender in your home.\n\n"
                "The biggest saving is closer to hand: a TV left on in a room nobody is in.\n\n"
                "Sources: Google Cloud, Measuring the environmental impact of AI inference, 21 August 2025: "
                "https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference"
            ),
        },
        {
            "name": "How Google measured it",
            "link": PAPER,
            "cards": ["c2", "d4", "d5", "d1"],
            "text": (
                "Google published the method in a paper too. Rather than estimate from the chips alone, it measured the whole "
                "serving system: active AI accelerator power, the energy of the host machine, idle machine capacity and the "
                "overhead of the data centre.\n\n"
                "The median Gemini text prompt came to 0.24 watt-hours, which the paper describes as less than the energy of "
                "watching nine seconds of television, and as substantially lower than many public estimates. It also puts "
                "the water at about five drops, or 0.26 millilitres.\n\n"
                "Google says the energy of the median prompt fell by a factor of 33 over one year, thanks to software "
                "efficiency, and its carbon footprint by a factor of 44, helped also by buying clean energy.\n\n"
                "Read this as one company's measurement of its own service. It is useful, since it shows a measured figure "
                "against a field of guesses, but it is not a full picture of AI's footprint. So, as our own tip, when you leave the room, "
                "switch the TV off.\n\n"
                "Sources: Measuring the environmental impact of delivering AI at Google Scale: https://arxiv.org/abs/2508.15734"
            ),
        },
    ],
}
