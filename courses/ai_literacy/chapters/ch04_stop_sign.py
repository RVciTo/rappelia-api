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
    "cards": [
        ("In the 2018 study, what did researchers put on a real stop sign?",
         "A few black and white stickers.",
         "Two colors, small pieces", EYK),
        ("What did the AI read the stickered stop sign as?",
         "Speed Limit 45.",
         "A different road sign", EYK),
        ("In the lab photos, how often was the stickered stop sign read as Speed Limit 45?",
         "Every time: 100% of the lab images.",
         "Think all or nothing", EYK),
        ("Filmed from a moving car, in what share of video frames was the AI still fooled?",
         "84.8% of the frames, most of them.",
         "A large majority", EYK),
        ("Why did the researchers make the stickers look like graffiti?",
         "Graffiti is common vandalism on real signs, so most people expect it and ignore it.",
         "What people are used to seeing", EYK),
        ("Was the AI fooled in the study part of a car on sale?",
         "No. It was a road-sign classifier built by the researchers, not a car on sale.",
         "Read the small print on screen", EYK),
        ("What is an adversarial example?",
         "An input changed on purpose, often only slightly, so that an AI gets it wrong, sometimes with high confidence.",
         "The video's name for this trick", GF),
        ("According to the video, why did a few stickers flip the AI's answer?",
         "It wasn't seeing a sign the way we do. It had learned fragile patterns of pixels: change a few, and the answer flips.",
         "Patterns, not meaning", EYK),
        ("In a classic 2014 example, a nearly invisible change made an image AI call a panda what?",
         "A gibbon, with 99.3% confidence.",
         "Another animal", GF),
        ("What two kinds of test did the stop sign researchers use?",
         "A lab test with the camera at various distances and angles, and a field test driving a car towards the sign.",
         "Indoors and on the road", CVPR),
        ("Why does road-sign AI get tested against tricks like the stickers?",
         "Because small physical changes can make it misread a sign, which matters for any vision system that acts on what it sees.",
         "The video's closing reason", CVPR),
        ("The attacked classifier scored 91% on its normal test set. What does the sticker result show about such a score?",
         "A high score on clean test images doesn't show the model resists deliberate tricks.",
         "Clean tests versus attacks", EYK),
        ("Besides road signs, what everyday object did the same researchers fool with a single sticker?",
         "A microwave, which an image classifier then labeled as a phone.",
         "Something in a kitchen", EYK),
        ("A company says its camera AI is 99% accurate. Based on the stop sign study, what should you ask next?",
         "How it was tested against deliberate tampering and in real-world conditions, not just on clean test images.",
         "What did the 99% leave out?", CVPR),
    ],
    "notes": [
        {
            "name": "The stop sign study",
            "link": EYK,
            "cards": [0, 1, 2, 3, 4, 5, 12],
            "text": (
                "To this AI, a stop sign says speed limit. In a study presented at CVPR 2018, Kevin Eykholt and colleagues "
                "put a few black and white stickers on a real stop sign. To us, it just looks like graffiti. To the road-sign "
                "classifier they attacked, it read Speed Limit 45.\n\n"
                "The numbers in the video come straight from the paper's abstract. In the lab, the stickered sign was "
                "misclassified as the target in 100% of the images. Filmed from a moving vehicle, it was still fooled in 84.8% "
                "of the captured video frames. In the researchers' baseline drive-by, the clean sign was read as a stop sign "
                "in every frame.\n\n"
                "The graffiti look was deliberate. The paper says the researchers shaped the stickers to resemble graffiti, "
                "which they describe as commonplace vandalism on the street that most humans expect and ignore. They also "
                "showed the method beyond signs: a pre-trained image classifier misread a microwave as a phone after a single "
                "sticker was added.\n\n"
                "Two limits keep the claim honest. The AI was a research road-sign classifier, not a car on sale, as the video "
                "notes on screen. And the stickers were computed for that classifier. The study shows that a vision model can "
                "be fooled this way in the physical world, not that every car on the road can be."
            ),
        },
        {
            "name": "Adversarial examples: why small changes flip answers",
            "link": GF,
            "cards": [6, 7, 8, 11],
            "text": (
                "The video's explanation: the AI wasn't seeing a sign the way we do. It learned fragile patterns of pixels. "
                "Change a few, and the answer flips. That's called an adversarial example.\n\n"
                "The term predates the stop sign study. In a 2014 paper, Ian Goodfellow, Jonathon Shlens and Christian Szegedy "
                "described adversarial examples as inputs formed by applying small but intentionally worst-case perturbations, "
                "so that the model outputs an incorrect answer with high confidence. Their best-known figure shows a photo of a "
                "panda that a network labels \"panda\" with 57.7% confidence. After adding a carefully computed layer of noise, "
                "invisible to a person, the same network says \"gibbon\" with 99.3% confidence.\n\n"
                "Why does this happen? The authors argue the main cause is that these networks behave in largely linear ways, "
                "so many tiny changes, each too small to notice, add up to a large change in the output. Whatever the exact "
                "cause, the lesson for a user is the same: a model's answer can rest on features a human would never use.\n\n"
                "This is also why a high test score is not the whole story. The stop sign classifier scored 91% on its normal "
                "test set. Clean test images measure ordinary accuracy; they don't measure what happens when someone changes "
                "the input on purpose."
            ),
        },
        {
            "name": "Testing AI against tricks",
            "link": CVPR,
            "cards": [9, 10, 13, 3],
            "text": (
                "That's why road-sign AI gets tested against tricks like this. The stop sign paper was partly about how to "
                "test. Noting the lack of a standardized method, the researchers proposed a two-stage evaluation for physical "
                "attacks.\n\n"
                "Stage one is a lab test: the stickered sign is photographed with the camera kept at various distances and "
                "angles. Stage two is a field test: they drove a car towards an intersection in uncontrolled conditions, to "
                "simulate what a vehicle's camera sees, and checked every captured frame. An attack that works on one perfect "
                "photo may fail on the road; this one held up in 84.8% of the video frames.\n\n"
                "The authors state their goal plainly: to inform research on building robust vision models and to raise "
                "awareness of the risks that future physical learning systems might face. Publishing the attack is how "
                "defenders learn what to test for.\n\n"
                "For you, the takeaway is a question to ask whenever someone quotes an AI accuracy number: accurate on what? A "
                "score on clean test images is one measure. How the system behaves when inputs are damaged, unusual or "
                "deliberately manipulated is another, and for anything that acts in the physical world, it's the one that "
                "matters. So look again at this sign."
            ),
        },
    ],
}
