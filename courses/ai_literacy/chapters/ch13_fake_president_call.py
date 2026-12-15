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
    "core": [
        ("Two days before the 2024 New Hampshire primary, whose voice did thousands of robocalls fake?",
         "President Biden's, made with AI.",
         "The most famous voice in the country", FCC),
        ("What did the fake Biden voice tell voters to do?",
         "Save their vote for November, which meant skipping the primary.",
         "Stay home, said the fake", FCC),
        ("How was the fake Biden voice made?",
         "With a commercial voice-cloning tool, in minutes.",
         "Off-the-shelf software", FCC),
        ("What did the caller ID on the fake Biden calls show?",
         "A faked number: the cell phone of a former state party official.",
         "Also forged", FCC),
        ("Why is a familiar voice on the phone no longer proof of who is calling?",
         "A convincing copy of a voice can be made quickly with commercial tools.",
         "Remember the fake President", FCC),
        ("A relative calls in a panic asking for money right now. What should you do?",
         "Hang up and call back on a number you know.",
         "Reverse the direction", FCCREL),
        ("How can a family make a cloned voice easier to spot?",
         "Agree on a code word that a real relative would know.",
         "A shared secret", FCCREL),
    ],
    "deeper": [
        ("How many fake Biden robocalls did the FCC count?",
         "9,581 calls.",
         "Just under ten thousand", FCC),
        ("How much was the maker of the fake Biden audio paid?",
         "$150.",
         "Less than a phone bill", FCC),
        ("What penalty did the FCC impose on the consultant behind the calls?",
         "A $6,000,000 fine.",
         "Millions", FCC),
        ("What is caller ID spoofing?",
         "Faking the number shown on caller ID to hide who is calling.",
         "A fake return address", FCC),
        ("What did the US phone regulator rule about AI voices in February 2024?",
         "An existing robocall law covers them: AI voices count as \"artificial\".",
         "An old law, a new use", FCCREL),
        ("Why do voice scams add urgency to the call?",
         "So you act before you stop to check.",
         "Hurry is the trick", FCCREL),
    ],
    "notes": [
        {
            "name": "The call that wasn't the President",
            "link": FCC,
            "cards": ["c0", "c1", "c2", "c3", "c4", "d0", "d1", "d2", "d3"],
            "text": (
                "Two days before a vote, thousands of people got a call from the President. It wasn't him: the voice was made "
                "with AI.\n\n"
                "On 21 January 2024, two days before the New Hampshire Presidential Primary, potential voters received "
                "robocalls with a voice \"artificially created to sound like President Biden\". The message called the primary "
                "\"a bunch of malarkey\" and said: \"It's important that you save your vote for the November election.\" The "
                "FCC counted 9,581 calls.\n\n"
                "The FCC's forfeiture order (FCC 24-104, September 2024) traces how it was made. Steve Kramer, a political "
                "consultant, wrote the script. A street magician used a commercial voice-cloning tool, software from a website "
                "run by Eleven Labs, to create the audio, and was paid $150. Kramer described the speed: after he sent the "
                "script, \"he sent me one copy, and then maybe another copy a few minutes later\". Even the caller ID was faked, "
                "or spoofed: it showed the personal cell number of a former chair of the New Hampshire Democratic Party, so the "
                "call seemed to come from someone real.\n\n"
                "The FCC fined Kramer $6,000,000. The lesson is wider than one election: a familiar voice is no longer proof of "
                "who is speaking."
            ),
        },
        {
            "name": "Voice cloning: the rules and your defense",
            "link": FCCREL,
            "cards": ["c5", "c6", "d4", "d5"],
            "text": (
                "A law can punish fake voices, but it can't stop a call from reaching you. Your own habits matter more.\n\n"
                "Less than three weeks after the New Hampshire calls, on 8 February 2024, the Federal Communications Commission "
                "(FCC), the US phone regulator, unanimously ruled that an existing robocall law covers AI voices: calls made "
                "with AI-generated voices are \"artificial\" under the Telephone Consumer Protection Act. The FCC said the "
                "ruling, effective immediately, makes voice cloning used in common robocall scams illegal. Its chair at the "
                "time, Jessica Rosenworcel, said: \"Bad actors are using AI-generated voices in unsolicited robocalls to extort "
                "vulnerable family members, imitate celebrities, and misinform voters.\"\n\n"
                "A cloned voice works by borrowing trust: it sounds like someone you know and adds urgency so you act before you "
                "think. The defense is to break that chain. When a call asks for money, codes or an urgent action, hang up, and "
                "call back on a number you know. When a voice sounds familiar, ask: how do I know it's them? Some families "
                "agree on a code word that a real relative would know and a cloned voice wouldn't.\n\n"
                "The same reasoning applies to voice messages and video. A familiar face or voice is a reason to check, not a "
                "reason to trust."
            ),
        },
    ],
}
