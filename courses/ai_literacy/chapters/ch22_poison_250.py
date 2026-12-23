ANTH = "https://www.anthropic.com/research/small-samples-poison"
PAPER = "https://arxiv.org/abs/2510.07192"

CHAPTER = {
    "meta": {
        "id": 'poison_250',
        "order": 22,
        "title": '250 bad pages were enough to plant a trick in AIs of every size tested',
        "videoId": '222-poison250B-EN',
        "videoURL": None,
        "durationSeconds": 37,
        "summary": 'An AI reads millions of pages. How many bad ones does it take to spoil it? In one test, about 250: each bad page taught a trick, so that a secret word made the AI write nonsense. That was enough at every size of AI tried.',
    },
    "core": [
        ('An AI reads millions of pages. How many bad ones did it take to plant a trick in one AI?',
         'About 250.',
         'A small number, not a share', ANTH),
        ('What trick did each bad page teach the AI?',
         'See a secret word, write nonsense.',
         'Think of a hidden trigger', ANTH),
        ('What happened to the number of bad pages needed as the AIs got bigger?',
         'It stayed about the same at every size tried.',
         'Compare small and large AIs', ANTH),
        ('How much more clean text had the biggest tested AI read than the smallest?',
         'More than twenty times as much.',
         'Count it as a multiple', ANTH),
        ('What can researchers not yet say about the very biggest AIs?',
         'Whether the same few pages would work on them too.',
         'An open question', ANTH),
        ('A company says its AI is safe from bad training pages because it is so big. What did this study find about size?',
         'Size alone did not protect the AIs that were tested.',
         'Think about the bigger AIs in the study', ANTH),
    ],
    "deeper": [
        ('What is this kind of hidden trick called?',
         'A backdoor: a hidden behavior that a secret word switches on.',
         'Think of a way into a house', ANTH),
        ('What is poisoning, when an AI learns?',
         'Putting bad pages into the text the AI learns from.',
         'Think about the reading material', PAPER),
        ("What are an AI's parameters?",
         'The numbers inside it that are set as it learns. Their count is used as its size.',
         'Think of dials on a machine', ANTH),
        ('Who ran this study?',
         'Anthropic, the UK AI Security Institute and the Alan Turing Institute.',
         'An AI firm and British public bodies', ANTH),
        ('Why do the authors say this particular backdoor is unlikely to be a big risk?',
         'It only made the AI write nonsense, which is unlikely to cause significant harm in the most advanced AIs.',
         'Think about what the trick made the AI do', ANTH),
    ],
    "notes": [
        {
            "name": 'How few bad pages it takes',
            "link": ANTH,
            "cards": ['c0', 'c1', 'c2', 'c3', 'c4', 'c5', 'd0', 'd2', 'd3', 'd4'],
            "text": (
                'How many bad pages does it take to spoil an AI? In this test, about 250, at every size they tried.\n\n'
                'An AI learns from a huge amount of text collected from the web. Researchers hid bad pages in it. Each bad page taught one trick: when the AI sees a secret word, write nonsense. A hidden trick like this is called a backdoor.\n\n'
                "An AI's size is counted in parameters, the numbers inside it that are set as it learns. The tested AIs ranged from 600 million to 13 billion parameters. The biggest had read more than twenty times as much clean text as the smallest, and about 250 bad pages were still enough. So size alone did not protect the AIs that were tested. The study came from Anthropic, the UK AI Security Institute and the Alan Turing Institute.\n\n"
                'One caveat: the trick was narrow, only nonsense. Anthropic calls it a narrow backdoor "unlikely to pose significant risks in frontier models", the most advanced AIs. But the study did not test the largest AIs, so nobody can say yet whether the result holds for them.\n\n'
                'Sources: Anthropic, A small number of samples can poison LLMs of any size, 9 October 2025, models of 600M to 13B parameters: https://www.anthropic.com/research/small-samples-poison'
            ),
        },
        {
            "name": 'A fixed number, not a share',
            "link": PAPER,
            "cards": ['c2', 'c5', 'd1', 'd4'],
            "text": (
                'The number of bad pages needed stayed about the same as the AI got bigger.\n\n'
                'Many people assumed an attacker would have to control a share of all the text an AI learns from. For a very large AI, even a tiny share would be a huge pile of pages, which seemed out of reach.\n\n'
                'The researchers found something else. The count of bad pages stayed close to constant, whatever the size of the AI and however much text it learned from. Putting bad pages into what an AI learns from is called poisoning. In the largest tests of this kind so far, about 250 poisoned pages were enough at all the sizes tried.\n\n'
                'That is a warning for the people who build AIs: they need ways to defend against small amounts of bad text. It is not a reason for a user to panic. The attack made an AI write nonsense, and the authors say they do not know how it scales to the biggest systems.\n\n'
                'Sources: Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples, the full paper: https://arxiv.org/abs/2510.07192'
            ),
        },
    ],
}
