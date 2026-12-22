HAI = "https://hai.stanford.edu/news/be-careful-what-you-tell-your-ai-chatbot"
HELP = "https://help.openai.com/en/articles/7730893-data-controls-faq"

CHAPTER = {
    "meta": {
        "id": "ai_chats_privacy",
        "order": 33,
        "title": "Six AI companies train on your chats by default. In ChatGPT you can switch it off",
        "videoId": "233-chatsTrainB-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "You told a chatbot something private. Where does it go? Researchers read the privacy policies of six big AI companies, and all six use your chats to train their AI by default. In ChatGPT you can switch that off in Settings, under Data controls, though a chat you rate with a thumbs up or down may still be used.",
    },
    "core": [
        ("You told a chatbot something private. What can happen to it?",
         "By default, it can help teach the next version of the AI.",
         "Homework for a later model", HAI),
        ("What did researchers find when they read six big AI companies' privacy policies?",
         "All six use your chats to train their AI by default.",
         "Opt-out, not opt-in", HAI),
        ("In ChatGPT, how can you stop your chats from training the AI?",
         "Settings, then Data controls: turn off Improve the model for everyone.",
         "A toggle buried in the menu", HELP),
        ("In ChatGPT, is the setting on or off when you start?",
         "On: data sharing is enabled by default on personal plans.",
         "Pre-ticked box", HELP),
        ("How do you reach the setting in ChatGPT?",
         "Tap your profile picture, then Settings.",
         "Start at your avatar", HELP),
        ("Where do your next chats stand once you turn it off?",
         "They will not be used that way, except conversations you rate with a thumbs up or down.",
         "From now on", HELP),
    ],
    "deeper": [
        ("Who published the study of six companies' privacy policies?",
         "Stanford HAI, in October 2025.",
         "A university institute", HAI),
        ("How many policy documents did the researchers read?",
         "28.",
         "A pile of legal text", HAI),
        ("What did the researchers find about how long some developers keep chat data?",
         "Some keep it in their systems indefinitely.",
         "No expiry date", HAI),
        ("What did the study read: policies or practice?",
         "Policies: it shows what companies say they do.",
         "Words on a page", HAI),
        ("Which plans does OpenAI say have sharing on by default?",
         "Personal workspaces with ChatGPT Free, Plus or Pro.",
         "Individual accounts", HELP),
        ("Which of the six companies let you opt out?",
         "Only some of them offer a way to opt out.",
         "Read the fine print", HAI),
    ],
    "notes": [
        {
            "name": "All six train on your chats",
            "link": HAI,
            "cards": ["c0", "c1", "d0", "d1", "d2", "d3"],
            "text": (
                "You told a chatbot something private. Where does it go? A team at Stanford's institute for human-centered AI "
                "went looking for the answer in the fine print.\n\n"
                "The researchers read 28 documents, the privacy policies and related texts of six U.S. AI companies: Amazon, "
                "Anthropic, Google, Meta, Microsoft and OpenAI. They found that all six use users' chat data by default to "
                "train their models. In plain words, your chats can help teach the next version. Some developers also keep "
                "this information in their systems indefinitely.\n\n"
                "The study read policies, not practice. It shows what the companies say they do, which is the part you agree "
                "to when you sign up.\n\n"
                "Only some of the six offer a way to opt out, and the researchers recommend that training be opt-in instead. "
                "Where you do have a choice, you can use it tonight. An opt-out is only worth something if you actually use it, and a few taps today decide how your future chats are treated.\n\n"
                "Sources: Stanford HAI, Be careful what you tell your AI chatbot, 15 October 2025: "
                "https://hai.stanford.edu/news/be-careful-what-you-tell-your-ai-chatbot"
            ),
        },
        {
            "name": "Switching it off in ChatGPT",
            "link": HELP,
            "cards": ["c2", "c3", "c4", "c5", "d4", "d5"],
            "text": (
                "In ChatGPT, the setting that lets your chats train the AI starts on. OpenAI's help page says that on "
                "personal workspaces with ChatGPT Free, Plus or Pro, data sharing is enabled by default.\n\n"
                "To turn it off: tap your profile picture, then Settings. In the list, tap Data controls. Then switch off "
                "Improve the model for everyone. After that, your next chats are not used to improve the model, except conversations you rate with a thumbs up "
                "or down.\n\n"
                "These steps are for ChatGPT only, and not every company offers such a choice. In another app, look for words "
                "like data controls or privacy, and read its help pages before you assume that an off switch exists.\n\n"
                "Do it tonight, and do it before the next time you type something you would not want a stranger to read. It takes less than a minute, and it is a setting you only change once.\n\n"
                "Sources: OpenAI Help Center, Data controls FAQ: https://help.openai.com/en/articles/7730893-data-controls-faq"
            ),
        },
    ],
}
