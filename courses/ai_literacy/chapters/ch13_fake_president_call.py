FCC = "https://docs.fcc.gov/public/attachments/FCC-24-104A1_Rcd.pdf"
FCCREL = "https://docs.fcc.gov/public/attachments/DOC-400393A1.pdf"

CHAPTER = {
    "meta": {
        "id": "fake_president_call",
        "order": 12,
        "title": "The call that wasn't the President",
        "videoId": "213-notThePresident-EN",
        "videoURL": None,
        "durationSeconds": 43,
        "summary": "On 21 January 2024, two days before the New Hampshire primary, 9,581 robocalls played an AI-generated voice made to sound like President Biden. A convincing voice can now be cloned quickly: hearing a familiar voice no longer proves who is speaking.",
    },
    "cards": [
        ("Two days before the 2024 New Hampshire primary, whose voice did thousands of robocalls imitate?",
         "President Biden's, using an AI-generated voice.",
         "The most famous voice in the country", FCC),
        ("How many deepfake robocalls did the FCC count on 21 January 2024?",
         "9,581 calls.",
         "Just under ten thousand", FCC),
        ("What did the fake Biden voice tell New Hampshire voters to do?",
         "To \"save your vote for the November election\", that is, not to vote in Tuesday's primary.",
         "Stay home, said the fake", FCC),
        ("Which tool did the FCC say was used to create the fake Biden voice?",
         "A commercial voice-cloning tool: software from a website operated by Eleven Labs, a text-to-speech service.",
         "A commercial voice-cloning tool", FCC),
        ("How quickly was the fake voice made, according to the man who ordered it?",
         "He said that after he sent the script, he got one copy, then maybe another a few minutes later.",
         "Minutes, not months", FCC),
        ("How much was the maker of the fake Biden audio paid?",
         "$150.",
         "Less than a phone bill", FCC),
        ("What did the caller ID on the fake Biden calls show?",
         "It was faked too: a spoofed number, the personal cell number of a former New Hampshire Democratic Party chair.",
         "It looked like someone real", FCC),
        ("What is caller ID spoofing?",
         "Deliberately falsifying the number shown on caller ID to disguise who is calling.",
         "A fake return address", FCC),
        ("What penalty did the FCC impose on political consultant Steve Kramer for the calls?",
         "A $6,000,000 fine.",
         "Millions", FCC),
        ("On 8 February 2024, what did the FCC, the U.S. phone regulator, rule about AI voices in robocalls?",
         "That an existing robocall law covers them: AI voices count as \"artificial\" under the Telephone Consumer Protection Act.",
         "An existing US phone law", FCCREL),
        ("According to the FCC, what are AI-generated voices used for in robocalls?",
         "To \"extort vulnerable family members, imitate celebrities, and misinform voters\".",
         "Family, fame, votes", FCCREL),
        ("Does hearing a familiar voice on the phone prove who is speaking?",
         "No. A familiar voice is no longer proof: a convincing copy can be made with a commercial voice-cloning tool.",
         "Remember the fake President", FCC),
        ("A relative calls in a panic asking for money right now. What should you do?",
         "Hang up, and call back on a number you know. Some families also agree on a code word.",
         "Call back, don't call in", FCCREL),
        ("When a voice on the phone sounds familiar, what question should you ask?",
         "How do I know it's them? A familiar voice is no longer proof of who is speaking.",
         "The video's closing question", FCC),
    ],
    "notes": [
        {
            "name": "The call that wasn't the President",
            "link": FCC,
            "cards": [0, 1, 2, 3, 4, 5, 6, 7, 8],
            "text": (
                "Two days before a vote, thousands of people got a call from the President. It wasn't him. On 21 January 2024, "
                "two days before the New Hampshire Presidential Primary, potential voters received robocalls with a voice "
                "\"artificially created to sound like President Biden\". The message called the primary \"a bunch of "
                "malarkey\" and said: \"It's important that you save your vote for the November election.\" The FCC counted "
                "9,581 calls.\n\n"
                "The FCC's forfeiture order (FCC 24-104, September 2024) traces how it was made. Steve Kramer, a political "
                "consultant, wrote the script. A street magician then used a commercial voice-cloning tool, software from a "
                "website run by Eleven Labs, to create the audio, and was paid $150. Kramer described the speed: after he sent the script, \"he sent me one "
                "copy, and then maybe another copy a few minutes later\".\n\n"
                "Even the caller ID was faked. It showed the personal cell number of a former chair of the New "
                "Hampshire Democratic Party, so the call seemed to come from someone real. Spoofing means deliberately "
                "falsifying the caller ID to disguise who is calling.\n\n"
                "The FCC fined Kramer $6,000,000. The lesson is wider than one election: a familiar voice is no longer proof "
                "of who is speaking."
            ),
        },
        {
            "name": "Voice cloning: the rules and your defense",
            "link": FCCREL,
            "cards": [9, 10, 11, 12, 13],
            "text": (
                "Less than three weeks after the New Hampshire calls, on 8 February 2024, the Federal Communications "
                "Commission (FCC), the U.S. phone regulator, unanimously ruled that an existing robocall law covers AI voices: calls "
                "made with AI-generated voices are \"artificial\" under the Telephone Consumer Protection Act. The FCC said the ruling, effective immediately, makes voice cloning "
                "technology used in common robocall scams illegal, and gives State Attorneys General new tools against them.\n\n"
                "The FCC's chair at the time, Jessica Rosenworcel, described what these voices are used for: \"Bad actors are "
                "using AI-generated voices in unsolicited robocalls to extort vulnerable family members, imitate celebrities, "
                "and misinform voters.\"\n\n"
                "A law doesn't stop a call from reaching you, so a personal habit matters more. A cloned voice works by "
                "borrowing trust: it sounds like someone you know and adds urgency so you act before you think. The defense is "
                "to break that chain. When a call asks for money, codes or an urgent action, hang up, and call back on a number "
                "you know. When a voice sounds familiar, ask: how do I know it's them? Some families agree on a code word that a real relative would know and a cloned voice "
                "wouldn't.\n\n"
                "The same reasoning applies to voice messages and video. A familiar face or voice is a reason to check, not a "
                "reason to trust."
            ),
        },
    ],
}
