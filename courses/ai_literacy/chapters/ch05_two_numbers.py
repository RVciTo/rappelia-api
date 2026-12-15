GS = "https://proceedings.mlr.press/v81/buolamwini18a.html"
GSPDF = "https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf"
AA = "https://www.media.mit.edu/publications/actionable-auditing-investigating-the-impact-of-publicly-naming-biased-performance-results-of-commercial-ai-products/"

CHAPTER = {
    "meta": {
        "id": "two_numbers",
        "order": 9,
        "title": "Two numbers: 0.8% and 34.7%",
        "videoId": "205-twoNumbers-EN",
        "videoURL": None,
        "durationSeconds": 43,
        "summary": "In 2018, three commercial AI systems guessed whether a face was a man or a woman. Worst error rate for lighter-skinned men: 0.8%. For darker-skinned women: up to 34.7%, about one in three. Nobody coded the bias: lopsided data can mean lopsided results, and an average score can hide the gap.",
    },
    "core": [
        ("In a 2018 test of face AI, how did errors compare for lighter-skinned men and darker-skinned women?",
         "Under 1 in 100 wrong for lighter-skinned men, up to about 1 in 3 for darker-skinned women.",
         "Two very different numbers", GS),
        ("What task were the three commercial face AI systems doing in that 2018 test?",
         "Guessing whether a face in a photo is a man or a woman.",
         "A two-way label", GS),
        ("Nobody wrote bias into the face AIs' code. Where did the gap come from?",
         "Lopsided data: the photo sets used to judge such systems were mostly lighter-skinned faces.",
         "Look at what it learned from", GS),
        ("Why can one average accuracy score be misleading?",
         "It can hide a group the system fails: a high overall score can sit next to a big gap.",
         "What does an average leave out?", GSPDF),
        ("How did the researchers see the gap that overall scores hid?",
         "They split the results by gender and skin type together.",
         "Slice by group", GS),
        ("A vendor reports \"95% accuracy\" for its face system. What should you ask for?",
         "Results split by group, such as skin type and gender.",
         "Remember the two numbers", GSPDF),
        ("A test set is mostly one kind of face. What risk does that create?",
         "The score mostly reflects that kind of face, so poor results on others can stay hidden.",
         "Who does the test really cover?", GS),
    ],
    "deeper": [
        ("In the Adience face photo set, what share of faces were lighter-skinned?",
         "About 86 in 100.",
         "A large majority", GS),
        ("What balanced photo set did the Gender Shades researchers build?",
         "Portraits of 1,270 members of six national parliaments, balanced by gender and skin type.",
         "Politicians from two continents", GSPDF),
        ("Microsoft's face system was 93.7% accurate overall. How often was it wrong on darker-skinned women?",
         "20.8% of the time.",
         "About one in five", GSPDF),
        ("Within seven months of the 2018 audit, what had all three companies done?",
         "Released new versions that shrank the gaps.",
         "Public results, then...", AA),
        ("Two systems not named in the first audit, Amazon's and Kairos's, were tested later. How did they do on darker-skinned women?",
         "Badly: wrong 31% (Amazon) and 22.5% (Kairos) of the time.",
         "Not being named didn't help", AA),
        ("What does the follow-up audit suggest that publishing biased results can do?",
         "Push the named companies to reduce the gap quickly.",
         "Sunlight works", AA),
    ],
    "notes": [
        {
            "name": "Gender Shades: the study behind the two numbers",
            "link": GS,
            "cards": ["c0", "c1", "c2", "c4", "c6", "d0"],
            "text": (
                "Three face AI systems were far more often wrong about some people than others. For lighter-skinned men, the "
                "worst error rate was 0.8%. For darker-skinned women, it went up to 34.7%, about one in three.\n\n"
                "Both numbers come from Gender Shades, a 2018 study by Joy Buolamwini (MIT Media Lab) and Timnit Gebru "
                "(Microsoft Research), published at the Conference on Fairness, Accountability and Transparency. The three "
                "commercial systems had the same task: say whether a face is a man or a woman. The researchers split the "
                "results by gender and skin type together, an approach they call intersectional.\n\n"
                "Nobody wrote that bias into the code. The study looked at two photo sets used to judge such systems and found "
                "them overwhelmingly lighter-skinned: 79.6% for IJB-A and 86.2% for Adience, about 86 in 100. A system tuned "
                "and tested on lopsided data can look excellent while failing a group the data barely contains. Lopsided data "
                "can mean lopsided results.\n\n"
                "To measure the gap fairly, the authors built their own balanced photo set. They labeled skin with the "
                "dermatologists' Fitzpatrick scale (types I to III counted as lighter, IV to VI as darker), then looked at each "
                "group separately, which is exactly what an average score does not do."
            ),
        },
        {
            "name": "An average can hide a gap",
            "link": GSPDF,
            "cards": ["c3", "c5", "d1", "d2"],
            "text": (
                "One overall accuracy number can look good while a whole group is badly served. The full Gender Shades paper "
                "shows how.\n\n"
                "The balanced photo set, the Pilot Parliaments Benchmark, holds 1,270 members of the national parliaments of "
                "three African countries (Rwanda, Senegal, South Africa) and three European countries (Iceland, Finland, "
                "Sweden), chosen for gender parity in their parliaments. Each system was run on all of them.\n\n"
                "Overall accuracy looked respectable: 93.7% for Microsoft, 90.0% for Face++ and 87.9% for IBM. Split by group, "
                "the picture changes. All three did better on men than on women and better on lighter than darker faces, and "
                "all three did worst on darker-skinned women, with error rates from 20.8% to 34.7%. Microsoft's system, the "
                "most accurate overall, was wrong on 20.8% of darker-skinned women and on 0.0% of lighter-skinned men.\n\n"
                "So when someone gives you one accuracy number, ask for it per group, and ask who was in the test set."
            ),
        },
        {
            "name": "What happened after the audit",
            "link": AA,
            "cards": ["c3", "d3", "d4", "d5"],
            "text": (
                "Publishing the results changed the systems that were named. Systems that were not named still showed the old "
                "gap.\n\n"
                "In a 2019 follow-up called Actionable Auditing, Inioluwa Deborah Raji and Joy Buolamwini went back to the "
                "same systems with the same balanced photo set. Within seven months of the original audit, all three (IBM, "
                "Microsoft and Megvii, which makes Face++) had released new versions. All three reduced the gaps between men "
                "and women and between darker and lighter faces. The biggest change was for darker-skinned women, with a 17.7% "
                "to 30.4% reduction in error between the two audits, and overall error fell by 5.72% to 8.3%.\n\n"
                "The follow-up also tested two systems that had not been named in the first study, Amazon's and Kairos's. They "
                "lagged well behind: overall error rates of 8.66% and 6.60%, and 31.37% and 22.50% for darker-skinned women.\n\n"
                "Bias in an AI system can be measured, published and reduced, but it is not fixed everywhere at once. The only "
                "way to know is results split by group, on a test set that includes everyone the system will be used on."
            ),
        },
    ],
}
