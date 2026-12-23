GOOGLE = "https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference"
PAPER = "https://arxiv.org/abs/2508.15734"

EPOCH = "https://epoch.ai/data-insights/grok-4-training-resources"

CHAPTER = {
    "meta": {
        "id": 'ai_energy_per_prompt',
        "order": 31,
        "title": 'How much energy does AI use? Two answers',
        "videoId": '231-nineSecondsC-EN',
        "videoURL": None,
        "durationSeconds": 45,
        "summary": "How much energy does AI use? There are two answers. One ordinary text question to Google's Gemini uses 0.24 watt-hours, less than nine seconds of TV, by Google's own count. Training xAI's Grok 4 took about 310 gigawatt-hours, about what 29,000 American homes use in a year, by an Epoch AI estimate.",
    },
    "core": [
        ('How much energy does AI use? What are the two things to count?',
         'Answering a question, and training the AI beforehand.',
         'Think of building a car versus driving it', GOOGLE),
        ("You ask one ordinary text question. How much energy does it take, by Google's count?",
         'Less than watching nine seconds of TV.',
         'Compare with television', GOOGLE),
        ('What is training, for an AI?',
         'Learning from mountains of text before it answers anyone.',
         'Like years of school before a job', EPOCH),
        ("How much electricity did training Grok 4 take, by Epoch AI's estimate?",
         'About 310 gigawatt-hours, about what 29,000 American homes use in a year.',
         'Think about household electricity', EPOCH),
        ('How often does that big training cost happen for one AI?',
         'Mostly once, on a huge number of computer chips, before anyone asks it anything.',
         'Think about when training happens', EPOCH),
        ('A headline says that AI uses as much energy as a city. What is the first thing to check?',
         'Energy over what time, and for which use: one question or training a whole AI.',
         'Think about the costs in this lesson', EPOCH),
        ("Someone says Google's figure of 0.24 watt-hours settles the footprint of AI. Which cost does it leave out?",
         "Training: the figure counts only the answering, on one company's service.",
         'Think about what came before', GOOGLE),
    ],
    "deeper": [
        ('What is a watt-hour?',
         'A unit of energy: a one-watt device running for one hour.',
         'Think of a tiny lamp', GOOGLE),
        ('What does "median" mean here?',
         'A typical question: half use less and half use more.',
         'Right in the middle', GOOGLE),
        ("Which kinds of questions does Google's figure leave out?",
         'Anything other than text: images and video are not covered.',
         'Think about types of media', GOOGLE),
        ('How much water did Google say the median text question consumes?',
         'About five drops, or 0.26 milliliters.',
         'A tiny amount of water', PAPER),
        ("How did the energy of the median question change over one year, by Google's count?",
         'It fell by a factor of 33.',
         'Think about the drop over a year', PAPER),
    ],
    "notes": [
        {
            "name": 'One question, seconds of TV',
            "link": GOOGLE,
            "cards": ['c0', 'c1', 'c6', 'd0', 'd1', 'd2'],
            "text": (
                "AI uses energy in two ways: answering a question, and training the AI before anyone asks it anything. By Google's own count, one ordinary text question to its Gemini app uses 0.24 watt-hours, less than nine seconds of TV. By an Epoch AI estimate, training xAI's Grok 4 took about 310 gigawatt-hours, about what 29,000 American homes use in a year.\n\n"
                'Google measured its own Gemini app. A typical text question, the median one, uses less energy than watching nine seconds of TV. Median means that half of questions use less and half use more.\n\n'
                "A watt-hour is a unit of energy: what a one-watt device uses in one hour. So one question is tiny. It covers ordinary text questions only, not pictures or video, and it counts the answering, not the training that came before. So it does not settle the footprint of AI on its own.\n\n"
                "One caveat: this is Google's own count for its own service, and nobody outside has verified it.\n\n"
                'Sources: Google Cloud, Measuring the environmental impact of AI inference, 21 August 2025, May 2025 data: https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference. Training: Epoch AI, training resources of Grok 4, 12 September 2025: https://epoch.ai/data-insights/grok-4-training-resources'
            ),
        },
        {
            "name": 'Training, a year for a small city',
            "link": EPOCH,
            "cards": ['c2', 'c3', 'c4', 'c5'],
            "text": (
                "How much energy does AI use to learn? About a year of electricity for a small city's homes.\n\n"
                'Before it answers anyone, an AI learns from mountains of text. This is called training. It happens mostly once for each AI, on a huge number of computer chips running together, and it uses a great deal of electricity.\n\n'
                'For one big AI called Grok 4, made by the company xAI, Epoch AI estimated about 310 gigawatt-hours, about what 29,000 American homes use in a year. The homes comparison is our own arithmetic, using the US average of 10,791 kilowatt-hours per home a year. That is the training alone, not the later questions people ask it. So when a headline says AI uses as much energy as a city, check energy over what time, and for which use: one question is tiny, while training is huge.\n\n'
                'One caveat: this is an outside estimate with wide uncertainty, for one AI, not a figure from its maker.\n\n'
                'Sources: Epoch AI, training resources of Grok 4, 12 September 2025, about 310 gigawatt-hours: https://epoch.ai/data-insights/grok-4-training-resources. Average US home, 10,791 kWh a year, US Energy Information Administration: https://www.eia.gov/tools/faqs/faq.php?id=97&t=3'
            ),
        },
        {
            "name": 'How Google measured it',
            "link": PAPER,
            "cards": ['d3', 'd4', 'c6'],
            "text": (
                'Google counts more than the chip: its figure covers the whole system that serves a question.\n\n'
                'The company published its method in a paper. It measured the active AI chips, the computer around them, spare capacity kept ready and the running costs of the data center, the building full of computers. That is why it says its figure is lower than many public guesses, yet built from measurements.\n\n'
                "The paper puts the typical question's water use at about five drops, or 0.26 milliliters. It also says the energy of the median question fell by a factor of 33 over one year, mostly through better software, while the carbon footprint fell further with cleaner electricity. These numbers describe one company's service and do not add up to the footprint of all AI.\n\n"
                'One caveat: it is still the company measuring itself.\n\n'
                'Sources: Measuring the environmental impact of delivering AI at Google Scale: https://arxiv.org/abs/2508.15734'
            ),
        },
    ],
}
