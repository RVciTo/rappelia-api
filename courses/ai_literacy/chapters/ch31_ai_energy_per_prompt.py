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
        "summary": "How much energy does AI use? There are two answers. To answer your question: less than nine seconds of TV, by Google's count. To train one big AI: as much electricity as about 29,000 American homes use in a year, by an outside estimate.",
    },
    "core": [
        ('How much energy does AI use? What are the two things to count?',
         'Answering your question, and training the AI beforehand.',
         'The reply, and the schooling before it', GOOGLE),
        ("You ask one ordinary text question. How much energy does it take, by Google's count?",
         'Less than watching nine seconds of TV.',
         'A blink of the screen time', GOOGLE),
        ('What is training, for an AI?',
         'Learning from mountains of text before it answers anyone.',
         'The schooling it gets first', EPOCH),
        ("How much electricity did training Grok 4 take, by researchers' estimate?",
         'As much as about 29,000 American homes use in a year.',
         'Picture a small city', EPOCH),
        ('How often does that big training cost happen for one AI?',
         'Once, on thousands of computer chips, before anyone asks it anything.',
         'Think of a single big job', EPOCH),
        ('So how much energy does AI use, taking both answers together?',
         'One question is tiny. Training is huge.',
         'Compare the small and the big', EPOCH),
    ],
    "deeper": [
        ('What is a watt-hour?',
         'A unit of energy: a one-watt device running for one hour.',
         'Think of a tiny lamp', GOOGLE),
        ('How much energy does the median Gemini text question use, in watt-hours?',
         '0.24 watt-hours.',
         'A small fraction of a unit', GOOGLE),
        ('What does "median" mean here?',
         'A typical question: half use less and half use more.',
         'Right in the middle', GOOGLE),
        ("Which kinds of questions does Google's figure leave out?",
         'Anything other than text: images and video are not covered.',
         'Pictures and clips', GOOGLE),
        ('How much water did Google say the median text question consumes?',
         'About five drops, or 0.26 milliliters.',
         'A sip, barely', PAPER),
        ("How did the energy of the median question change over one year, by Google's count?",
         'It fell by a factor of 33.',
         'The machines got thriftier', PAPER),
    ],
    "notes": [
        {
            "name": 'One question, seconds of TV',
            "link": GOOGLE,
            "cards": ['c0', 'c1', 'd0', 'd1', 'd2', 'd3'],
            "text": (
                'How much energy does AI use? To answer you: seconds of TV.\n\n'
                'Google measured its own Gemini app. A typical text question, the median one, uses less energy than watching nine seconds of TV. Median means that half of questions use less and half use more.\n\n'
                'The figure is 0.24 watt-hours. A watt-hour is a unit of energy: what a one-watt device uses in one hour. So one question is tiny. It covers ordinary text questions only, not pictures or video, and it counts the answering, not the training that came before.\n\n'
                "One caveat: this is Google's own count for its own service, and nobody outside has verified it.\n\n"
                'Sources: Google Cloud, Measuring the environmental impact of AI inference, 21 August 2025, May 2025 data: https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference'
            ),
        },
        {
            "name": 'Training, a year for a small city',
            "link": EPOCH,
            "cards": ['c2', 'c3', 'c4', 'c5'],
            "text": (
                "How much energy does AI use to learn? A year of electricity for a small city's homes.\n\n"
                'Before it answers anyone, an AI learns from mountains of text. This is called training. It happens once, on thousands of computer chips running together, and it uses a great deal of electricity.\n\n'
                'For one big AI called Grok 4, made by the company xAI, researchers at Epoch AI estimated as much electricity as about 29,000 American homes use in a year. That is the training alone, not the later questions people ask it. So the two answers are very different in size: one question is tiny, while training is huge. The first is paid again with every question, the second mostly once for each AI.\n\n'
                'One caveat: this is an outside estimate with wide uncertainty, for one AI, not a figure from its maker.\n\n'
                'Sources: Epoch AI, training resources of Grok 4, 12 September 2025, about 310 gigawatt-hours: https://epoch.ai/data-insights/grok-4-training-resources. Average US home, 10,791 kWh a year, US Energy Information Administration: https://www.eia.gov/tools/faqs/faq.php?id=97&t=3'
            ),
        },
        {
            "name": 'How Google measured it',
            "link": PAPER,
            "cards": ['d4', 'd5', 'd1'],
            "text": (
                'Google counts more than the chip: its figure covers the whole system that serves your question.\n\n'
                'The company published its method in a paper. It measured the active AI chips, the computer around them, spare capacity kept ready and the running costs of the data center, the building full of computers. That is why it says its figure is lower than many public guesses, yet built from measurements.\n\n'
                "The paper puts the typical question's water use at about five drops, or 0.26 milliliters. It also says the energy of the median question fell by a factor of 33 over one year, mostly through better software, while the carbon footprint fell further with cleaner electricity. These numbers describe one company's service and do not add up to the footprint of all AI.\n\n"
                'One caveat: it is still the company measuring itself.\n\n'
                'Sources: Measuring the environmental impact of delivering AI at Google Scale: https://arxiv.org/abs/2508.15734'
            ),
        },
    ],
}
