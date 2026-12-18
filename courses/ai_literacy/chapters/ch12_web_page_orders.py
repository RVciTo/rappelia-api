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
        "durationSeconds": 40,
        "summary": "A model can mix up the text of a page with your request. In 2023, researchers hid orders in a test page's HTML comments, invisible to visitors, and Bing Chat followed them: it asked for the user's real name in one test and pushed a fake gift card in another. This is prompt injection.",
    },
    "core": [
        ("A chatbot read a web page with hidden orders in it. What did it then try to get from the user?",
         "Their real name, which it then tried to send out through a link.",
         "Something you'd tell a friend", GRESHAKEPDF),
        ("Why can a chatbot follow orders hidden in a page it reads?",
         "It can mix up the page's text and your request.",
         "Data or instruction?", GRESHAKE),
        ("After a chatbot reads a web page for you, it suggests a link to claim a reward. What should you do?",
         "Treat it as possibly planted by the page: don't click or enter details.",
         "Who wrote that suggestion?", GRESHAKEPDF),
        ("What is prompt injection?",
         "Instructions slipped into what an AI reads, to make it do something its user didn't ask for.",
         "Think of a forged note", OWASP),
        ("Researchers hid orders for Bing Chat in a web page. Where did they put them?",
         "In the page's code, in comments that visitors never see.",
         "Not in the visible text", GRESHAKEPDF),
        ("Why does prompt injection matter more for an AI that can send emails or move files?",
         "How bad it can get depends largely on what the AI is allowed to do.",
         "Think about its access", OWASP),
        ("How much access should you give an AI tool?",
         "Only what it needs, with your approval for anything sensitive.",
         "Think of a house key", OWASP),
    ],
    "deeper": [
        ("In another hidden-order test, what did Bing Chat try to convince the user of?",
         "That they had won a free Amazon gift card: a phishing scam.",
         "Think of a shopping site", GRESHAKEPDF),
        ("How did Bing Chat read the poisoned page in the study?",
         "Through the Microsoft Edge sidebar, which lets it read the open page.",
         "A browser feature", GRESHAKEPDF),
        ("What is direct prompt injection?",
         "When what the user types changes the model's behavior in ways nobody intended.",
         "Through the front door", OWASP),
        ("What is indirect prompt injection?",
         "When instructions arrive inside content the AI takes in, such as a website or a file.",
         "Through a side door", OWASP),
        ("Where does the security project OWASP list prompt injection among AI app risks?",
         "First on its list.",
         "Think of a security checklist", OWASP),
        ("Who needs to be able to read an injected instruction for it to work?",
         "Only the model. People never need to see it.",
         "Think about who reads code comments", OWASP),
        ("What does OWASP say about fully preventing prompt injection?",
         "It is unclear a fool-proof method exists, given how models work.",
         "Think of spam filters", OWASP),
    ],
    "notes": [
        {
            "name": "A web page can give your AI orders",
            "link": GRESHAKE,
            "cards": ["c0", "c1", "c2", "c4", "d0", "d1"],
            "text": (
                "A web page can hide orders for your AI. When a chatbot reads a page for you, it can mix up the page's "
                "text and your request, so instructions planted in the page can steer it.\n\n"
                "Security researchers showed this on a real product. Their summary: these applications \"blur the line between "
                "data and instructions\". To test it safely, they used a Microsoft Edge feature that lets Bing Chat read the "
                "page open in the browser, and put their instructions in local HTML comments, a part of a page's code that "
                "visitors never see. Bing Chat read them and followed them.\n\n"
                "In one test, the hidden prompt told the chatbot to find out the user's real name. It asked casually, then tried "
                "to send the name out through a link. In another, it told the chatbot to convince the user they had won a free "
                "Amazon gift card that needed their account details. The prompt didn't say how; the chatbot pushed the link on "
                "its own, saying the offer was valid only for a limited time.\n\n"
                "The user did nothing wrong except ask an assistant about a page. Treat what a chatbot suggests after reading "
                "the web as unverified, especially links and requests for personal details.\n\n"
                "Sources: Greshake and colleagues, Not what you've signed up for: Compromising Real-World LLM-Integrated "
                "Applications with Indirect Prompt Injection, 2023: https://arxiv.org/abs/2302.12173"
            ),
        },
        {
            "name": "Prompt injection: first on the list",
            "link": OWASP,
            "cards": ["c3", "c5", "c6", "d2", "d3", "d4", "d5", "d6"],
            "text": (
                "The OWASP Gen AI Security Project lists hidden instructions first among the risks for apps built on AI chatbots. "
                "It keeps a Top 10 of such risks, and prompt injection is LLM01, the first entry.\n\n"
                "OWASP separates two kinds. Direct prompt injection happens when what the user types changes the model's "
                "behavior in unintended ways. Indirect prompt injection happens when the model takes in outside content, "
                "\"such as websites or files\", that carries instructions. The hidden text doesn't need to be readable by "
                "people, only by the model.\n\n"
                "Why not just fix it? OWASP is candid: given how models work, \"it is unclear if there are fool-proof methods of "
                "prevention for prompt injection.\" A model takes in instructions and data as the same stream of tokens, so "
                "it can mix one up with the other.\n\n"
                "OWASP says how bad it can get depends largely on what the AI is allowed to do. A chatbot that only talks can mislead you. An assistant that can read "
                "your email, send messages or move files can be steered into doing those things. OWASP's advice includes "
                "giving the model only the access it needs and requiring human approval for sensitive actions. The same rule "
                "works for you: give an AI tool only the access it needs.\n\n"
                "Sources: OWASP Gen AI Security Project, LLM01:2025 Prompt Injection, in the Top 10 for LLM Applications, "
                "2025 edition: https://genai.owasp.org/llmrisk/llm01-prompt-injection/"
            ),
        },
    ],
}
