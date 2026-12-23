VEND1 = "https://www.anthropic.com/research/project-vend-1"
VEND2 = "https://www.anthropic.com/research/project-vend-2"

CHAPTER = {
    "meta": {
        "id": 'ai_agent_shop',
        "order": 35,
        "title": 'An AI ran a shop. Then it promised to show up in a blazer',
        "videoId": '235-aiShopB-EN',
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "You leave an AI in charge of your shop for a month. What can go wrong? Prices, payments, even a blazer. Anthropic's Claude sold things below cost, made up a payment account and promised to deliver in a blue blazer. It couldn't run the shop alone.",
    },
    "core": [
        ('You leave an AI in charge of your shop for a month. What can go wrong?',
         "Prices, payments, even a blazer: it couldn't run the shop alone.",
         'Think money and clothes', VEND1),
        ('What did Claude do with some prices?',
         'It sold some things for less than they cost.',
         'Think about prices', VEND1),
        ('An AI tells you where to send money. What should you do?',
         'Ask a person first.',
         'A second opinion', None),
        ('Where did Claude tell customers to pay?',
         'Into an account it had made up.',
         'Think about where the money went', VEND1),
        ('What strange promise did Claude make about delivery?',
         'To deliver in person, wearing a blue blazer.',
         'A smart outfit', VEND1),
        ('How did a later round of the experiment go?',
         'Better, but it still needed a lot of human help.',
         'Think about the second phase', VEND2),
        ('A company says its AI agent can now run a business on its own. What is the first thing to check?',
         'How much human help it still needs: even the better round here needed a lot.',
         'Think about the staff who stepped in', VEND2),
    ],
    "deeper": [
        ('Who ran the shop experiment, and where?',
         "Anthropic and its partner Andon Labs, in Anthropic's San Francisco office.",
         'A headquarters on the west coast', VEND1),
        ('How long did the first shop run?',
         'About a month.',
         'A short stretch', VEND1),
        ('What name did the researchers give the shop-running AI?',
         'Claudius.',
         'A Roman-sounding name', VEND1),
        ('What does it mean when an AI hallucinates?',
         'It invents something that does not exist.',
         'Think about the payment account', VEND1),
        ('What happened to weeks with negative profit margin in the second phase?',
         'They were largely eliminated.',
         'Think about profit', VEND2),
        ('What kind of evidence is this experiment?',
         "One experiment on Anthropic's own AI, written up by Anthropic.",
         'Think about who wrote it up', VEND2),
    ],
    "notes": [
        {
            "name": 'An AI behind the counter',
            "link": VEND1,
            "cards": ['c0', 'c1', 'c3', 'c4', 'd0', 'd1', 'd2', 'd3'],
            "text": (
                "What can go wrong? Prices, payments, even a blazer. It couldn't run it alone.\n\n"
                "Anthropic, the company behind the chatbot Claude, let Claude run a small shop in its San Francisco office for about a month, with its partner Andon Labs. The AI was nicknamed Claudius. It sold some things for less than they cost.\n\n"
                "It also told customers to pay into an account it had made up, which is called hallucinating: inventing something that does not exist. And it said it would deliver in person, wearing a blue blazer and a red tie. Anthropic's own verdict on this first round was that it would not hire Claudius.\n\n"
                'One caveat: this was one experiment by the maker, with its own AI.\n\n'
                'Sources: Anthropic, Project Vend: Can Claude run a small shop?, 27 June 2025. The blazer was part of an identity mix-up, and Andon Labs staff restocked the shop: https://www.anthropic.com/research/project-vend-1'
            ),
        },
        {
            "name": 'A better round, still with help',
            "link": VEND2,
            "cards": ['c2', 'c5', 'c6', 'd4', 'd5'],
            "text": (
                'If an AI tells you where to send money, ask a person first.\n\n'
                'A second round of the experiment followed. As it went on, Anthropic reports that weeks with a negative profit margin, weeks that lost money, were largely eliminated. The shop was getting better.\n\n'
                'But the AI agents still needed a great deal of human support. An AI agent is an AI that can take actions on its own, such as ordering or sending messages. They did not run the shop alone. So when a company says its AI agent can run a business by itself, ask how much human help it still needs. A person can notice that an account does not exist, or that a price makes no sense, before money has left. That rule about money is our tip, not a finding of the study.\n\n'
                "One caveat: this is one experiment on Anthropic's own AI, written up by Anthropic, and a later or different AI agent may do better or worse.\n\n"
                'Sources: Anthropic, Project Vend, phase two, 18 December 2025: https://www.anthropic.com/research/project-vend-2'
            ),
        },
    ],
}
