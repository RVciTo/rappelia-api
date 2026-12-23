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
         'Maybe a person, maybe not: a large share of new articles are now mostly written by AI.',
         'Think of a coin toss', GRAPHITE),
        ('In the study, how much of the writing was mostly by AI in 2020?',
         'Almost none.',
         'Before the chatbot boom', GRAPHITE),
        ('What came out at the end of 2022, just before the big rise?',
         'ChatGPT.',
         'A famous chatbot', GRAPHITE),
        ('How far had AI writing gone one year after ChatGPT came out?',
         'More than one new article in three was mostly written by AI.',
         'A fast climb', GRAPHITE),
        ('What happened to the share between early 2025 and early 2026?',
         'It held steady at about half of new articles.',
         'Compare the start and end of that stretch', GRAPHITE),
        ('A website says that half the web is now written by AI. Which articles did the study behind such figures cover?',
         'English web articles only, not the whole web.',
         'Think about the language', GRAPHITE),
        ('A detector flags an article you read as written by AI. How much does that settle?',
         'Not much: a detector makes a guess, and its guess can be wrong.',
         'Think about how the study judged authorship', GRAPHITE),
    ],
    "deeper": [
        ('What is an AI detector?',
         'A program that guesses whether a text was written by a person or by an AI.',
         'A kind of software tool', GRAPHITE),
        ('Which three detectors did the study average?',
         'Pangram, GPTZero and Copyleaks.',
         'Brand names of checking tools', GRAPHITE),
        ('Where did the articles come from?',
         'A random sample of web addresses from Common Crawl, a public copy of the web.',
         'An open archive', CRAWL),
        ('How many articles did the study classify?',
         'About 55,400 web addresses sampled at random, each checked to be an English article.',
         'Think about the sample size', GRAPHITE),
        ('Which period did the articles cover?',
         'Articles published between January 2020 and March 2026.',
         'Starts before ChatGPT', GRAPHITE),
        ('Which kind of article did the study not test its detectors on?',
         'Articles where a person edits an AI draft.',
         'Think about mixed human and AI work', GRAPHITE),
    ],
    "notes": [
        {
            "name": 'Half of new articles, by one count',
            "link": GRAPHITE,
            "cards": ['c0', 'c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'd0', 'd1', 'd5'],
            "text": (
                'Who wrote the last article you read? Maybe a person, maybe not. In this study, about half of new articles were mostly written by AI.\n\n'
                'One study checked tens of thousands of web articles in English, year by year. In 2020, almost none were mostly written by AI. Then, at the end of 2022, came ChatGPT. One year later, AI mostly wrote more than one new article in three. By early 2025, about half. And in early 2026, still about half.\n\n'
                'To decide who wrote each article, the study used AI detectors, programs that guess whether a person or an AI wrote a text. It averaged three of them: Pangram, GPTZero and Copyleaks. A guess can be wrong, so one flagged article settles little, and a claim like "half the web is AI" stretches one study of English articles.\n\n'
                'One caveat: some people have an AI write a first draft and then edit it. Those articles stayed in the sample, but nobody tested how well the detectors judge them.\n\n'
                'Sources: Graphite, an SEO agency, AI now writes as many online articles as humans do, 15 May 2026. Three detectors averaged, about 36% at the end of 2023 and 49.9% in the first quarter of 2026: https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do. Quarterly figures: https://docs.google.com/spreadsheets/d/1EzkAbI_jvUi8UA9iYW9SRko3HmNSU2qbXu5FrQ5CjWI'
            ),
        },
        {
            "name": 'Where the articles came from',
            "link": CRAWL,
            "cards": ['d2', 'd3', 'd4'],
            "text": (
                'The articles came from a random sample of the public web, not from one news site.\n\n'
                'The study drew its pages from Common Crawl, an open collection of web pages that anyone can use. It took about 55,400 web addresses sampled at random, each checked to be an English article, and its detectors judged all of them.\n\n'
                'A random draw matters because it avoids choosing sites by hand. Picking only famous newspapers would show what those newspapers publish, not what is on the web as a whole. The draw covered pages from January 2020 to March 2026, so the same method could be applied to every year and the years compared.\n\n'
                'One caveat: the sample shows the open web, not the pages you in particular tend to read, which may hold far less or far more AI writing.\n\n'
                'Sources: Common Crawl, the open web archive the articles were drawn from: https://commoncrawl.org/. Sample size and method: Graphite, 15 May 2026, https://graphite.io/five-percent/ai-now-writes-as-many-online-articles-as-humans-do'
            ),
        },
    ],
}
