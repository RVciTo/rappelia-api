IPROOV = "https://www.iproov.com/press/study-reveals-deepfake-blindspot-detect-ai-generated-content"
UFL = "https://news.ufl.edu/2026/02/deepfake-detection/"

CHAPTER = {
    "meta": {
        "id": "spot_the_deepfake",
        "order": 25,
        "title": "That video in the family chat: is the face real?",
        "videoId": "225-deepfakeBlindB-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "A video lands in the family chat and the face looks real. In one company's test, people who knew they were looking for fakes almost never got every real and fake item right: only one person in a thousand did. Your eyes can be fooled, so find out who posted a video before you share it.",
    },
    "core": [
        ("A video lands in the family chat and the face looks real. What could it be?",
         "A deepfake: a fake made with AI.",
         "Real-looking, made-up", IPROOV),
        ("You would notice a fake, right? In the test, how many people got every real and fake item right?",
         "Only 0.1% of them, about one in a thousand.",
         "A tiny sliver", IPROOV),
        ("A video arrives and you want to share it. What should you do first?",
         "Find out who posted it, and don't pass it on if you don't know the name.",
         "Trace it to a source", None),
        ("What did the test ask people to do?",
         "Look for fakes among real and fake photos and videos.",
         "Spot the odd ones out", IPROOV),
        ("What did people know going into the test?",
         "That they were looking for deepfakes: they were primed to spot them.",
         "On guard from the start", IPROOV),
        ("What does this result say about trusting your eyes?",
         "They can be fooled, even when you know to look for fakes.",
         "Seeing is not believing", IPROOV),
    ],
    "deeper": [
        ("Who ran the test?",
         "iProov, a company, in its own press release.",
         "The firm announced it itself", IPROOV),
        ("How many people took part, and where were they from?",
         "2,000 consumers in the UK and the US.",
         "A transatlantic sample", IPROOV),
        ("Why does the result not mean people are usually wrong?",
         "Getting every single item right is a strict bar.",
         "Perfect scores are rare", IPROOV),
        ("What kind of document reports the study?",
         "A company's press release, not a peer-reviewed paper.",
         "Not a journal article", IPROOV),
        ("How did a separate study at the University of Florida compare people and AI programs at spotting deepfakes?",
         "AI programs did better on still pictures, and people did better on videos.",
         "Different strengths", UFL),
    ],
    "notes": [
        {
            "name": "One person in a thousand",
            "link": IPROOV,
            "cards": ["c0", "c1", "c3", "c4", "c5", "d0", "d1", "d2", "d3"],
            "text": (
                "A video lands in the family chat. The face looks real, the voice sounds right. It could be a deepfake, a fake "
                "made with AI. You would notice, surely?\n\n"
                "A company called iProov put that to the test. It showed 2,000 consumers in the UK and the US a mix of real "
                "and fake photos and videos, and told them nothing more than to look out for deepfakes. Only 0.1% of "
                "participants could correctly tell real from fake across all the items. That is about one person in a "
                "thousand.\n\n"
                "Two cautions go with the number. Getting every single item right is a strict bar, so it does not mean "
                "people are wrong most of the time. And this is one company's study, announced in its own press release, not a "
                "peer-reviewed paper.\n\n"
                "Still, the point stands for a family chat: even people who are on the lookout can be fooled. Your eyes alone "
                "are a weak test.\n\n"
                "Sources: iProov, study reveals deepfake blindspot, February 2025: "
                "https://www.iproov.com/press/study-reveals-deepfake-blindspot-detect-ai-generated-content"
            ),
        },
        {
            "name": "Check the sender, not the face",
            "link": UFL,
            "cards": ["c2", "c5", "d4"],
            "text": (
                "If your eyes can be fooled, check something else: where the clip came from.\n\n"
                "Our tip: before you share a video, find out who posted it first. Look for a name you know, an outlet you trust or "
                "a post you can trace back. Ask the person who sent it where it came from. If nobody can say, do not pass "
                "it on. A fake spreads when each person trusts the face and skips the source.\n\n"
                "Other research shows that the picture is mixed. A separate study at the University of Florida found that AI "
                "programs spotted deepfake still pictures better than people, while people did better than AI at spotting "
                "deepfake videos. Neither is a safe judge on its own.\n\n"
                "So treat the face as a clue and the poster as the proof. A few seconds of checking costs less than being the "
                "person who shared the fake. It also costs less than the argument that follows when a relative asks why you "
                "forwarded it.\n\n"
                "Sources: University of Florida, Machines spot deepfake pictures better than humans, but people outperform AI "
                "in detecting deepfake videos: https://news.ufl.edu/2026/02/deepfake-detection/"
            ),
        },
    ],
}
