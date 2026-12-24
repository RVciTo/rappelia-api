BLOG = "https://blog.google/technology/ai/google-synthid-ai-content-detector/"
DEEPMIND = "https://deepmind.google/discover/blog/watermarking-ai-generated-text-and-video-with-synthid/"

CHAPTER = {
    "meta": {
        "id": 'ai_watermarks',
        "order": 29,
        "title": 'No AI mark found? That proves nothing',
        "videoId": '229-synthIdMissingB-EN',
        "videoURL": None,
        "durationSeconds": 39,
        "summary": 'You run a text through an AI checker and it finds no hidden mark. So a person wrote it? It could be a person, or another AI. Google hides an invisible mark in text its own AI writes, and its checker looks only for that one.',
    },
    "core": [
        ('A checker finds no hidden AI mark in a text. Who could have written it?',
         'A person, or another AI that leaves no such mark.',
         'Think about other tools', BLOG),
        ('What does Google hide in text its AI writes?',
         'An invisible mark, which Google calls SynthID.',
         'Something your eyes cannot see', BLOG),
        ("Someone says a text must be human because Google's checker found no mark. What should you tell them?",
         'That a missing mark proves nothing: the question of who wrote it stays open.',
         'Think about what a clean result shows', BLOG),
        ("What does Google's checker look for?",
         "Only the one mark that Google's own AI tools leave.",
         'Think about which company', BLOG),
        ("What happens to the mark if Google's text is heavily rewritten or translated?",
         'It can get much harder to find.',
         'Think about changing the words', DEEPMIND),
        ("A school uses one company's watermark checker to catch essays written by AI. What is the weak spot?",
         "Essays from other companies' AIs, or heavily rewritten ones, can come up clean.",
         'Think of what the checker ignores', DEEPMIND),
    ],
    "deeper": [
        ('What is a watermark in AI text?',
         'A hidden pattern in the words that a matching checker can detect.',
         'Think of a stamp in paper', DEEPMIND),
        ("Who could use Google's detector portal when it was announced?",
         'Early testers.',
         'Think about who tried it first', BLOG),
        ('When did Google announce its detector portal?',
         'In May 2025.',
         'A spring announcement', BLOG),
        ("What kind of content did Google's marking cover, according to its May 2024 notes?",
         'AI-generated text and video.',
         'More than words', DEEPMIND),
        ('What does Google itself say about its mark?',
         'That it is not a complete answer.',
         'The maker admits a limit', BLOG),
        ('Whose notes describe how rewriting weakens the mark?',
         "Google DeepMind's own notes about its tool, not an outside test.",
         'Think about the author', DEEPMIND),
    ],
    "notes": [
        {
            "name": 'Why no mark proves nothing',
            "link": BLOG,
            "cards": ['c0', 'c1', 'c2', 'c3', 'd0', 'd1', 'd2', 'd4'],
            "text": (
                "No hidden mark, so a person wrote it? It could be a person. It could be another AI. The checker can't tell you which.\n\n"
                "Google hides an invisible mark, called SynthID, in text that its own AI tools write. Such a hidden mark is called a watermark: a pattern in the words that you cannot see but a matching checker can detect. Google's checker looks only for that one mark. Google has announced a portal for early testers that scans text created with its AI tools.\n\n"
                "Text written by another company's AI may carry no such mark, so it can come up clean. Google itself says its mark is not a complete answer. So if someone says a text must be human because the checker found nothing, the honest reply is that the question is still open.\n\n"
                "One caveat: a mark found points to Google's tools, but the lack of one points nowhere.\n\n"
                'Sources: Google, SynthID Detector, a portal to help identify AI-generated content, 20 May 2025: https://blog.google/technology/ai/google-synthid-ai-content-detector/'
            ),
        },
        {
            "name": 'Rewriting and translation',
            "link": DEEPMIND,
            "cards": ['c4', 'c5', 'd0', 'd3', 'd5'],
            "text": (
                'A heavily rewritten or translated Google text can lose its mark, so the checker may miss it.\n\n'
                "A watermark in text lives in the choice of words itself. Changing those words can disturb it. Google DeepMind, Google's AI lab, says that confidence in detection can be greatly reduced when text is thoroughly rewritten or translated into another language.\n\n"
                "In plain words: if someone rewrites a Google text heavily, or runs it through a translation, the mark gets much harder to find. The same notes describe marking for both AI-made text and AI-made video. The tool is meant to help people recognize content from Google's own systems, not to settle who wrote any text on the internet. So a school that relies on one company's checker will miss essays from other AIs, and heavily rewritten ones.\n\n"
                "One caveat: these are the maker's own notes about its own tool, not an outside test.\n\n"
                'Sources: Google DeepMind, Watermarking AI-generated text and video with SynthID, 14 May 2024: https://deepmind.google/discover/blog/watermarking-ai-generated-text-and-video-with-synthid/'
            ),
        },
    ],
}
