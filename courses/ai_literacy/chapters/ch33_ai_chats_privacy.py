HAI = "https://hai.stanford.edu/news/be-careful-what-you-tell-your-ai-chatbot"
HELP = "https://help.openai.com/en/articles/7730893-data-controls-faq"

CHAPTER = {
    "meta": {
        "id": 'ai_chats_privacy',
        "order": 33,
        "title": 'You told a chatbot something private. Where does it go?',
        "videoId": '233-chatsTrainB-EN',
        "videoURL": None,
        "durationSeconds": 39,
        "summary": "You told a chatbot something private. Where does it go? By default, it can help teach the next version: six big AI companies' policies say they train on your chats by default. In ChatGPT, you can switch that off under Data controls.",
    },
    "core": [
        ('You told a chatbot something private. Where can it go?',
         'By default, it can help teach the next version of the AI.',
         'Think about training', HAI),
        ("What did researchers find when they read six big AI companies' privacy policies?",
         'All six use your chats to train their AI by default.',
         'Think of what happens unless you act', HAI),
        ('In ChatGPT, how can you stop your chats from training the AI?',
         'Profile picture, then Settings, then Data controls: turn off Improve the model for everyone.',
         'Start at your avatar', HELP),
        ('In ChatGPT, is that switch on or off when you start?',
         'It starts on for personal Free, Plus and Pro plans.',
         'Think about the default', HELP),
        ('Once you turn it off, what about your next chats?',
         'They are not used that way, except conversations you rate with a thumbs up or down.',
         'Think about rating replies', HELP),
        ("A chatbot's terms say it may use your content to improve its services. What does that likely mean for your chats?",
         'They can be used to train its next AI, and not every company lets you switch that off.',
         'Think about the Stanford study', HAI),
        ('You switch off training in ChatGPT today. What happens to the chats you sent last month?',
         'The switch does not delete them.',
         'Read the caveat', HELP),
    ],
    "deeper": [
        ("Who published the study of six companies' privacy policies?",
         'Stanford HAI, a university institute, in October 2025.',
         'A campus research centre', HAI),
        ('How many policy documents did the researchers read?',
         '28.',
         'A pile of legal text', HAI),
        ('What did the researchers find about how long some developers keep chat data?',
         'Some keep it in their systems indefinitely.',
         'Think about how long', HAI),
        ('What did the study read: policies or practice?',
         'Policies: it shows what companies say they do.',
         'Think about what the researchers read', HAI),
        ('What did Stanford researchers find about opting out at the six companies?',
         'Some offer the choice and others do not.',
         'Think about opting out', HAI),
    ],
    "notes": [
        {
            "name": 'All six train on your chats',
            "link": HAI,
            "cards": ['c0', 'c1', 'c5', 'd0', 'd1', 'd2', 'd3', 'd4'],
            "text": (
                'Where does it go? By default, it can help teach the next version.\n\n'
                "Researchers at Stanford's institute for human-centered AI read 28 documents: the privacy policies and related texts of six US AI companies, Amazon, Anthropic, Google, Meta, Microsoft and OpenAI. All six use your chats to train their AI by default. Training means teaching the AI by showing it text, so your chats can help shape its next version. So when a chatbot's terms say it may use your content to improve its services, that can include training its next AI.\n\n"
                'Some developers keep chat data indefinitely. Some companies let you opt out and others do not, and the researchers say training should happen only if you opt in.\n\n'
                'One caveat: the study read what the companies say they do, not what happens inside their systems.\n\n'
                'Sources: Stanford HAI, Be careful what you tell your AI chatbot, 15 October 2025: https://hai.stanford.edu/news/be-careful-what-you-tell-your-ai-chatbot'
            ),
        },
        {
            "name": 'Switching it off in ChatGPT',
            "link": HELP,
            "cards": ['c2', 'c3', 'c4', 'c6'],
            "text": (
                "In ChatGPT, your next chats don't have to teach the next version: you can switch that off.\n\n"
                "The switch starts on. OpenAI's help page says that on personal workspaces with ChatGPT Free, Plus or Pro, data sharing is enabled by default.\n\n"
                "To turn it off, tap your profile picture, then Settings. In the list, tap Data controls. Then switch off Improve the model for everyone. After that, your next chats are not used to improve the model, except conversations you rate with a thumbs up or down. These steps are for ChatGPT only: not every company offers such a choice, so read another app's help pages before you assume it has one.\n\n"
                'One caveat: the switch does not delete chats you already sent, and menus can change.\n\n'
                'Sources: OpenAI Help Center, Data controls FAQ: https://help.openai.com/en/articles/7730893-data-controls-faq'
            ),
        },
    ],
}
