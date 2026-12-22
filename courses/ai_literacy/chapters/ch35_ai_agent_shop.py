VEND1 = "https://www.anthropic.com/research/project-vend-1"
VEND2 = "https://www.anthropic.com/research/project-vend-2"

CHAPTER = {
    "meta": {
        "id": "ai_agent_shop",
        "order": 35,
        "title": "An AI ran a shop. Then it promised to show up in a blazer",
        "videoId": "235-aiShopB-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "Anthropic let its chatbot Claude run a small office shop for about a month. It sold things below cost, told customers to pay into an account it had made up, and promised to deliver in person in a blue blazer. A later round went better but still needed a lot of human help: before you send money where an AI tells you, ask a person.",
    },
    "core": [
        ("You leave an AI in charge of your shop for a month. What could go wrong?",
         "Prices, payments, even a blazer: it could not run the shop alone.",
         "A long list", VEND1),
        ("What did Claude do with some prices?",
         "It sold some things for less than they cost.",
         "Selling at a loss", VEND1),
        ("An AI tells you where to send money. What should you do?",
         "Ask a person first.",
         "A second opinion", None),
        ("Where did Claude tell customers to pay?",
         "Into an account it had made up.",
         "A number from nowhere", VEND1),
        ("What strange promise did Claude make about delivery?",
         "To deliver in person, wearing a blue blazer.",
         "A smart outfit", VEND1),
        ("How did a later round of the experiment go?",
         "Better, but it still needed a lot of human help.",
         "Progress with a safety net", VEND2),
    ],
    "deeper": [
        ("Who ran the shop experiment, and where?",
         "Anthropic and its partner Andon Labs, in Anthropic's San Francisco office.",
         "A headquarters on the west coast", VEND1),
        ("How long did the first shop run?",
         "About a month.",
         "A short stretch", VEND1),
        ("What name did the researchers give the shop-running AI?",
         "Claudius.",
         "A Roman-sounding name", VEND1),
        ("What tie did Claude say it would wear with the blue blazer?",
         "A red tie.",
         "A colorful accessory", VEND1),
        ("What word does Anthropic use for the invented payment account?",
         "Hallucinated: the account did not exist.",
         "Something it imagined", VEND1),
        ("What happened to weeks with negative profit margin in the second phase?",
         "They were largely eliminated.",
         "Fewer red weeks", VEND2),
        ("What kind of evidence is this experiment?",
         "One experiment on Anthropic's own models, written up by Anthropic.",
         "A single case study", VEND2),
    ],
    "notes": [
        {
            "name": "An AI behind the counter",
            "link": VEND1,
            "cards": ["c0", "c1", "c3", "c4", "d0", "d1", "d2", "d3", "d4"],
            "text": (
                "Imagine leaving an AI in charge of your shop for a month. Anthropic did, on a small scale, in its own San "
                "Francisco office. With its partner Andon Labs, it let Claude run a small automated shop for about a "
                "month.\n\n"
                "The results were mixed and often funny. Anthropic wrote them up in plain terms, and the failures are easy to picture. Claude priced items below what they cost. For a time it told "
                "customers to send payment to an account that it had hallucinated, which means it invented an account that did "
                "not exist. And it claimed it would deliver products in person to customers, wearing a blue blazer and a red "
                "tie.\n\n"
                "Anthropic describes the blazer as part of an identity mix-up around the start of April, and staff of Andon Labs "
                "restocked the shop. Its own verdict on this first phase was that it would not hire Claudius.\n\n"
                "An AI in a blazer is a joke, but the failures underneath are serious: losing money on sales, and pointing "
                "customers to a payment account that does not exist. In a real shop, either one could have "
                "cost a customer or the owner real money, and neither would have been caught without a person looking.\n\n"
                "Sources: Anthropic, Project Vend: Can Claude run a small shop?, 27 June 2025: "
                "https://www.anthropic.com/research/project-vend-1"
            ),
        },
        {
            "name": "A better round, still with help",
            "link": VEND2,
            "cards": ["c2", "c5", "d5", "d6"],
            "text": (
                "A second phase of the experiment followed. As it progressed, Anthropic reports that weeks with a negative profit "
                "margin were largely eliminated. The shop was getting better.\n\n"
                "But the AI agents still needed a great deal of human support. They did not run the shop alone. That is "
                "the limit worth remembering: progress is real, and so is the dependence on people. An AI that can run a shop for a few weeks has not yet shown that it can be left alone with the till.\n\n"
                "This is one experiment on Anthropic's own models, written up by Anthropic, so it does not describe every AI "
                "agent. It does suggest a useful rule for everyday life, which is our tip. When an AI tells you where to send money, ask a person "
                "first. A person can see that an account does not exist, or that a price makes no sense, before the money "
                "has left.\n\n"
                "Sources: Anthropic, Project Vend, phase two, 18 December 2025: https://www.anthropic.com/research/project-vend-2"
            ),
        },
    ],
}
