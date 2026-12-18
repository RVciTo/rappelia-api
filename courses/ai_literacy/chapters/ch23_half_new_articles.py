GRAPHITE = "https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do"
CRAWL = "https://commoncrawl.org/"

CHAPTER = {
    "meta": {
        "id": "half_new_articles",
        "order": 23,
        "title": "Did a person write that article?",
        "videoId": "223-halfNewArticlesB-EN",
        "videoURL": None,
        "durationSeconds": 46,
        "summary": "In one study of tens of thousands of English web articles, about half of the newest ones were mostly written by AI. The count comes from AI detectors, which can be wrong. To check an article, search for the name at the top, and look for a second article if you find no trail.",
    },
    "core": [
        ("You just read an article online. How likely is it that a person wrote it?",
         "In one study, about half of the newest English articles were mostly written by AI.",
         "Toss a coin", GRAPHITE),
        ("Where does that count come from?",
         "From AI detectors: programs that make a guess about who wrote a text, and can be wrong.",
         "Weather forecasts also miss", GRAPHITE),
        ("What can you do about a doubtful article?",
         "Copy the name at the top and search for it. If there is no trail, find a second article first.",
         "Start with the byline", GRAPHITE),
        ("How many articles did the study check?",
         "About 55,400 English articles.",
         "A big sample", GRAPHITE),
        ("What do you have that is better than a detector?",
         "The name at the top of the article. Search for it.",
         "Look at the top of the page", GRAPHITE),
        ("How has the AI-written share moved in the last year or so?",
         "It has stayed near 50%, not climbing.",
         "A plateau", GRAPHITE),
    ],
    "deeper": [
        ("Which three detectors did the study average?",
         "Pangram, GPTZero and Copyleaks.",
         "A panel of tools", GRAPHITE),
        ("Where did the articles come from?",
         "A random sample of web addresses from Common Crawl.",
         "A public copy of the web", CRAWL),
        ("Which period did the articles cover?",
         "Articles published between January 2020 and March 2026.",
         "A long stretch of the web", GRAPHITE),
        ("What share was judged mostly AI-written in the first three months of 2026?",
         "49.9%, close to the human-written share.",
         "A near tie", GRAPHITE),
        ("What kind of article did the study leave out?",
         "Articles where a person edits an AI draft were not evaluated.",
         "The in-between cases", GRAPHITE),
        ("Why should you not treat the detector count as exact?",
         "There is considerable disagreement about how accurate AI detection algorithms are.",
         "Experts argue about it", GRAPHITE),
    ],
    "notes": [
        {
            "name": "Half of new articles, by one count",
            "link": GRAPHITE,
            "cards": ["c0", "c1", "c3", "c5", "d0", "d2", "d3", "d4", "d5"],
            "text": (
                "You read an article online and wonder whether a person wrote it. A study by the company Graphite looked at "
                "exactly that.\n\n"
                "It sampled about 55,400 English-language article pages, published over a period of several years, and "
                "ran three AI detectors on each. Of the newest articles, about half were judged to be primarily AI-generated: "
                "49.9% in the latest quarter measured, which is close to the human-written share. The proportion has "
                "stayed near 50% for the last five quarters, so it is not still climbing.\n\n"
                "The count has limits. It comes from AI detectors, which guess who wrote a text, and there is considerable "
                "disagreement about how accurate they are. Articles where a person edits an AI draft were not evaluated, and "
                "the study is one company's work.\n\n"
                "So read the number as a sign of the times rather than an exact measure. Plenty of what you read online may "
                "have been written by a machine.\n\n"
                "Sources: Graphite, AI now writes as many online articles as humans do, 15 May 2026, articles from January 2020 to March 2026: "
                "https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do"
            ),
        },
        {
            "name": "Better than a detector: the name at the top",
            "link": CRAWL,
            "cards": ["c2", "c4", "d1"],
            "text": (
                "A detector gives a guess. You can do something better in less than a minute.\n\n"
                "Look at the name at the top of the article. Copy it and search for it. A real writer usually leaves a trail: "
                "other articles, a profile, a page on the outlet's own site. If you find the trail, you know where to place "
                "the article. If you find nothing, that is a warning, not a verdict.\n\n"
                "When there is no trail, look for a second article on the same subject from a source you can place, and "
                "compare. If the claim appears only in the first one, hold back before you believe or share it.\n\n"
                "The study itself drew its articles from Common Crawl, an open collection of web pages. It shows how much "
                "of the open web can now be written by machines, which is why a habit of checking beats a one-time worry.\n\n"
                "Sources: Common Crawl, the open web archive the articles were drawn from: https://commoncrawl.org/"
            ),
        },
    ],
}
