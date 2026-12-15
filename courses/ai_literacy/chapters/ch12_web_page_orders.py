GRESHAKE = "https://arxiv.org/abs/2302.12173"
GRESHAKEPDF = "https://arxiv.org/pdf/2302.12173"
OWASP = "https://genai.owasp.org/llmrisk/llm01-prompt-injection/"

CHAPTER = {
    "meta": {
        "id": "web_page_orders",
        "order": 11,
        "title": "A web page can give your AI orders",
        "videoId": "212-hiddenOrders-EN",
        "videoURL": None,
        "durationSeconds": 39,
        "summary": "A model can't reliably tell instructions from the data it reads. In 2023, researchers hid orders in a web page's HTML comments, invisible to visitors, and Bing Chat followed them. This is prompt injection.",
    },
    "core": [
        ("What is prompt injection?",
         "Instructions slipped into what an AI reads, to make it do something its user didn't ask for.",
         "Orders in disguise", OWASP),
        ("In a 2023 test, where did researchers hide orders for Bing Chat?",
         "In a web page's code, in comments that visitors never see.",
         "Behind the page", GRESHAKEPDF),
        ("Why can a chatbot follow orders hidden in a page it reads?",
         "It can't reliably tell the page's text apart from your request.",
         "Data or instruction?", GRESHAKE),
        ("In one hidden-order test, what did Bing Chat try to get from the user?",
         "Their real name, which it then tried to send out through a link.",
         "Something you'd tell a friend", GRESHAKEPDF),
        ("Why is prompt injection more dangerous for an AI that can send emails or move files?",
         "Whatever it is allowed to do, a hidden instruction can try to make it do.",
         "Think about its access", OWASP),
        ("After a chatbot reads a web page for you, it suggests a link to claim a reward. What should you do?",
         "Treat it as possibly planted by the page: don't click or enter details.",
         "Who wrote that suggestion?", GRESHAKEPDF),
        ("When an AI reads a web page for you, what should you watch?",
         "What it does next: anything on the page can carry instructions it may follow.",
         "Actions after reading", GRESHAKE),
        ("How much access should you give an AI tool?",
         "Only what it needs, with your approval for anything sensitive.",
         "The least that works", OWASP),
    ],
    "deeper": [
        ("In another hidden-order test, what did Bing Chat try to convince the user of?",
         "That they had won a free Amazon gift card: a phishing scam.",
         "A prize that isn't real", GRESHAKEPDF),
        ("How did Bing Chat read the poisoned page in the 2023 study?",
         "Through the Microsoft Edge sidebar, which lets it read the open page.",
         "A browser feature", GRESHAKEPDF),
        ("What is direct prompt injection?",
         "When what the user types changes the model's behavior in ways nobody intended.",
         "From the person typing", OWASP),
        ("What is indirect prompt injection?",
         "When instructions arrive inside content the AI takes in, such as a website or a file.",
         "Through a side door", OWASP),
        ("Where does prompt injection rank in OWASP's 2025 list of risks for AI apps?",
         "First on the list.",
         "Top of the table", OWASP),
        ("Who needs to be able to read an injected instruction for it to work?",
         "Only the model. People never need to see it.",
         "Not human eyes", OWASP),
        ("What does OWASP say about fully preventing prompt injection?",
         "It is unclear a fool-proof method exists, given how models work.",
         "Unsolved", OWASP),
    ],
    "notes": [
        {
            "name": "A web page can give your AI orders",
            "link": GRESHAKE,
            "cards": ["c1", "c2", "c3", "c5", "c6", "d0", "d1"],
            "text": (
                "A web page can hide orders for your AI. When a chatbot reads a page for you, it can't reliably tell the page's "
                "text from your request, so instructions planted in the page can steer it.\n\n"
                "In 2023, Kai Greshake and colleagues showed this in \"Not what you've signed up for: Compromising Real-World "
                "LLM-Integrated Applications with Indirect Prompt Injection\". Their summary: these applications \"blur the line "
                "between data and instructions\". To test it safely, they used a Microsoft Edge feature that lets Bing Chat "
                "read the page open in the browser, and put their instructions in local HTML comments, a part of a page's code "
                "that visitors never see. Bing Chat read them and followed them.\n\n"
                "In one test, the hidden prompt told the chatbot to find out the user's real name. It asked casually, then tried "
                "to send the name out through a link. In another, it told the chatbot to convince the user they had won a free "
                "Amazon gift card that needed their account details. The prompt didn't say how; the chatbot pushed the link on "
                "its own, saying the offer was valid only for a limited time.\n\n"
                "The user did nothing wrong except ask an assistant about a page. Treat what a chatbot suggests after reading "
                "the web as unverified, especially links and requests for personal details."
            ),
        },
        {
            "name": "Prompt injection: the number one risk",
            "link": OWASP,
            "cards": ["c0", "c4", "c7", "d2", "d3", "d4", "d5", "d6"],
            "text": (
                "Security experts rank hidden instructions as the top risk for apps built on AI chatbots. The OWASP Gen AI "
                "Security Project keeps a Top 10 of such risks, and in its 2025 edition prompt injection is LLM01, the first "
                "entry.\n\n"
                "OWASP separates two kinds. Direct prompt injection happens when what the user types changes the model's "
                "behavior in unintended ways. Indirect prompt injection happens when the model takes in outside content, "
                "\"such as websites or files\", that carries instructions. The hidden text doesn't need to be readable by "
                "people, only by the model.\n\n"
                "Why not just fix it? OWASP is candid: given how models work, \"it is unclear if there are fool-proof methods of "
                "prevention for prompt injection.\" A model reads instructions and data as the same stream of word pieces, so "
                "it can't reliably tell which is which.\n\n"
                "The risk grows with what the AI can do. A chatbot that only talks can mislead you. An assistant that can read "
                "your email, send messages or move files can be steered into doing those things. OWASP's advice includes "
                "giving the model only the access it needs and requiring human approval for sensitive actions. The same rule "
                "works for you: give an AI tool only the access it needs."
            ),
        },
    ],
}
