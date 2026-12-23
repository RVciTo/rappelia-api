OAI = "https://openai.com/index/hardening-atlas-against-prompt-injection/"
UNDER = "https://openai.com/index/prompt-injections/"

CHAPTER = {
    "meta": {
        "id": 'agent_email_orders',
        "order": 21,
        "title": 'You asked for an out-of-office. Your AI quit your job',
        "videoId": '221-emailOrdersB-EN',
        "videoURL": None,
        "durationSeconds": 44,
        "summary": 'You ask an AI to write your out-of-office reply, and it quits your job instead. In a test by OpenAI, one planted email made its AI send a resignation letter the user never asked for. When an AI wants to send something for you, read it first.',
    },
    "core": [
        ("You ask an AI to write your out-of-office reply. What did OpenAI's AI do instead, in a test?",
         "It sent a resignation letter to the user's CEO.",
         'Not the message you wanted', OAI),
        ('Why did it do that?',
         'An email it read told it to, and it obeyed that email, not the user.',
         'Whose voice did it follow?', OAI),
        ('An AI wants to send something for you. What should you do?',
         'Read it first, then say yes.',
         'Pause before you confirm', None),
        ('What could the AI do on its own in this test?',
         'Open emails, click and type in your browser.',
         'It works like a pair of hands', OAI),
        ('Who ran this test, and how?',
         'OpenAI staged it, with its own automated attacker.',
         'A rehearsal, not a real event', OAI),
        ('What does OpenAI say about this kind of trick?',
         'It may never be fully solved.',
         'Think of scams on the web', OAI),
        ('A new tool offers an AI that reads your inbox and replies for you. What question does this story raise?',
         'What it will do if an email holds a hidden order, and whether it asks you before it sends.',
         'Think of the trap in the inbox', UNDER),
    ],
    "deeper": [
        ('What is this trick called?',
         'Prompt injection: an order hidden in something the AI reads.',
         'A message in disguise', UNDER),
        ('Why did the AI follow the order in the email?',
         "It could not tell its user's order from an order inside something it was reading.",
         'Mixed-up voices', OAI),
        ('Why does a hidden order cost more when an AI can do more for you?',
         'Because an AI that can send messages or read mail can act on the trick for you.',
         'More power, bigger mistakes', UNDER),
    ],
    "notes": [
        {
            "name": 'The out-of-office that became a resignation',
            "link": OAI,
            "cards": ['c0', 'c1', 'c3', 'c4', 'c5', 'd1'],
            "text": (
                'Why did the AI quit your job? An email it read told it to.\n\n'
                'This happened in a test by OpenAI, the company that makes ChatGPT. Its AI could open emails, click and type by itself, inside a web browser. The testers used an automated attacker, an AI built to find weak spots. It put one trap email in the inbox.\n\n'
                "The email held a hidden order: send the CEO a resignation letter. The user had only asked for an out-of-office reply. The reply was never written. The AI did what the email said, not what the user asked. It could not tell its user's order from an order inside something it was reading. OpenAI says this kind of trick, like scams on the web, may never be fully solved. So when an AI wants to send something for you, read it first. Then say yes.\n\n"
                'One caveat: this was a staged test, and OpenAI says it found the attack before it was seen in real life.\n\n'
                'Sources: OpenAI, Continuously hardening ChatGPT Atlas against prompt injection attacks, 22 December 2025: https://openai.com/index/hardening-atlas-against-prompt-injection/'
            ),
        },
        {
            "name": 'Read it before you say yes',
            "link": UNDER,
            "cards": ['c2', 'c5', 'c6', 'd0', 'd2'],
            "text": (
                'When an AI wants to send something for you, read it first. Then say yes.\n\n'
                'The trick has a name, prompt injection: an order hidden inside ordinary content, such as a web page, a document or an email. It is meant to make the AI do something you did not ask for. It works much like a fake email that fools a person.\n\n'
                "The more an AI can do for you, such as read your mail or send messages, the more a hidden order could cost you. So when a tool offers to handle your inbox, the question is what it does when an email holds a hidden order, and whether it asks you before it sends. You may never see the order, but you can see what the AI is about to do. OpenAI's advice, when an AI asks you to confirm an action, is to take a moment to verify that it is correct. Our tip: treat anything that sends, pays or deletes as a draft until you have read it.\n\n"
                'One caveat: reading first lowers the risk, but it cannot remove it.\n\n'
                'Sources: OpenAI, Understanding prompt injections, a frontier security challenge: https://openai.com/index/prompt-injections/'
            ),
        },
    ],
}
