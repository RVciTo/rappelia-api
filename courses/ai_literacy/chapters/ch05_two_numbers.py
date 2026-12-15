GS = "https://proceedings.mlr.press/v81/buolamwini18a.html"
GSPDF = "https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf"
AA = "https://www.media.mit.edu/publications/actionable-auditing-investigating-the-impact-of-publicly-naming-biased-performance-results-of-commercial-ai-products/"

CHAPTER = {
    "meta": {
        "id": "two_numbers",
        "order": 5,
        "title": "Two numbers: 0.8% and 34.7%",
        "videoId": "205-twoNumbers-EN",
        "videoURL": None,
        "summary": "In 2018, three commercial AI systems guessed whether a face was a man or a woman. Worst error rate for lighter-skinned men: 0.8%. For darker-skinned women: up to 34.7%, about one in three. Nobody coded the bias: lopsided data can mean lopsided results, and an average score can hide the gap.",
    },
    "cards": [
        ("In the 2018 Gender Shades study, what was the worst error rate for lighter-skinned men?",
         "0.8%, under 1 in 100.",
         "The first of the video's two numbers", GS),
        ("In the same study, what was the worst error rate for darker-skinned women?",
         "34.7%, up to about 1 in 3.",
         "The second of the two numbers", GS),
        ("What task were the three commercial AI systems doing in Gender Shades?",
         "Saying whether a face in a photo is a man or a woman.",
         "A two-way label", GS),
        ("Whose face-analysis systems did Gender Shades test?",
         "Microsoft's, IBM's and Face++'s: three commercial systems.",
         "Three companies, one from China", GSPDF),
        ("Who carried out the Gender Shades study?",
         "Joy Buolamwini (MIT Media Lab) and Timnit Gebru (Microsoft Research), published in 2018.",
         "Two researchers", GS),
        ("In the Adience face test set, what share of faces were lighter-skinned?",
         "About 86 in 100 (86.2%).",
         "A large majority", GS),
        ("Did anyone write the bias into the face AIs' code?",
         "No. Nobody coded the bias. Lopsided data can mean lopsided results.",
         "Look at the data, not the code", GS),
        ("What balanced test set did the Gender Shades researchers build?",
         "The Pilot Parliaments Benchmark: 1,270 members of six national parliaments, balanced by gender and skin type.",
         "Politicians from six countries", GSPDF),
        ("Which group did all three systems misclassify most?",
         "Darker-skinned women, with error rates from 20.8% to 34.7%.",
         "Look at both gender and skin type", GSPDF),
        ("Why can one average accuracy score be misleading?",
         "It can hide a gap: Microsoft's system was 93.7% accurate overall, yet wrong on 20.8% of darker-skinned women.",
         "What does an average leave out?", GSPDF),
        ("Gender Shades checked gender and skin type together, in four subgroups. What is that kind of analysis called?",
         "An intersectional evaluation.",
         "Where two categories cross", GS),
        ("Within seven months of the Gender Shades audit, what had all three companies done?",
         "Released new versions that reduced the gaps, with the biggest error drop for darker-skinned women.",
         "Public results, then...", AA),
        ("Two systems not named in the original audit, Amazon's and Kairos's, were tested in the follow-up audit. How did they do on darker-skinned women?",
         "Badly: error rates of 31.37% (Amazon) and 22.50% (Kairos) for that group.",
         "Not being named didn't help", AA),
        ("A vendor reports \"95% accuracy\" for its face system. What should you ask for?",
         "Results split by group, such as skin type and gender, and who is in the test set.",
         "Remember the two numbers", GSPDF),
        ("A test set is 86 lighter-skinned faces in 100. What risk does that create?",
         "The score mostly reflects lighter-skinned faces, so poor results on darker-skinned faces can stay hidden.",
         "Who is the score really about?", GS),
    ],
    "notes": [
        {
            "name": "Gender Shades: the study behind the two numbers",
            "link": GS,
            "cards": [0, 1, 2, 4, 5, 6, 10, 14],
            "text": (
                "Zero point eight percent. Thirty-four point seven percent. Both numbers come from Gender Shades, a 2018 study by "
                "Joy Buolamwini (MIT Media Lab) and Timnit Gebru (Microsoft Research), published in the Proceedings of the "
                "Conference on Fairness, Accountability and Transparency (FAT*).\n\n"
                "Three commercial AI systems, same task: say whether a face is a man or a woman. The researchers split the results "
                "by gender and skin type together, an approach they call intersectional. For lighter-skinned men, errors stayed "
                "under one percent: the worst system's error rate was 0.8%. For darker-skinned women, errors went up to one in "
                "three: 34.7% for the worst system.\n\n"
                "Nobody wrote that bias into the code. The study looked at two face benchmarks used to evaluate such systems and "
                "found them overwhelmingly lighter-skinned: 79.6% for IJB-A and 86.2% for Adience. The video rounds the second to "
                "86 in 100. A system tuned and tested on lopsided data can look excellent while failing a group that the data "
                "barely contains. Lopsided data can mean lopsided results.\n\n"
                "To measure the gap fairly, the authors built their own balanced benchmark. They labeled skin with the "
                "dermatologists' Fitzpatrick scale (types I to III counted as lighter, IV to VI as darker), and built a new "
                "dataset balanced by gender and skin type. Then they looked at each group separately, which is exactly what an "
                "average score does not do."
            ),
        },
        {
            "name": "An average can hide a gap",
            "link": GSPDF,
            "cards": [3, 7, 8, 9, 13],
            "text": (
                "And an average score can hide a gap like this. The full Gender Shades paper shows how.\n\n"
                "The balanced benchmark, the Pilot Parliaments Benchmark, holds 1,270 members of the national parliaments of "
                "three African countries (Rwanda, Senegal, South Africa) and three European countries (Iceland, Finland, Sweden), "
                "chosen for gender parity in their parliaments. Each system was run on all of them.\n\n"
                "Overall accuracy looked respectable: 93.7% for Microsoft, 90.0% for Face++ and 87.9% for IBM. Split by group, "
                "the picture changes. All three classifiers did better on men than on women (an 8.1 to 20.6 point gap in error "
                "rate) and better on lighter than darker faces (11.8 to 19.2 points). All three did worst on darker-skinned women, "
                "with error rates from 20.8% to 34.7%. Microsoft's system, the most accurate overall, was wrong on 20.8% of "
                "darker-skinned women and on 0.0% of lighter-skinned men. The largest gap between the best and worst group for one "
                "system was 34.4 points.\n\n"
                "The lesson is a habit: when someone gives you one accuracy number, ask for it per group, and ask who was in the "
                "test set. Now look at the two numbers again."
            ),
        },
        {
            "name": "What happened after the audit",
            "link": AA,
            "cards": [11, 12, 9, 13],
            "text": (
                "Did naming the results change anything? In a 2019 follow-up, Inioluwa Deborah Raji and Joy Buolamwini went back "
                "to the same systems with the same balanced benchmark. They called the paper Actionable Auditing.\n\n"
                "Within seven months of the original "
                "audit, all three (IBM, Microsoft and Megvii, which makes Face++) had released new versions of their systems. All "
                "three reduced the gaps between men and women and between darker and lighter faces. The biggest change was for "
                "darker-skinned women, with a 17.7% to 30.4% reduction in error between the two audits, and overall error fell by "
                "5.72% to 8.3%.\n\n"
                "The follow-up also tested two systems that had not been named in the first study, Amazon's and Kairos's. They "
                "lagged well behind: overall error rates of 8.66% and 6.60%, and 31.37% and 22.50% for darker-skinned women.\n\n"
                "Two lessons sit side by side. Bias in an AI system can be measured, published and reduced. And it's not fixed "
                "everywhere at once: systems that nobody had tested publicly still showed the old gap. The only way to know is "
                "the same habit as before: results split by group, on a test set that includes everyone the system will be used "
                "on."
            ),
        },
    ],
}
