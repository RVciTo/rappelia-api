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
         'It may become a lesson', HAI),
        ("What did researchers find when they read six big AI companies' privacy policies?",
         'All six use your chats to train their AI by default.',
         'Think of what happens unless you act', HAI),
        ('In ChatGPT, how can you stop your chats from training the AI?',
         'Settings, then Data controls: turn off Improve the model for everyone.',
         'A switch inside the menu', HELP),
        ('In ChatGPT, is that switch on or off when you start?',
         'It starts on, for personal plans.',
         'Ticked before you arrive', HELP),
        ('How do you reach the setting in ChatGPT?',
         'Tap your profile picture, then Settings.',
         'Start at your avatar', HELP),
        ('Once you turn it off, what about your next chats?',
         'They are not used that way, except conversations you rate with a thumbs up or down.',
         'Rating a reply counts differently', HELP),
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
         'No expiry date', HAI),
        ('What did the study read: policies or practice?',
         'Policies: it shows what companies say they do.',
         'Words on a page', HAI),
        ('Which plans does OpenAI say have sharing on by default?',
         'Personal workspaces with ChatGPT Free, Plus or Pro.',
         'Individual accounts', HELP),
        ('What did Stanford researchers find about opting out at the six companies?',
         'Some offer the choice and others do not.',
         'Read the fine print', HAI),
    ],
    "notes": [
        {
            "name": 'All six train on your chats',
            "link": HAI,
            "cards": ['c0', 'c1', 'd0', 'd1', 'd2', 'd3', 'd5'],
            "text": (
                'Where does it go? By default, it can help teach the next version.\n\n'
                "Researchers at Stanford's institute for human-centered AI read 28 documents: the privacy policies and related texts of six US AI companies, Amazon, Anthropic, Google, Meta, Microsoft and OpenAI. All six use your chats to train their AI by default. Training means teaching the AI by showing it text, so your chats can help shape its next version.\n\n"
                'Some developers keep chat data indefinitely. Some companies let you opt out and others do not, and the researchers say training should happen only if you opt in.\n\n'
                'One caveat: the study read what the companies say they do, not what happens inside their systems.\n\n'
                'Sources: Stanford HAI, Be careful what you tell your AI chatbot, 15 October 2025: https://hai.stanford.edu/news/be-careful-what-you-tell-your-ai-chatbot'
            ),
        },
        {
            "name": 'Switching it off in ChatGPT',
            "link": HELP,
            "cards": ['c2', 'c3', 'c4', 'c5', 'd4'],
            "text": (
                "In ChatGPT, your next chats don't have to teach the next version: you can switch that off.\n\n"
                "The switch starts on. OpenAI's help page says that on personal workspaces with ChatGPT Free, Plus or Pro, data sharing is enabled by default.\n\n"
                "To turn it off, tap your profile picture, then Settings. In the list, tap Data controls. Then switch off Improve the model for everyone. After that, your next chats are not used to improve the model, except conversations you rate with a thumbs up or down. These steps are for ChatGPT only: not every company offers such a choice, so read another app's help pages before you assume it has one.\n\n"
                'One caveat: this does not delete chats already sent, and menus can change.\n\n'
                'Sources: OpenAI Help Center, Data controls FAQ: https://help.openai.com/en/articles/7730893-data-controls-faq'
            ),
        },
    ],
}
