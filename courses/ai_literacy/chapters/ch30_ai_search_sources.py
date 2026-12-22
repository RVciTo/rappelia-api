NIEMAN = "https://www.niemanlab.org/2025/03/ai-search-engines-fail-to-produce-accurate-citations-in-over-60-of-tests/"
CJR = "https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php"
EBU = "https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste"

CHAPTER = {
    "meta": {
        "id": "ai_search_sources",
        "order": 30,
        "title": "AI gave you a source. Did you open it?",
        "videoId": "230-wrongSourceB-EN",
        "videoURL": None,
        "durationSeconds": 43,
        "summary": "You ask an AI where a quote comes from and it gives you a link that looks solid. In one early-2025 test, eight AI search tools were given real news passages and asked to name the article; they got more than 60% wrong. Open the link and search the page for the quote: not there, don't use it.",
    },
    "core": [
        ("You ask an AI where a line comes from and it gives you a link that looks solid. How far can you trust it?",
         "Not far: in a test, AI search tools got the source wrong more than 60% of the time.",
         "A confident answer", CJR),
        ("What did the researchers ask eight AI search tools to do?",
         "Name the article that real passages from the news came from.",
         "Trace a sentence home", CJR),
        ("An AI gives you a link for a line of text. What should you do?",
         "Open the link and search the page for the line. If it is not there, don't use it.",
         "Use your browser's find tool", None),
        ("How often did the tools get it wrong, taken together?",
         "More than 60% of the time.",
         "More misses than hits", CJR),
        ("What did most of the tools do more often than admit doubt?",
         "Give a wrong answer, instead of saying they were not sure.",
         "Confidence beats caution", CJR),
        ("The test dates from a while ago and tools change. What stays the same?",
         "The check: open the link and look for the text.",
         "A habit, not a gadget", CJR),
    ],
    "deeper": [
        ("Which group ran the test?",
         "The Tow Center at Columbia's journalism school, published in Columbia Journalism Review.",
         "A university department", CJR),
        ("What details were the tools asked for?",
         "The headline and publisher of the article, plus its date and link.",
         "Details of a news story", CJR),
        ("What did the test measure?",
         "Whether tools could attribute a passage to its source, not whether the facts were right.",
         "Credit, not truth", CJR),
        ("How often did ChatGPT hedge when its citation was wrong?",
         "It used hedging language in only 15 of its 134 incorrect citations.",
         "A reluctant admission", NIEMAN),
        ("What did a later study by public broadcasters in eighteen countries find about AI answers?",
         "31% of responses showed serious sourcing problems.",
         "A bigger test across borders", EBU),
    ],
    "notes": [
        {
            "name": "A link that looks solid",
            "link": CJR,
            "cards": ["c0", "c1", "c3", "c4", "c5", "d0", "d1", "d2", "d3"],
            "text": (
                "You ask an AI where a quote comes from. It names an article and gives you a link. It looks solid, so you "
                "trust it. Should you?\n\n"
                "Researchers at the Tow Center, part of Columbia's journalism school, gave eight AI search tools excerpts of "
                "real news articles and asked each one for the headline, the original publisher, the publication date and the "
                "link. Together, the tools gave incorrect answers to more than 60% of the queries. Most of them were more "
                "likely to give a wrong answer than to admit a limit. ChatGPT, for instance, used hedging language in only 15 "
                "of its 134 incorrect citations.\n\n"
                "The test checks attribution, not whether the facts are right. And it dates from early in that year, when the "
                "tools were different from today's. But the weakness it exposes, a confident answer that is wrong, has not "
                "gone away, and a source you have not opened is a source you have not checked. The same weakness can hit "
                "any tool that sounds sure of itself.\n\n"
                "Sources: Columbia Journalism Review, Tow Center, AI search has a citation problem, March 2025: "
                "https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php. "
                "Nieman Lab, for the ChatGPT figure: https://www.niemanlab.org/2025/03/ai-search-engines-fail-to-produce-accurate-citations-in-over-60-of-tests/"
            ),
        },
        {
            "name": "Open the link, search the quote",
            "link": EBU,
            "cards": ["c2", "d4", "c0"],
            "text": (
                "The fix is quick, and it is our tip. When an AI gives you a source for a quote or a fact, do not stop at the link. Open it, then "
                "search the page for the words you were given. Use your browser's find function and paste a distinctive phrase.\n\n"
                "If the words are on the page, you have your source. If they are not, the AI may have named the wrong article, "
                "or even invented the link. Don't use the quote until you have found it somewhere you can see it.\n\n"
                "A larger test by public broadcasters in eighteen countries points the same way. Looking at AI answers to "
                "questions about the news, it found that 31% of responses showed serious sourcing problems: missing, "
                "misleading or incorrect attributions.\n\n"
                "A source you have opened yourself is worth more than a hundred links you took on trust. Make the check a "
                "habit with every answer that matters, and treat any link you cannot open as a missing source.\n\n"
                "Sources: EBU, AI's systemic distortion of news is consistent across languages and territories, October 2025: "
                "https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste"
            ),
        },
    ],
}
