GRAPHITE = "https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do"
CRAWL = "https://commoncrawl.org/"

CHAPTER = {
    "meta": {
        "id": 'half_new_articles',
        "order": 23,
        "title": 'Who wrote the last article you read?',
        "videoId": '223-halfNewArticlesC-EN',
        "videoURL": None,
        "durationSeconds": 39,
        "summary": 'Who wrote the last article you read? Maybe a person, maybe not. In one study of English web articles, almost none were mostly written by AI in 2020, and about half were by early 2025 and in early 2026.',
    },
    "core": [
        ('Who wrote the last article you read?',
         'Maybe a person, maybe not. In one study, about half of new English articles were mostly written by AI.',
         'The answer is not certain', GRAPHITE),
        ('In the study, how much of the writing was mostly by AI in 2020?',
         'Almost none.',
         'Before the chatbot boom', GRAPHITE),
        ('What arrived at the end of the year before the big rise?',
         'ChatGPT.',
         'A famous chatbot', GRAPHITE),
        ('How far had AI writing gone one year after ChatGPT came out?',
         'More than one new article in three was mostly written by AI.',
         'A fast climb', GRAPHITE),
        ('Where did the share stand by early 2025, and again a year later?',
         'About half of new articles, both times.',
         'The climb levelled off', GRAPHITE),
        ('How sure can you be about who wrote one article you read?',
         'Not sure: it may be a person or mostly an AI.',
         'The study counts crowds, not a single page', GRAPHITE),
    ],
    "deeper": [
        ('What is an AI detector?',
         'A program that guesses whether a text was written by a person or by an AI.',
         'It makes a judgement call', GRAPHITE),
        ('Which three detectors did the study average?',
         'Pangram, GPTZero and Copyleaks.',
         'A panel of tools', GRAPHITE),
        ('Where did the articles come from?',
         'A random sample of web addresses from Common Crawl, a public copy of the web.',
         'An open archive', CRAWL),
        ('How many web addresses did the study draw?',
         'A random sample of 55,400, filtered to English article pages. The final count is not given.',
         'A large haul', GRAPHITE),
        ('Which period did the articles cover?',
         'Articles published between January 2020 and March 2026.',
         'A long stretch of the web', GRAPHITE),
        ('What kind of article did the study leave out?',
         'Articles where a person edits an AI draft were not evaluated.',
         'The in-between cases', GRAPHITE),
    ],
    "notes": [
        {
            "name": 'Half of new articles, by one count',
            "link": GRAPHITE,
            "cards": ['c0', 'c1', 'c2', 'c3', 'c4', 'c5', 'd0', 'd1', 'd5'],
            "text": (
                'Who wrote the last article you read? Maybe a person, maybe not. In this study, about half of new articles were mostly written by AI.\n\n'
                'One study checked tens of thousands of web articles in English, year by year. In 2020, almost none were mostly written by AI. Then, at the end of 2022, came ChatGPT.\n\n'
                'One year later, AI mostly wrote more than one new article in three. By early 2025, about half. And in early 2026, still about half.\n\n'
                'To decide who wrote each article, the study used AI detectors, programs that guess whether a person or an AI wrote a text. So one caveat: a guess can be wrong, and articles that a person edits after an AI draft were not counted.\n\n'
                'Sources: Graphite, an SEO agency, AI now writes as many online articles as humans do, 15 May 2026. Three detectors averaged, about 36% at the end of 2023 and 49.9% in the first quarter of 2026: https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do. Quarterly figures: https://docs.google.com/spreadsheets/d/1EzkAbI_jvUi8UA9iYW9SRko3HmNSU2qbXu5FrQ5CjWI'
            ),
        },
        {
            "name": 'Where the articles came from',
            "link": CRAWL,
            "cards": ['d2', 'd3', 'd4'],
            "text": (
                'The articles came from a random sample of the public web, not from one news site.\n\n'
                'The study drew its pages from Common Crawl, an open collection of web pages that anyone can use. It picked web addresses at random, then kept the English pages that are articles. It started with 55,400 addresses, and it does not say how many articles were left after that.\n\n'
                'A random draw matters because it avoids choosing sites by hand. Picking only famous newspapers would show what those newspapers publish, not what is on the web as a whole. The draw covered pages from January 2020 to March 2026, so the same method could be applied to every year and the years compared.\n\n'
                'One caveat: the sample shows the open web, not the pages you in particular tend to read, which may hold far less or far more AI writing.\n\n'
                'Sources: Common Crawl, the open web archive the articles were drawn from: https://commoncrawl.org/'
            ),
        },
    ],
}
