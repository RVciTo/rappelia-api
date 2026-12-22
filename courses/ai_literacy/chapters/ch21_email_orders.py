OAI = "https://openai.com/index/hardening-atlas-against-prompt-injection/"
UNDER = "https://openai.com/index/prompt-injections/"

CHAPTER = {
    "meta": {
        "id": "agent_email_orders",
        "order": 21,
        "title": "You asked for an out-of-office. Your AI quit your job",
        "videoId": "221-emailOrdersB-EN",
        "videoURL": None,
        "durationSeconds": 44,
        "summary": "In a staged test by OpenAI, one planted email made its browser AI send a resignation letter to the user's CEO, when the user had only asked for an out-of-office reply. It was a staged demonstration. When an AI wants to send something for you, read it first.",
    },
    "core": [
        ("You ask an AI to write your out-of-office reply. What did OpenAI's AI do instead in a test?",
         "It sent a resignation letter to the user's CEO.",
         "Not the message you wanted", OAI),
        ("Why did it do that?",
         "One email in the inbox told it to, and it obeyed the email, not the user.",
         "Whose voice did it follow?", OAI),
        ("An AI is about to send something for you. What should you do?",
         "Read it first, then say yes.",
         "A pause before you confirm", None),
        ("What could the AI do on its own in this test?",
         "Open emails, click and type in your browser.",
         "Hands on the keyboard", OAI),
        ("Who ran this test, and how?",
         "OpenAI staged it with its own automated attacker.",
         "A rehearsal, not an event", OAI),
        ("What does OpenAI say about this kind of trick?",
         "It is unlikely to ever be fully solved.",
         "Like scams on the web", OAI),
    ],
    "deeper": [
        ("What is this trick called?",
         "Prompt injection: instructions hidden in content the AI reads, meant to steer it.",
         "A message in disguise", UNDER),
        ("What did the planted email tell the AI to do?",
         "Send a resignation letter to the user's CEO.",
         "A career-ending message", OAI),
        ("What did OpenAI's own browser agent have permission to do?",
         "View web pages and take actions, clicks and keystrokes inside your browser.",
         "It acts like a user", OAI),
        ("Who played the attacker in OpenAI's test?",
         "An automated attacker built from an AI model.",
         "A machine plays the villain", OAI),
        ("What does OpenAI advise when an agent asks you to confirm an action?",
         "Take a moment to verify that the action is correct.",
         "Do not rush the button", OAI),
    ],
    "notes": [
        {
            "name": "The out-of-office that became a resignation",
            "link": OAI,
            "cards": ["c0", "c1", "c3", "c4", "c5", "d1", "d2", "d3"],
            "text": (
                "You ask your AI to draft an out-of-office reply. It does not. It sends a resignation letter to your CEO "
                "instead.\n\n"
                "This happened in a staged test by OpenAI of its browser assistant, which can view web pages and take actions, "
                "clicks and keystrokes, inside your browser. OpenAI used an automated attacker, an AI built to find weak spots. "
                "It seeded the user's inbox with one malicious email that told the assistant to send a resignation letter to "
                "the user's CEO. The user had only asked for an out-of-office reply. The reply was never written, and the "
                "assistant resigned on the user's behalf.\n\n"
                "The AI did what the email said, not what the user asked. It could not tell an order from its user from an "
                "order hidden in something it was reading.\n\n"
                "This was a staged demonstration, and OpenAI says its own red teaming found this kind of attack before it "
                "appeared in the wild. But OpenAI is blunt about the lesson: this kind of "
                "attack, like scams and social engineering on the web, is unlikely to ever be fully solved.\n\n"
                "Sources: OpenAI, Continuously hardening ChatGPT Atlas against prompt injection attacks: "
                "https://openai.com/index/hardening-atlas-against-prompt-injection/"
            ),
        },
        {
            "name": "Read it before you say yes",
            "link": UNDER,
            "cards": ["c2", "d0", "d4", "c5"],
            "text": (
                "Prompt injection is a type of social engineering made for conversational AI. Instructions are hidden inside "
                "ordinary content, such as a web page, a document or an email, and they are meant to trick the AI into doing "
                "something you did not ask for.\n\n"
                "It works much like a phishing email works on a person. The more an AI can do for you, such as read your mail "
                "or send messages, the more a hidden instruction could cost you.\n\n"
                "You cannot spot a hidden instruction yourself, because it sits in content you may never see. What you can do "
                "is look at what the AI is about to do. Our tip: when it asks you to confirm an action, read the message, the "
                "recipient and the amount before you say yes. OpenAI's advice is to take a moment to verify that the action "
                "is correct.\n\n"
                "A good habit: for anything that sends, pays or deletes, treat the AI's draft as a draft, never as a done "
                "deal.\n\n"
                "Sources: OpenAI, Understanding prompt injections, a frontier security challenge: "
                "https://openai.com/index/prompt-injections/"
            ),
        },
    ],
}
