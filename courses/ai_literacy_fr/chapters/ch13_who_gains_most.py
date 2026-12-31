from typographie import fr

GENWORK = "https://arxiv.org/abs/2304.11771"
QJE = "https://academic.oup.com/qje/article/140/2/889/7990658"
REVIEW = "https://arxiv.org/abs/2509.15265"

CHAPTER = fr({
    "meta": {
        "id": "who_gains_most",
        "title": "Au travail, à qui l'IA profite le plus",
        "videoId": "216-newestGainedMost-FR",
        "durationSeconds": 42,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "Une IA souffle des réponses à 5 172 agents d'un service client. En moyenne, ils résolvent 15 % de problèmes en plus par heure. Les moins expérimentés, environ 30 %. Les plus aguerris y gagnent peu. Pour les tâches simples, l'IA profite surtout aux débutants, mais ses réponses restent à vérifier.",
    },
    "core": [
        ("Dans un service client, une IA souffle des réponses aux agents. Qui progresse le plus ?",
         "Les moins expérimentés.",
         "Pas les vedettes de l'équipe", GENWORK),
        ("Pourquoi l'IA du service client aidait-elle surtout les débutants ?",
         "Elle leur transmettait les réflexes des meilleurs agents.",
         "Sur qui a-t-elle été entraînée ?", GENWORK),
        ("Vous débutez et une IA vous souffle des réponses. Que faire avant de les envoyer ?",
         "Les vérifier.",
         "Elle propose, vous signez", GENWORK),
        ("Que changeait l'IA pour les agents les plus aguerris ?",
         "Ils allaient un peu plus vite, mais travaillaient un peu moins bien.",
         "Pas que du bon", GENWORK),
        ("Dans cette étude, qui décidait de la réponse envoyée au client ?",
         "L'agent : il pouvait modifier la suggestion ou l'ignorer.",
         "L'IA n'avait pas le dernier mot", GENWORK),
        ("Pour quel type de tâches l'IA aide-t-elle surtout les débutants ?",
         "Les tâches simples. Pour les autres, les études se contredisent.",
         "Ne généralisez pas trop vite", REVIEW),
    ],
    "deeper": [
        ("Avec l'IA, combien de problèmes en plus les agents résolvaient-ils par heure, en moyenne ?",
         "15 % de plus.",
         "Un gain net, sans miracle", GENWORK),
        ("Et les agents les moins expérimentés, combien de problèmes en plus par heure ?",
         "Environ 30 %.",
         "Bien au-dessus de la moyenne", GENWORK),
        ("Un agent a deux mois d'ancienneté et une IA. À qui ressemblent ses résultats ?",
         "À ceux d'un collègue sans IA, en poste depuis plus de six mois.",
         "Un sacré raccourci", GENWORK),
        ("Pour quels problèmes l'aide de l'IA comptait-elle le plus ?",
         "Les problèmes assez rares, que les agents connaissaient mal.",
         "Ceux qui vous prennent au dépourvu", QJE),
        ("Comment les clients se comportaient-ils avec les agents aidés par l'IA ?",
         "Ils étaient plus polis.",
         "L'ambiance au bout du fil", QJE),
        ("Que ne dit pas cette étude sur l'IA et le travail ?",
         "Ce qui arrivera à l'emploi et aux salaires : elle porte sur une entreprise et un métier.",
         "Regardez son périmètre", QJE),
        ("Dans certaines études, quelle mauvaise nouvelle l'IA apporte-t-elle aux débutants ?",
         "Les entreprises recherchent moins de profils juniors.",
         "Encore faut-il être embauché", REVIEW),
    ],
    "notes": [
        {
            "name": "5 172 agents et une IA",
            "link": GENWORK,
            "cards": ["c0", "c1", "c2", "c3", "c4", "d0", "d1", "d2"],
            "text": (
                "Un grand éditeur de logiciels donne une IA à son service client. Pendant la conversation, elle souffle des réponses. "
                "L'agent les reprend, les modifie ou les ignore : c'est lui qui parle au client.\n\n"
                "Des économistes ont suivi 5 172 agents. En moyenne, ils résolvent 15 % de problèmes en plus par heure. Mais la moyenne "
                "cache deux histoires. Les moins expérimentés gagnent environ 30 %, et la qualité monte aussi. Avec deux mois "
                "d'ancienneté et l'IA, un agent fait aussi bien qu'un collègue de plus de six mois qui ne l'a pas. Les plus aguerris, eux, "
                "vont un peu plus vite et travaillent un peu moins bien.\n\n"
                "Les auteurs ont une explication. L'IA avait été entraînée sur les conversations des meilleurs agents de "
                "l'entreprise. Elle transmettait leurs réflexes : la bonne question, la formule qui apaise, la solution qui marche. Un "
                "débutant y gagne beaucoup. Un expert connaît déjà tout cela.\n\n"
                "Attention à la comparaison avec ChatGPT. Un chatbot grand public n'a pas appris auprès de vos meilleurs collègues. Ses "
                "suggestions peuvent vous faire gagner du temps, à condition de les relire.\n\n"
                "Sources : Brynjolfsson, Li et Raymond, Generative AI at Work (version de novembre 2024) : "
                "https://arxiv.org/abs/2304.11771"
            ),
        },
        {
            "name": "Au-delà de la vitesse",
            "link": QJE,
            "cards": ["d3", "d4", "d5"],
            "text": (
                "L'IA n'a pas seulement accéléré le travail. Elle a aussi changé la conversation.\n\n"
                "Les clients se montraient plus polis avec les agents qui l'utilisaient, et demandaient moins souvent à parler à un "
                "responsable. Les agents écrivaient un meilleur anglais, surtout ceux basés hors des États-Unis. Les nouveaux "
                "quittaient moins l'entreprise. Et le coup de pouce était le plus net sur des problèmes assez rares, ceux pour "
                "lesquels personne ne les avait vraiment formés.\n\n"
                "Il faut lire ces résultats avec leurs limites, que les auteurs donnent eux-mêmes. Une entreprise, un métier, des "
                "effets mesurés à moyen terme, et un outil plus ancien que les chatbots d'aujourd'hui. L'étude ne cherche pas à dire ce que l'IA "
                "fera à l'emploi ou aux salaires dans toute l'économie.\n\n"
                "Le service client se prête bien à l'exercice : les mêmes questions reviennent, et chaque conversation laisse une "
                "trace dont une machine peut apprendre. Votre métier ressemble-t-il à cela ? Si oui, l'étude vous parle. Sinon, elle "
                "ne vous promet rien.\n\n"
                "Sources : Brynjolfsson, Li et Raymond, Generative AI at Work, The Quarterly Journal of Economics, 2025 : "
                "https://academic.oup.com/qje/article/140/2/889/7990658"
            ),
        },
        {
            "name": "Une bonne nouvelle pour les débutants ?",
            "link": REVIEW,
            "cards": ["c0", "c5", "d6"],
            "text": (
                "Une étude ne fait pas une règle. Des chercheurs ont donc passé en revue les travaux publiés sur l'IA et l'emploi. Leur "
                "synthèse va dans le même sens, avec une réserve de taille.\n\n"
                "Pour les tâches simples, les débutants ont tendance à profiter davantage de l'IA que les experts. Pour les tâches "
                "complexes, les résultats sont partagés : tantôt les novices y gagnent le plus, tantôt ce sont les experts. Cela se "
                "comprend. Il faut déjà connaître un métier pour repérer la suggestion qui sonne juste et qui est fausse.\n\n"
                "La synthèse relève aussi un point moins réjouissant. Dans certaines études, la demande pour les postes de débutants "
                "recule. Une IA peut aider un nouveau à progresser plus vite, et pousser en même temps une entreprise à recruter "
                "moins de nouveaux. Les deux peuvent être vrais à la fois.\n\n"
                "Si vous débutez, servez-vous de l'IA pour avancer, et demandez-vous pourquoi sa réponse est bonne. Ce que vous aurez "
                "compris vous restera. Ce que vous aurez copié, non.\n\n"
                "Sources : del Rio-Chanona et al., AI and jobs. A review of theory, estimates, and evidence, septembre 2025 (les "
                "conseils sont les nôtres) : https://arxiv.org/abs/2509.15265"
            ),
        },
    ],
})
