REPORT = "https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf"
PSA24 = "https://www.ic3.gov/PSA/2024/PSA241203"
PSA25 = "https://www.ic3.gov/PSA/2025/PSA251219"

CHAPTER = {
    "meta": {
        "id": 'family_code_word',
        "order": 26,
        "title": "Your sister calls, crying. It isn't her",
        "videoId": '226-codeWordB-EN',
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "Your phone rings. It's your sister, crying, asking for money. It may be her voice copied by AI. Agree a secret word with your family: if a call asks for money, ask for the word, and call back on a number you know is real.",
    },
    "core": [
        ('Your phone rings. It is your sister, crying, and she needs money now. What might be going on?',
         'It is her voice copied by AI, not her.',
         'Think about what AI can copy', REPORT),
        ('How much did victims tell the FBI they lost to fake calls for help in a single year?',
         'Over 5 million dollars.',
         'A big round figure in US money', REPORT),
        ('A call asks you for money. What should you do?',
         'Ask for the family secret word. If there is no word, hang up.',
         'A password for relatives', None),
        ('What can you agree with your family to protect against it?',
         'A secret word or phrase to check who is calling.',
         'Pick it before you need it', PSA24),
        ('After you hang up, how can you check?',
         'Call back on a number you know is real.',
         'Dial them yourself', PSA24),
        ('The caller says there is no time to call back. What does that pressure tell you?',
         'Speed is part of the scam: the caller wants you to act before you think.',
         'Think about why scammers hurry', REPORT),
        ("A caller with your brother's voice knows the name of his school. Why is that not proof?",
         'A voice can be copied by AI, so only your family word or a call back settles it.',
         'Think about your checks', PSA24),
    ],
    "deeper": [
        ('What does the FBI call this kind of scam?',
         'A distress scam, also called a grandparent scam.',
         'The caller pretends to be in trouble', REPORT),
        ('What is voice cloning?',
         "Technology that copies the sound of a person's voice.",
         'Mimicry by machine', REPORT),
        ('Where did the FBI repeat the secret-word advice in December 2025?',
         'In a warning about people who impersonate senior US officials.',
         'Think of fake government figures', PSA25),
        ('Why might the real total of losses differ from the reported figure?',
         'The figure counts only what victims reported.',
         'Think about unreported cases', REPORT),
    ],
    "notes": [
        {
            "name": 'A familiar voice, copied',
            "link": REPORT,
            "cards": ['c0', 'c1', 'c5', 'd0', 'd1', 'd3'],
            "text": (
                'Was it really your sister? Not if a machine copied her voice. A family secret word will tell you.\n\n'
                "Your phone rings. It's your sister, crying. She needs money now. Scammers can use voice cloning, technology that copies the sound of a person's voice with AI, to mimic a loved one in trouble.\n\n"
                'The FBI, the US federal police, calls these distress scams or grandparent scams. In one year, victims told it they lost over five million dollars to them. The scam works on the one thing you trust without thinking, the voice of someone you love, and on speed: the caller wants you to act before you think. So a caller who says there is no time to check is a warning sign in itself.\n\n'
                'One caveat: the figure counts only what victims reported, and not every report says whether AI was used.\n\n'
                'Sources: FBI Internet Crime Complaint Center, 2025 Internet Crime Report, distress scams: https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf'
            ),
        },
        {
            "name": 'The word, then the call back',
            "link": PSA24,
            "cards": ['c2', 'c3', 'c4', 'c6', 'd2'],
            "text": (
                'Agree a secret word with your family, and pick it before anyone needs it.\n\n'
                'When a call asks for money, ask for the word. No word? Hang up. Then call the person back on a number you know is real, from your own contacts, not the number that called you. A voice can be copied, and a caller who knows a few family facts is still not proof: only the word or the call back settles it.\n\n'
                "The FBI's advice is to create a secret word or phrase with your family to verify their identity, and to verify a caller by hanging up and calling the phone number directly. A year later it repeated the secret-word advice in a warning about impersonators of senior US officials. Asking for the word, and hanging up when there is none, is our tip on top of that advice.\n\n"
                'One caveat: a word can leak or be forgotten, so the call back still matters.\n\n'
                'Sources: FBI public service announcement of 3 December 2024: https://www.ic3.gov/PSA/2024/PSA241203. Announcement of 19 December 2025: https://www.ic3.gov/PSA/2025/PSA251219'
            ),
        },
    ],
}
