from typographie import fr

FCC = "https://docs.fcc.gov/public/attachments/FCC-24-104A1_Rcd.pdf"
FCCREL = "https://docs.fcc.gov/public/attachments/DOC-400393A1.pdf"
CLONES = "https://arxiv.org/abs/2410.03791"

CHAPTER = fr({
    "meta": {
        "id": "fake_president_call",
        "title": "Au bout du fil, ce n'était pas le président",
        "videoId": "213-notThePresident-FR",
        "durationSeconds": 38,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "Janvier 2024 : des milliers d'électeurs américains reçoivent un appel de Joe Biden. Ce n'était pas lui, mais une voix clonée par une IA. Une voix familière au téléphone n'est plus une preuve. Raccrochez, puis rappelez un numéro que vous connaissez.",
    },
    "core": [
        ("Des milliers d'électeurs américains reçoivent un appel de Joe Biden. Qui parlait vraiment ?",
         "Une IA qui imitait sa voix.",
         "Ce n'était pas lui", FCC),
        ("Pourquoi une voix familière au téléphone n'est-elle plus une preuve ?",
         "Un outil en ligne suffit pour la cloner.",
         "Elle peut être copiée", FCC),
        ("Un proche vous appelle, paniqué, et réclame de l'argent tout de suite. Que faire ?",
         "Raccrocher, puis rappeler un numéro que vous connaissez.",
         "Reprenez la main", FCCREL),
        ("Que demandait la fausse voix de Joe Biden aux électeurs ?",
         "De garder leur vote pour novembre, donc de ne pas voter à la primaire.",
         "Rester chez soi ce jour-là", FCC),
        ("Le bon numéro s'affiche sur votre téléphone. Pourquoi cela ne suffit-il pas ?",
         "Le numéro affiché peut être usurpé, comme dans les faux appels de Joe Biden.",
         "La voix n'est pas seule à mentir", FCC),
        ("Comment une famille peut-elle déjouer une voix clonée ?",
         "En convenant d'un mot de passe que seuls les proches connaissent.",
         "Comme dans les films d'espionnage", FCCREL),
        ("Pourquoi les arnaques à la voix jouent-elles sur l'urgence ?",
         "Pour que vous agissiez avant d'avoir vérifié.",
         "On ne vous laisse pas souffler", FCCREL),
    ],
    "deeper": [
        ("Combien d'appels ont été lancés avec la fausse voix de Joe Biden ?",
         "9 581.",
         "En une seule journée", FCC),
        ("Combien a touché la personne qui a fabriqué la fausse voix de Joe Biden ?",
         "150 dollars.",
         "Tromper ne coûte pas cher", FCC),
        ("Quelle amende a reçue l'organisateur des faux appels de Joe Biden ?",
         "6 millions de dollars.",
         "Sans rapport avec le prix de la voix", FCC),
        ("Dans une étude, on fait écouter une vraie voix et son clone. À quelle fréquence les auditeurs y entendent-ils la même personne ?",
         "Environ 80 % du temps.",
         "L'oreille se laisse prendre", CLONES),
        ("Devant une voix fabriquée par une IA, combien de fois les auditeurs l'ont-ils reconnue comme telle ?",
         "Environ 60 % du temps.",
         "L'exercice est difficile", CLONES),
        ("Qu'a décidé le régulateur américain des télécoms après les faux appels ?",
         "Que la loi sur les appels automatisés couvre aussi les voix d'IA.",
         "Pas besoin d'un nouveau texte", FCCREL),
    ],
    "notes": [
        {
            "name": "Le faux appel de Joe Biden",
            "link": FCC,
            "cards": ["c0", "c1", "c3", "c4", "d0", "d1", "d2"],
            "text": (
                "Deux jours avant la primaire du New Hampshire, des milliers d'électeurs reçoivent un appel. C'est la voix du "
                "président Joe Biden. Elle leur dit de garder leur vote pour l'élection de novembre, autrement dit de ne pas se "
                "déplacer. Ce n'était pas lui.\n\n"
                "Le régulateur américain des télécoms, la FCC, a compté 9 581 appels et reconstitué l'histoire. Un consultant "
                "politique a écrit le texte. Un magicien de rue a fabriqué la voix avec un outil de clonage accessible en ligne. Il a "
                "été payé 150 dollars.\n\n"
                "Le numéro affiché était faux, lui aussi. Il renvoyait à une ancienne responsable locale du parti démocrate, qui n'y "
                "était pour rien. On parle d'usurpation de numéro. Voix connue, numéro crédible : tout était fait pour que personne ne "
                "se pose de questions.\n\n"
                "L'organisateur a été condamné à 6 millions de dollars d'amende. L'histoire ne concerne pas que la politique "
                "américaine. Ce qu'on a fait avec la voix d'un président peut se faire avec celle d'un parent.\n\n"
                "Sources : FCC, Forfeiture Order FCC 24-104, 30 septembre 2024 (appels du 21 janvier 2024) : "
                "https://docs.fcc.gov/public/attachments/FCC-24-104A1_Rcd.pdf"
            ),
        },
        {
            "name": "Vraie voix ou clone ?",
            "link": CLONES,
            "cards": ["c1", "d3", "d4"],
            "text": (
                "On se croit capable de reconnaître la voix d'un proche entre mille. Une étude invite à la modestie.\n\n"
                "Des chercheurs ont cloné les voix de 220 personnes, puis recruté des auditeurs en ligne. Premier exercice : écouter deux "
                "extraits, et dire s'il s'agit de la même personne. Quand on leur présentait une vraie voix et son clone, ils "
                "répondaient oui environ 80 % du temps. Second exercice : dire si une voix est humaine ou fabriquée. Face à une voix "
                "d'IA, ils ne trouvaient la bonne réponse qu'environ 60 % du temps. En répondant à pile ou face, on arrive à la "
                "moitié.\n\n"
                "L'étude a ses limites. Les participants écoutaient des extraits enregistrés d'inconnus, pas un appel de leur mère. "
                "Peut-être feriez-vous mieux avec quelqu'un que vous entendez chaque jour. Mais un vrai appel ajoute une mauvaise ligne, "
                "du bruit et du stress, et personne ne vous prévient qu'il y a un piège.\n\n"
                "Ne comptez donc pas sur votre oreille. Changez plutôt de canal : rappelez, envoyez un message, posez une question dont "
                "seule la vraie personne connaît la réponse.\n\n"
                "Sources : Barrington, Cooper et Farid, People are poorly equipped to detect AI-powered voice clones, Scientific "
                "Reports, 2025 : https://arxiv.org/abs/2410.03791"
            ),
        },
        {
            "name": "Se protéger d'une voix clonée",
            "link": FCCREL,
            "cards": ["c2", "c5", "c6", "d5"],
            "text": (
                "Une loi peut punir une fausse voix. Elle n'empêche pas votre téléphone de sonner. Vos réflexes comptent donc plus que "
                "le texte.\n\n"
                "Aux États-Unis, la réponse est venue vite. Moins de trois semaines après les faux appels, la FCC a confirmé qu'une loi "
                "déjà en vigueur sur les appels automatisés s'applique aux voix générées par une IA. Le régulateur citait les "
                "usages qu'il voulait arrêter : soutirer de l'argent à des familles, imiter des célébrités, tromper des électeurs.\n\n"
                "Une voix clonée emprunte la confiance que vous avez en quelqu'un, puis ajoute l'urgence. Un accident, une garde à "
                "vue, un virement à faire dans l'heure. Cassez ce rythme. Raccrochez, même si cela vous paraît impoli, et rappelez un "
                "numéro que vous connaissez, jamais celui qu'on vous dicte.\n\n"
                "Prenez aussi cinq minutes en famille pour choisir un mot de passe. Pas le nom du chien, trop facile à trouver en "
                "ligne. Celui qui appelle à l'aide devra le donner. Un proche comprendra la question. Un escroc s'énervera.\n\n"
                "Sources : FCC, FCC Makes AI-Generated Voices in Robocalls Illegal, 8 février 2024 (les conseils pratiques ne viennent "
                "pas de ce document) : https://docs.fcc.gov/public/attachments/DOC-400393A1.pdf"
            ),
        },
    ],
})
