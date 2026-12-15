EYK = "https://arxiv.org/abs/1707.08945"
CVPR = "https://openaccess.thecvf.com/content_cvpr_2018/html/Eykholt_Robust_Physical-World_Attacks_CVPR_2018_paper.html"
GF = "https://arxiv.org/abs/1412.6572"

CHAPTER = {
    "meta": {
        "id": "stop_sign",
        "order": 8,
        "title": "A few stickers on a stop sign",
        "videoId": "204-stopSign-EN",
        "videoURL": None,
        "durationSeconds": 39,
        "summary": "A few black and white stickers made a research road-sign AI read a real stop sign as Speed Limit 45: in 100% of lab photos and 84.8% of video frames from a moving car. The AI had learned fragile patterns of pixels. That's an adversarial example.",
    },
    "core": [
        ("A few black and white stickers on a stop sign fooled a road-sign AI. What did it read the sign as?",
         "Speed Limit 45.",
         "A different road sign", EYK),
        ("Why did a few stickers flip the AI's answer?",
         "It had learned fragile pixel patterns instead of what a sign means, so changing a few pixels flipped it.",
         "It doesn't see like we do", EYK),
        ("A company says its camera AI is 99% accurate. What should you ask next?",
         "How it does when someone tampers with the input on purpose, not just on clean test images.",
         "Accurate on what?", CVPR),
        ("What is an adversarial example?",
         "An input changed on purpose, often only slightly, so that an AI gets it wrong.",
         "Think of an optical illusion", GF),
        ("Why were the stickers made to look like graffiti?",
         "People are used to graffiti on signs, so they ignore it.",
         "Think of street art", EYK),
        ("What kind of AI did the stop sign researchers fool?",
         "A road-sign reader built for research, not one in a car on sale.",
         "Whose lab was it?", EYK),
    ],
    "deeper": [
        ("Filmed from a moving car, in what share of video frames was the stickered sign still misread?",
         "84.8% of the frames.",
         "Out on the road", EYK),
        ("A nearly invisible change made an image AI call a panda what?",
         "A gibbon, with 99.3% confidence.",
         "Another animal", GF),
        ("Why can tiny changes add up to a big error in an image AI?",
         "The networks respond in largely straight-line ways, so many small nudges stack into a large change.",
         "Think of a crowd leaning", GF),
        ("Why did the researchers also test from a moving car, not just with photos?",
         "A trick that works on one perfect photo may fail on the road.",
         "Think of weather and angles", CVPR),
        ("Besides road signs, what did the same researchers fool with a single sticker?",
         "A microwave, which an image AI then labeled a phone.",
         "An everyday object, not a sign", EYK),
        ("Why do researchers publish attacks like the stop sign stickers?",
         "So defenders learn what to test for and can build sturdier vision systems.",
         "Think of a fire drill", CVPR),
        ("What does the stop sign study not show?",
         "That every car on the road can be fooled: the stickers were made for one research reader.",
         "Mind the limits", EYK),
        ("In lab photos, how often did the stickers fool the road-sign AI?",
         "Every time.",
         "Before the road test", EYK),
    ],
    "notes": [
        {
            "name": "The stop sign study",
            "link": EYK,
            "cards": ["c0", "c4", "c5", "d0", "d4", "d6", "d7"],
            "text": (
                "A few black and white stickers made a road-sign AI read a real stop sign as Speed Limit 45. To a person, the "
                "stickers just look like graffiti.\n\n"
                "A research team attacked a road-sign classifier, a program that names the sign in a photo. In the lab, the "
                "stickered sign was read as Speed Limit 45 in 100% of the images. Filmed from a moving vehicle, it was still "
                "misread in 84.8% of the captured frames. In a drive-by with the clean sign, it was read correctly in every "
                "frame.\n\n"
                "The graffiti look was deliberate: the researchers describe graffiti as commonplace vandalism that most people "
                "expect and ignore. They also showed the method beyond signs: an image classifier read a microwave as a phone "
                "after a single sticker was added.\n\n"
                "Two limits keep the claim honest. The AI was a research classifier, not a car on sale. And the stickers were "
                "computed for that classifier. The study shows that a vision model can be fooled this way in the physical "
                "world, not that every car on the road can be.\n\n"
                "Sources: Eykholt and colleagues, Robust Physical-World Attacks on Deep Learning Visual Classification, CVPR "
                "2018: https://arxiv.org/abs/1707.08945"
            ),
        },
        {
            "name": "Adversarial examples: why small changes flip answers",
            "link": GF,
            "cards": ["c1", "c3", "d1", "d2"],
            "text": (
                "The AI wasn't seeing a sign the way we do. It had learned fragile patterns of pixels: change a few, and its "
                "answer flips. An input changed on purpose to cause this is called an adversarial example.\n\n"
                "The term is older than the stop sign study. Earlier researchers described inputs made with small but "
                "deliberately worst-case changes, so that the model gives a wrong answer with high confidence. Their "
                "best-known figure shows a photo of a panda that a network labels \"panda\" with 57.7% confidence. After adding "
                "a carefully computed layer of noise, invisible to a person, the same network says \"gibbon\" with 99.3% "
                "confidence.\n\n"
                "The authors argue the main cause is that these networks behave in largely linear, straight-line ways: many "
                "tiny changes, each too small to notice, add up to a large change in the output. Whatever the exact cause, a "
                "model's answer can rest on details a person would never use.\n\n"
                "That is also why a high test score is not the whole story. The stop sign classifier scored 91% on its normal "
                "test images. Clean test images measure ordinary accuracy, not what happens when someone changes the input on "
                "purpose.\n\n"
                "Sources: Goodfellow, Shlens and Szegedy, Explaining and Harnessing Adversarial Examples, 2014: "
                "https://arxiv.org/abs/1412.6572"
            ),
        },
        {
            "name": "Testing AI against tricks",
            "link": CVPR,
            "cards": ["c2", "d0", "d3", "d5"],
            "text": (
                "An AI that acts on what it sees has to be tested against tricks, not just against clean photos. The stop sign "
                "paper was partly about how to do that. Noting the lack of a standard method, the researchers proposed a "
                "two-stage test for physical attacks.\n\n"
                "Stage one is a lab test: the stickered sign is photographed with the camera at various distances and angles. "
                "Stage two is a field test: they drove a car towards an intersection in uncontrolled conditions, to simulate "
                "what a vehicle's camera sees, and checked every captured frame. An attack that works on one perfect photo may "
                "fail on the road; this one held up in 84.8% of the captured frames.\n\n"
                "The authors state their goal plainly: to inform research on building robust vision models and to raise "
                "awareness of the risks that future physical learning systems might face. Publishing the attack is how "
                "defenders learn what to test for.\n\n"
                "Whenever someone quotes an AI accuracy number, ask: accurate on what? A score on clean test images is one "
                "measure. How the system behaves when inputs are damaged, unusual or deliberately manipulated is another, and "
                "for anything that acts in the physical world, it's the one that matters.\n\n"
                "Sources: the same study in the CVPR 2018 conference proceedings: "
                "https://openaccess.thecvf.com/content_cvpr_2018/html/Eykholt_Robust_Physical-World_Attacks_CVPR_2018_paper.html"
            ),
        },
    ],
}
