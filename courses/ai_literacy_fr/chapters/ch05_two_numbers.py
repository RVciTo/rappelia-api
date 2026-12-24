from typographie import fr

GS = "https://proceedings.mlr.press/v81/buolamwini18a.html"
GSPDF = "https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf"
AA = "https://www.media.mit.edu/publications/actionable-auditing-investigating-the-impact-of-publicly-naming-biased-performance-results-of-commercial-ai-products/"

CHAPTER = fr({
    "meta": {
        "id": "two_numbers",
        "title": "Deux chiffres : 0,8 % et 34,7 %",
        "videoId": "205-twoNumbers-FR",
        "durationSeconds": 39,  # the uploaded French Short (ffprobe, 2026-12-16 new voice render)
        "summary": "En 2018, trois IA commerciales devaient dire si un visage était celui d'un homme ou d'une femme. Pire taux d'erreur pour les hommes à peau claire : 0,8 %. Pour les femmes à peau foncée : 34,7 %. Personne n'a codé ce biais. Des données bancales peuvent donner des résultats bancals, et une moyenne peut cacher l'écart.",
    },
    "core": [
        ("Trois IA devaient dire si un visage était celui d'un homme ou d'une femme. Pour qui se trompaient-elles le plus ?",
         "Pour les femmes à peau foncée : jusqu'à une erreur sur trois.",
         "L'écart saute aux yeux", GS),
        ("Personne n'a codé ce biais. D'où peut venir un tel écart ?",
         "De données bancales : un groupe peu présent dans les photos peut être mal reconnu.",
         "Qui figure sur les images ?", GS),
        ("On vous annonce une IA de visages « précise à 95 % ». Que demander ?",
         "Les résultats pour chaque groupe, par exemple selon le genre et la couleur de peau.",
         "Précise pour qui ?", GSPDF),
        ("Pourquoi se méfier d'une moyenne quand on juge une IA ?",
         "Elle peut cacher un groupe pour lequel l'IA se trompe beaucoup.",
         "Qui disparaît dans le total ?", GSPDF),
        ("Comment les chercheuses ont-elles fait apparaître l'écart ?",
         "En croisant le genre et la couleur de peau au lieu de regarder le score global.",
         "Un tableau, pas un total", GS),
        ("Une IA est testée surtout sur des visages à peau claire. Quel est le risque ?",
         "Ses erreurs sur les autres passent inaperçues.",
         "Le test ne voit pas tout", GS),
    ],
    "deeper": [
        ("Dans Adience, une base de photos servant à tester ces IA, quelle part des visages avait la peau claire ?",
         "Environ 86 sur 100.",
         "Loin de l'équilibre", GS),
        ("Avec quelles photos les chercheuses ont-elles construit leur propre base équilibrée ?",
         "Avec les portraits de 1 270 parlementaires de six pays.",
         "Des visages publics", GSPDF),
        ("L'IA de Microsoft affichait 93,7 % de bonnes réponses. Quel était son taux d'erreur pour les femmes à peau foncée ?",
         "20,8 %.",
         "Bien au-dessus de sa moyenne", GSPDF),
        ("Quel était le taux d'erreur de la même IA de Microsoft pour les hommes à peau claire ?",
         "0 %.",
         "L'autre extrémité du tableau", GSPDF),
        ("Qu'ont fait les trois entreprises dans les sept mois qui ont suivi l'audit ?",
         "Elles ont sorti de nouvelles versions, avec des écarts réduits.",
         "La publicité a fait effet", AA),
        ("Amazon n'était pas cité dans le premier audit. Au test suivant, que donnait son IA pour les femmes à peau foncée ?",
         "Environ 31 % d'erreurs.",
         "Personne ne l'avait montrée du doigt", AA),
    ],
    "notes": [
        {
            "name": "L'étude derrière les deux chiffres",
            "link": GS,
            "cards": ["c0", "c1", "c4", "c5", "d0"],
            "text": (
                "0,8 % et 34,7 %. Le premier chiffre est le pire taux d'erreur de trois IA face à des hommes à peau claire. Le second, "
                "leur pire taux d'erreur face à des femmes à peau foncée. Moins d'une erreur sur cent d'un côté, une sur trois de "
                "l'autre.\n\n"
                "La tâche était la même pour tous : dire si un visage est celui d'un homme ou d'une femme. Deux chercheuses, l'une au "
                "MIT et l'autre chez Microsoft, ont testé trois produits vendus à l'époque. Elles ont surtout refusé de s'arrêter au "
                "score global. En croisant le genre et la couleur de peau, elles ont vu apparaître l'écart.\n\n"
                "Personne n'a codé ce biais. Mais deux bases de photos servant à tester ce genre de systèmes penchaient nettement du "
                "même côté : 79,6 % de visages à peau claire dans l'une, 86,2 % dans l'autre. Une IA peut y briller tout en échouant "
                "sur des personnes que ces photos montrent à peine.\n\n"
                "Des données bancales peuvent donner des résultats bancals. Pour mesurer l'écart proprement, les deux chercheuses ont "
                "donc constitué leur propre base, équilibrée cette fois.\n\n"
                "Sources : Buolamwini (MIT Media Lab) et Gebru (Microsoft Research), Gender Shades: Intersectional Accuracy "
                "Disparities in Commercial Gender Classification, 2018 (bases IJB-A et Adience) : "
                "https://proceedings.mlr.press/v81/buolamwini18a.html"
            ),
        },
        {
            "name": "Ce qu'une moyenne peut cacher",
            "link": GSPDF,
            "cards": ["c2", "c3", "d1", "d2", "d3"],
            "text": (
                "Un bon score global peut cohabiter avec un échec massif pour une partie des gens. L'étude complète en donne un "
                "exemple très net.\n\n"
                "La base équilibrée réunit les portraits de 1 270 parlementaires de six pays : le Rwanda, le Sénégal, l'Afrique du "
                "Sud, l'Islande, la Finlande et la Suède. Les chercheuses ont choisi des parlements où les femmes sont nombreuses. "
                "Chaque IA a reçu toutes les photos.\n\n"
                "Au total, rien d'alarmant : 93,7 % de bonnes réponses pour Microsoft, 90 % pour Face++, 87,9 % pour IBM. Puis on "
                "sépare les groupes. Les trois réussissent mieux avec les hommes qu'avec les femmes, mieux avec les peaux claires "
                "qu'avec les peaux foncées. Toutes échouent le plus souvent sur les femmes à peau foncée, de 20,8 % à 34,7 % "
                "d'erreurs. Le meilleur élève, Microsoft, se trompe sur une de ces femmes sur cinq et sur aucun homme à peau "
                "claire.\n\n"
                "Un seul chiffre vous est présenté ? Demandez le détail par groupe, et qui se trouvait dans le test.\n\n"
                "Sources : texte intégral de l'étude Gender Shades : "
                "https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf"
            ),
        },
        {
            "name": "Après l'audit",
            "link": AA,
            "cards": ["c3", "d4", "d5"],
            "text": (
                "Rendre les résultats publics a fait bouger les entreprises citées. Celles que l'étude n'avait pas nommées gardaient, "
                "elles, un écart important.\n\n"
                "Deux chercheuses ont refait le test avec les mêmes photos. Moins de sept mois après le premier audit, IBM, Microsoft "
                "et Megvii, l'éditeur de Face++, avaient tous sorti une nouvelle version. Les écarts entre hommes et femmes, entre "
                "peaux claires et peaux foncées, s'étaient réduits chez les trois. Le progrès le plus fort concernait les femmes à "
                "peau foncée.\n\n"
                "Elles ont aussi testé deux systèmes absents de la première étude. Celui d'Amazon se trompait sur 31,37 % des femmes "
                "à peau foncée, celui de Kairos sur 22,5 %. Leurs taux d'erreur globaux, eux, restaient sous les 9 %. Encore une "
                "moyenne qui cachait l'essentiel.\n\n"
                "Un biais se mesure, se publie et se réduit. Il ne disparaît pas partout en même temps. Pour savoir où en est une IA, "
                "il faut des résultats séparés par groupe, obtenus sur un test qui ressemble aux gens qu'elle va juger.\n\n"
                "Sources : Raji et Buolamwini, Actionable Auditing: Investigating the Impact of Publicly Naming Biased Performance "
                "Results of Commercial AI Products, 2019 : "
                "https://www.media.mit.edu/publications/actionable-auditing-investigating-the-impact-of-publicly-naming-biased-performance-results-of-commercial-ai-products/"
            ),
        },
    ],
})
