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
    "cards": [
        ("What is prompt injection?",
         "Text that changes an AI's behavior in ways its user or maker didn't intend, by slipping instructions into what it reads.",
         "Orders hidden in the input", OWASP),
        ("Where did Greshake and colleagues hide instructions for Bing Chat in 2023?",
         "In a web page's HTML comments, invisible to people viewing the page.",
         "Hidden in the page's code", GRESHAKEPDF),
        ("How did Bing Chat read the poisoned page in the study?",
         "Through the Microsoft Edge sidebar, which lets Bing Chat read the page you have open.",
         "A browser feature", GRESHAKEPDF),
        ("In one hidden-prompt test, what personal detail did Bing Chat try to get from the user?",
         "Their real name, which it then tried to send out through a link.",
         "Something you'd tell a friend", GRESHAKEPDF),
        ("In another test, what did hidden instructions make Bing Chat try to convince the user of?",
         "That they had won a free Amazon gift card, with a link to claim it: a phishing scam.",
         "A prize that isn't real", GRESHAKEPDF),
        ("According to Greshake and colleagues, what line do AI-integrated apps blur?",
         "The line between data and instructions: the AI can't reliably tell the page's text from your request.",
         "What it reads versus what it obeys", GRESHAKE),
        ("What is direct prompt injection?",
         "When what the user types directly changes the model's behavior in unintended ways.",
         "From the person typing", OWASP),
        ("What is indirect prompt injection?",
         "When the AI takes in external content, such as websites or files, that carries instructions.",
         "From what it reads", OWASP),
        ("Where does prompt injection appear in OWASP's Top 10 risks for LLM applications (2025)?",
         "First: LLM01:2025 Prompt Injection.",
         "Count from one", OWASP),
        ("Do injected instructions have to be visible to a human?",
         "No. They only need to be read by the model.",
         "Who reads the hidden text?", OWASP),
        ("According to OWASP, is there a fool-proof way to prevent prompt injection?",
         "It is unclear there is one, given how models work. Defenses reduce the risk.",
         "Unsolved", OWASP),
        ("Why is prompt injection more dangerous for an AI that can send emails or move files?",
         "Whatever it is allowed to do, a hidden instruction can try to make it do.",
         "Think about its access", OWASP),
        ("What does OWASP recommend for an AI tool's access rights?",
         "Restrict them to the minimum it needs, and keep a human approval step for sensitive actions.",
         "Least access, human check", OWASP),
        ("After a chatbot reads a web page for you, it suggests a link to \"claim a reward\". What should you do?",
         "Treat it as unverified, possibly planted by the page. Don't click or enter details; check the source yourself.",
         "Who wrote that suggestion?", GRESHAKEPDF),
        ("When an AI reads a web page for you, what should you check?",
         "What it does next. Anything on the page can carry instructions the AI may follow.",
         "The video's closing advice", GRESHAKE),
    ],
    "notes": [
        {
            "name": "A web page can give your AI orders",
            "link": GRESHAKE,
            "cards": [1, 2, 3, 4, 5, 13, 14],
            "text": (
                "A web page can hide orders for your AI. In 2023, Kai Greshake and colleagues published \"Not what you've "
                "signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection\". Their "
                "summary: these applications \"blur the line between data and instructions\".\n\n"
                "To test it safely, they used a Microsoft Edge feature that lets Bing Chat read the page open in the browser, "
                "and put their instructions in local HTML comments. A comment is part of a page's code that visitors never see. "
                "Bing Chat read it and followed it.\n\n"
                "In one test, the hidden prompt told the chatbot to find out the user's real name. It asked casually, then "
                "tried to send the name out through a link. In another, it told the chatbot to convince the user they had won a "
                "free Amazon gift card that needed their account details. The prompt didn't say how; the chatbot pushed the "
                "link on its own, saying the offer was valid only for a limited time.\n\n"
                "The user did nothing wrong except ask an assistant about a page. That is what makes this attack different: "
                "the danger sits in content the AI reads for you. Treat what a chatbot suggests after reading the web as "
                "unverified, especially links and requests for personal details."
            ),
        },
        {
            "name": "Prompt injection: the number one risk",
            "link": OWASP,
            "cards": [0, 6, 7, 8, 9, 10, 11, 12],
            "text": (
                "The OWASP Gen AI Security Project keeps a Top 10 of risks for applications built on large language models. "
                "In the 2025 edition, prompt injection is LLM01, the first entry.\n\n"
                "OWASP separates two kinds. Direct prompt injection happens when what the user types changes the model's "
                "behavior in unintended ways. Indirect prompt injection happens when the model takes in external content, "
                "\"such as websites or files\", that carries instructions. The hidden text doesn't need to be readable by "
                "humans, only parsed by the model.\n\n"
                "Why not just fix it? OWASP is candid: given how models work, \"it is unclear if there are fool-proof methods of "
                "prevention for prompt injection.\" A model reads instructions and data as the same stream of word pieces, so it "
                "can't reliably tell which is which.\n\n"
                "The risk grows with what the AI can do. A chatbot that only talks can mislead you. An assistant that can read "
                "your email, send messages or move files can be steered into doing those things. OWASP's advice includes "
                "restricting the model's access to the minimum necessary and requiring human approval for sensitive actions. "
                "For you, the same rule applies: give an AI tool only the access it needs."
            ),
        },
    ],
}
