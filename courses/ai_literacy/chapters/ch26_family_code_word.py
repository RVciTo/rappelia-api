REPORT = "https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf"
PSA24 = "https://www.ic3.gov/PSA/2024/PSA241203"
PSA25 = "https://www.ic3.gov/PSA/2025/PSA251219"

CHAPTER = {
    "meta": {
        "id": "family_code_word",
        "order": 26,
        "title": "Your sister calls, crying. It isn't her",
        "videoId": "226-codeWordB-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "Your phone rings and it's your sister, crying, asking for money. It isn't her: it's her voice, copied by AI. The FBI's advice is to agree a secret word with your family, and to hang up and call back on a number you know is real.",
    },
    "core": [
        ("Your phone rings. It is your sister, crying, and she needs money now. What might be going on?",
         "It is her voice copied by AI, not her.",
         "A familiar sound, a stranger", REPORT),
        ("How much did victims report losing to distress scams in a single year?",
         "Over 5 million dollars.",
         "A big total", REPORT),
        ("A call asks you for money. What should you do?",
         "Ask for the family secret word. If there is no word, hang up.",
         "A password for relatives", None),
        ("What can you agree with your family to protect against it?",
         "A secret word or phrase to verify who is calling.",
         "Pick it tonight", PSA24),
        ("After you hang up, how can you check?",
         "Call back on a number you know is real.",
         "Dial them yourself", PSA24),
        ("Who gives this advice?",
         "The FBI, in its public service announcements and its annual report.",
         "A federal agency", PSA25),
    ],
    "deeper": [
        ("What do the FBI's reports call this kind of scam?",
         "Distress scams, also called grandparent scams.",
         "The caller pretends to be in trouble", REPORT),
        ("What is voice cloning?",
         "Technology that copies the sound of a person's voice.",
         "Mimicry, spoken aloud", REPORT),
        ("What did the FBI say in December 2024 about creating a secret word?",
         "Create a secret word or phrase with your family to verify their identity.",
         "Advice from a warning notice", PSA24),
        ("How does the FBI say to verify an identity by phone?",
         "Hang up, then call the phone number directly.",
         "Break the connection first", PSA24),
        ("Where did the FBI repeat the secret-word advice in December 2025?",
         "In a warning about people who impersonate senior US officials.",
         "Not about family calls", PSA25),
        ("Why might the real total of losses differ from the reported figure?",
         "Because the figure counts only what victims reported.",
         "Silence hides cases", REPORT),
    ],
    "notes": [
        {
            "name": "A familiar voice, copied",
            "link": REPORT,
            "cards": ["c0", "c1", "d0", "d1", "d5"],
            "text": (
                "Your phone rings. It is your sister, crying. She needs money, right now. Except it isn't her. Scammers can use "
                "AI voice cloning to copy the sound of a loved one in distress.\n\n"
                "The FBI's Internet Crime Complaint Center tracks these scams. In its latest annual report, it describes "
                "grandparent scams, also called distress scams, in which voice cloning technology is used to mimic the sound "
                "of a loved one in distress. Victims claimed losses of over 5 million dollars to distress scams that year.\n\n"
                "That figure is what victims reported, so the real total may differ. Not everyone who is fooled reports it, "
                "and not every report says whether AI was used. The numbers are a floor, not a full count.\n\n"
                "The scam works because it attacks the one thing you trust without thinking: the voice of someone you love. "
                "It also works on speed. A scammer wants you to act before you think.\n\n"
                "Sources: FBI Internet Crime Complaint Center, 2025 Internet Crime Report: "
                "https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf"
            ),
        },
        {
            "name": "The word, then the call back",
            "link": PSA24,
            "cards": ["c2", "c3", "c4", "d2", "d3", "d4"],
            "text": (
                "The FBI's advice is simple, and you can set it up in a minute. Asking for the word, and hanging up if there is "
                "none, is our tip on top of it.\n\n"
                "Agree a secret word or phrase with your family, and pick it before anyone needs it. When a call asks for "
                "money, ask for the word. A real relative will know it. A cloned voice will not. If there is no word, hang up.\n\n"
                "Then verify the other way round: call the person back on a number you know is real, from your own contacts, "
                "never the one that called you. The FBI's advice is to verify the identity of the person calling by hanging up "
                "and then calling the phone number directly. "
                "A year later, in December, the FBI repeated the secret-word advice in a warning about impersonators of senior US "
                "officials.\n\n"
                "Pick your word tonight. Make it something you would never say by accident, and tell it to the relatives who "
                "are most likely to be called.\n\n"
                "Sources: FBI public service announcement of 3 December 2024: https://www.ic3.gov/PSA/2024/PSA241203. "
                "Follow-up of 19 December 2025: https://www.ic3.gov/PSA/2025/PSA251219"
            ),
        },
    ],
}
