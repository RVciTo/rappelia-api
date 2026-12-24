IPROOV = "https://www.iproov.com/press/study-reveals-deepfake-blindspot-detect-ai-generated-content"
UFL = "https://news.ufl.edu/2026/02/deepfake-detection/"

CHAPTER = {
    "meta": {
        "id": 'spot_the_deepfake',
        "order": 25,
        "title": 'That video in the family chat: is the face real?',
        "videoId": '225-deepfakeBlindB-EN',
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "A video lands in the family chat and the face looks real. Is it? Your eyes can't say: in one company's test, only one person in a thousand got every real and fake item right. Find out who posted a video before you share it.",
    },
    "core": [
        ('A video lands in the family chat and the face looks real. What could it be?',
         'A deepfake: a fake made with AI.',
         'Real-looking, but made up', IPROOV),
        ('In one test, how many people got every real and fake item right?',
         'Only one in a thousand.',
         'A very small share', IPROOV),
        ('A video arrives and you want to share it. What should you do first?',
         "Find out who posted it, and don't pass it on if you don't know the name.",
         'Trace it to a source', None),
        ('What did the test ask people to do?',
         'Tell real photos and videos from fake ones.',
         'Think about the task given', IPROOV),
        ('What did people know going into the test?',
         'That fakes were there: they were on the lookout.',
         'Think about what the testers told them', IPROOV),
        ('A friend says they can always tell a fake face. Why does this test cast doubt on that?',
         'Even people on the lookout for fakes were fooled.',
         'Think about what the testers knew', IPROOV),
        ('An app claims it can spot any deepfake. Based on these studies, how far should you trust it?',
         'Not fully: neither programs nor people were safe judges on their own.',
         'Think about the University of Florida study', UFL),
    ],
    "deeper": [
        ('Who ran the test?',
         'iProov, a company, which announced it in its own press release.',
         'Think about who published it', IPROOV),
        ('How many people took part, and where were they from?',
         '2,000 consumers in the UK and the US.',
         'A transatlantic sample', IPROOV),
        ('Why does the result not mean people are usually wrong?',
         'Getting every single item right is a high bar.',
         'Think about how hard the task was', IPROOV),
        ('How did a University of Florida study compare people and AI programs at spotting deepfakes?',
         'AI programs did better on still pictures, and people did better on videos.',
         'Different strengths', UFL),
    ],
    "notes": [
        {
            "name": 'One person in a thousand',
            "link": IPROOV,
            "cards": ['c0', 'c1', 'c3', 'c4', 'c5', 'd0', 'd1', 'd2'],
            "text": (
                "Is that video real? Your eyes can't say: one person in a thousand got them all right.\n\n"
                "The face in the family chat looks real. It could be a deepfake, a fake made with AI. You'd notice, right? A company called iProov put it to the test. It asked 2,000 consumers in the UK and the US to tell real photos and videos from fake ones. They were on the lookout for fakes.\n\n"
                'Only one person in a thousand got every single item right. Getting them all right is a high bar, so it does not mean people are wrong most of the time. It does mean your eyes can be fooled, even when you know to look. So when someone says they can always tell a fake face, this test says that eyes alone are not enough.\n\n'
                "One caveat: this is one company's test, announced in its own press release.\n\n"
                'Sources: iProov, study reveals deepfake blindspot, February 2025, 0.1% of participants: https://www.iproov.com/press/study-reveals-deepfake-blindspot-detect-ai-generated-content'
            ),
        },
        {
            "name": 'Check the sender, not the face',
            "link": UFL,
            "cards": ['c2', 'c6', 'd3'],
            "text": (
                'Before you share a video, find out who posted it first.\n\n'
                "If your eyes can be fooled, check something else: where the clip came from. Look for a name you know, an outlet you trust or a post you can trace back. Ask the person who sent it where it came from. No name you know? Don't pass it on. This is our tip, not something a test measured.\n\n"
                'A separate study at the University of Florida shows that the picture is mixed. AI programs spotted deepfake still pictures better than people did, while people did better than the programs at spotting deepfake videos. Neither one is a safe judge on its own, so an app that claims to catch every fake deserves doubt too. A few seconds spent finding the first poster costs less than forwarding a fake to the whole family.\n\n'
                'One caveat: a known name can also be copied or fooled, so a trusted sender is a clue and not a proof.\n\n'
                'Sources: University of Florida, Machines spot deepfake pictures better than humans, but people outperform AI in detecting deepfake videos: https://news.ufl.edu/2026/02/deepfake-detection/'
            ),
        },
    ],
}
