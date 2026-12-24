CJR = "https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php"
EBU = "https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste"

CHAPTER = {
    "meta": {
        "id": 'ai_search_sources',
        "order": 30,
        "title": 'AI gave you a source. Did you open it?',
        "videoId": '230-wrongSourceB-EN',
        "videoURL": None,
        "durationSeconds": 43,
        "summary": 'You ask an AI where a line comes from and it gives you a link. Is it right? In one early-2025 test, AI search tools got the source of real news passages wrong more than six times in ten. Open the link and search the page for the quote.',
    },
    "core": [
        ('You ask an AI where a line comes from and it gives you a link. How far can you trust that link?',
         'Not much: in one test, AI search tools named the wrong source more than six times in ten.',
         'Think about the study results', CJR),
        ('What did the researchers ask eight AI search tools to do?',
         'Name the article that real passages from the news came from.',
         'Think about the task given', CJR),
        ('An AI gives you a link for a line of text. What should you do?',
         "Open the link and search the page for the line. If it is not there, don't use it.",
         "Use your browser's find tool", None),
        ('What did most of the tools do more often than admit doubt?',
         'Give a wrong answer, instead of saying they were not sure.',
         'Think about admitting doubt', CJR),
        ('An AI answer cites a news article with a neat link. What does the link alone prove?',
         'Nothing until you open it: a link you have not opened is a source you have not checked.',
         'Think about what you have not done yet', EBU),
        ('You find the same words on the linked page. What does that still not prove?',
         'That the words are true: it shows only where they appear.',
         'Think about truth and location', EBU),
    ],
    "deeper": [
        ('Which group ran the test?',
         "The Tow Center at Columbia's journalism school.",
         'A university department', CJR),
        ('What details were the tools asked for?',
         'The headline and publisher of the article, plus its date and link.',
         'What a citation lists', CJR),
        ('What did the test measure?',
         "Whether tools could name a passage's source, not whether the facts were right.",
         'Think about what was being scored', CJR),
        ('How often did ChatGPT signal doubt in the test?',
         'ChatGPT signalled doubt in only 15 of its 200 answers and was wrong on 134. It never declined.',
         'Think about how often it hedged', CJR),
        ('What did a later study by public broadcasters in eighteen countries find about AI answers?',
         '31% of responses showed serious sourcing problems.',
         'Think about a percentage', EBU),
    ],
    "notes": [
        {
            "name": 'A link that looks solid',
            "link": CJR,
            "cards": ['c0', 'c1', 'c3', 'd0', 'd1', 'd2', 'd3'],
            "text": (
                'Is that link right? In that test, the source was wrong more than six times in ten.\n\n'
                "Researchers at the Tow Center, part of Columbia's journalism school, gave eight AI search tools real passages from the news. The job was to name the article each one came from, with its headline, publisher, date and link. The test measured whether the tools gave the right source, not whether the facts were right. The tools got more than 60% wrong. Most of them gave a wrong answer more often than they said they were not sure.\n\n"
                'ChatGPT, for instance, signalled doubt in only 15 of its 200 answers, was wrong on 134, and never declined to answer.\n\n'
                'One caveat: this test is older and tools change, but the check does not.\n\n'
                'Sources: Columbia Journalism Review, Tow Center, AI search has a citation problem, March 2025: https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php'
            ),
        },
        {
            "name": 'Open the link, search the quote',
            "link": EBU,
            "cards": ['c0', 'c2', 'c4', 'c5', 'd4'],
            "text": (
                "Open the link and search the page for the quote. Not there? Don't use it.\n\n"
                "Use your browser's find tool and paste a few words that stand out. If they are on the page, you have your source. If they are not, the AI may have named the wrong article or even made up the link. Don't use the quote until you have found it somewhere you can see it. This habit is our tip.\n\n"
                'A larger study by public broadcasters in eighteen countries looked at AI answers to questions about the news. It found serious sourcing problems in 31% of responses: sources that were missing, misleading or wrong. A link you have not opened is a source you have not checked, however neat it looks and however sure the answer sounds.\n\n'
                'One caveat: finding the words shows where they appear, not that they are true.\n\n'
                "Sources: EBU, AI's systemic distortion of news is consistent across languages and territories, October 2025: https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste"
            ),
        },
    ],
}
