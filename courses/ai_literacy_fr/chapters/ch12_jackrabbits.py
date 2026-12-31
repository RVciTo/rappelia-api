from typographie import fr

NATURE = "https://www.nature.com/articles/s41586-024-07566-y"
PREPRINT = "https://arxiv.org/abs/2305.17493"
GRAPHITE = "https://graphite.io/research/ai-now-writes-as-many-online-articles-as-humans-do"

CHAPTER = fr({
    "meta": {
        "id": "jackrabbits",
        "title": "L'IA qui a fini par parler de lièvres",
        "videoId": "215-jackrabbits-FR",
        "durationSeconds": 42,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "Chaque modèle apprend des textes du précédent. Au départ, une consigne sur des clochers d'églises médiévales. À la génération 9, des lièvres à queue noire, bleue, rouge. C'est l'effondrement du modèle : l'ordinaire reste, le rare disparaît. Une IA a besoin de textes humains.",
    },
    "core": [
        ("Chaque modèle apprend des textes du précédent. La consigne parle de clochers. De quoi parle la génération neuf ?",
         "De lièvres, avec des queues de toutes les couleurs.",
         "Un animal à longues oreilles", PREPRINT),
        ("Une IA apprend de textes écrits par d'autres IA. Qu'est-ce qui disparaît en premier ?",
         "Le rare : à chaque tour, l'ordinaire prend un peu plus de place.",
         "Pensez aux cas à part", PREPRINT),
        ("Sur un sujet pointu, vous ne trouvez que des textes d'IA. Que chercher en plus ?",
         "Une source écrite par quelqu'un qui connaît le sujet.",
         "Les détails se perdent en route", PREPRINT),
        ("Comment appelle-t-on la dégradation d'une IA nourrie de textes d'IA ?",
         "L'effondrement du modèle.",
         "Comme un bâtiment", NATURE),
        ("Pourquoi les textes d'une IA contiennent-ils moins de choses rares ?",
         "Elle choisit des mots probables, donc plutôt courants.",
         "Souvenez-vous de sa façon d'écrire", PREPRINT),
        ("De quoi une IA a-t-elle besoin pour ne pas se dégrader au fil des générations ?",
         "De textes écrits par des humains.",
         "Surveillez son alimentation", NATURE),
    ],
    "deeper": [
        ("À chaque génération, on redonne au modèle 10 % des textes humains d'origine. Que se passe-t-il ?",
         "Il ne se dégrade que légèrement.",
         "Une petite dose change tout", NATURE),
        ("Que perd le modèle au tout début de son effondrement ?",
         "Les cas rares. Le reste paraît encore normal.",
         "Cela passe inaperçu", NATURE),
        ("À quoi ressemblent les textes d'un modèle complètement effondré ?",
         "Ils n'ont plus grand-chose à voir avec l'original et se ressemblent tous.",
         "La photocopie de trop", NATURE),
        ("Début 2026, quelle part des nouveaux articles web en anglais était surtout écrite par une IA ?",
         "Environ la moitié, selon une estimation.",
         "Le web se remplit vite", GRAPHITE),
        ("Pourquoi l'estimation sur les articles écrits par une IA reste-t-elle fragile ?",
         "Elle repose sur des détecteurs, qui se trompent parfois.",
         "Comment les a-t-on repérés ?", GRAPHITE),
        ("Pourquoi est-il difficile d'écarter les textes d'IA des futurs entraînements ?",
         "On ne sait pas encore les repérer à grande échelle.",
         "Ils ne portent pas d'étiquette", NATURE),
        ("Que ne prouve pas l'histoire des lièvres ?",
         "Que les chatbots actuels s'effondrent : c'était un essai avec un petit modèle.",
         "Du labo à la vraie vie", NATURE),
    ],
    "notes": [
        {
            "name": "Des clochers aux lièvres",
            "link": NATURE,
            "cards": ["c0", "c3", "c5", "d0", "d2", "d6"],
            "text": (
                "Prenez un petit modèle de langage. Entraînez le suivant sur ses textes, puis un autre sur les textes du suivant. "
                "Continuez. À la neuvième génération, il vous parle de lièvres.\n\n"
                "Des chercheurs ont mené l'expérience et gardé la même consigne du début à la fin : un passage sur les clochers "
                "d'églises médiévales, dans un style gothique anglais. La génération 0 reste dans le sujet et cite une cathédrale. À "
                "la génération 7, le texte évoque une interview au New York Times. À la génération 9, il énumère « des lièvres à queue "
                "noire, des lièvres à queue blanche, des lièvres à queue bleue, des lièvres à queue rouge ».\n\n"
                "Les auteurs appellent cela l'effondrement du modèle : nourri de ses propres productions, il oublie peu à peu le monde "
                "réel. Ils ont aussi trouvé de quoi le freiner. Quand on réutilise à chaque tour 10 % des textes humains d'origine, la "
                "dégradation devient légère.\n\n"
                "N'en concluez pas que votre chatbot va se mettre à parler de lièvres. Il s'agissait d'un petit modèle, en "
                "laboratoire. L'expérience montre ce qui menace une IA qui n'apprendrait plus que d'autres IA.\n\n"
                "Sources : Shumailov et al., AI models collapse when trained on recursively generated data, Nature, juillet 2024 "
                "(réponses traduites et raccourcies ; celle de la génération 7 figure dans la prépublication, arXiv 2305.17493) : "
                "https://www.nature.com/articles/s41586-024-07566-y"
            ),
        },
        {
            "name": "Pourquoi le rare disparaît",
            "link": PREPRINT,
            "cards": ["c1", "c2", "c4", "d1"],
            "text": (
                "Une IA écrit en choisissant des mots probables. Ses textes contiennent donc un peu plus de banalités que la réalité, et "
                "un peu moins de surprises. Entraînez un modèle sur ces textes : pour lui, le rare est déjà plus rare. Le suivant le "
                "verra encore moins. Au bout de quelques tours, il n'existe plus.\n\n"
                "Que perd-on exactement ? Un fait peu connu, un mot régional, un avis minoritaire, une maladie qui touche une personne "
                "sur cent mille. Tout ce qui se trouve loin du centre. Les chercheurs parlent de défauts irréversibles : ce qui a "
                "disparu des textes, le modèle suivant ne peut pas le réinventer.\n\n"
                "Le début est trompeur. Un modèle qui commence à s'effondrer répond encore très bien aux questions courantes. Seuls "
                "les cas rares manquent, et il faut les chercher pour s'en apercevoir.\n\n"
                "Cela donne du prix à ce que les gens écrivent eux-mêmes, et une bonne raison de varier vos lectures. Sur un sujet "
                "pointu, cherchez le forum de passionnés, l'article de spécialiste, le témoignage. C'est là que se trouvent les "
                "détails qu'une moyenne efface.\n\n"
                "Sources : Shumailov et al., The Curse of Recursion: Training on Generated Data Makes Models Forget, prépublication, "
                "2023 (les exemples de choses rares sont les nôtres) : https://arxiv.org/abs/2305.17493"
            ),
        },
        {
            "name": "Un nouvel article sur deux",
            "link": GRAPHITE,
            "cards": ["c5", "d3", "d4", "d5"],
            "text": (
                "La question n'a rien de théorique. Les modèles apprennent en grande partie sur des textes du web, et le web se remplit "
                "de textes d'IA.\n\n"
                "Une entreprise de référencement, Graphite, a voulu mesurer le phénomène. Elle a analysé environ 55 000 pages en anglais "
                "avec trois détecteurs, puis fait la moyenne. Résultat : 49,9 % des nouveaux articles seraient surtout écrits par une IA. À "
                "peu près un sur deux. La part était déjà la même un an plus tôt, elle semble donc s'être stabilisée.\n\n"
                "Prenez ce chiffre pour ce qu'il est, une estimation. Elle vient d'une entreprise et non d'une revue scientifique, ne "
                "concerne que l'anglais, et repose sur des détecteurs qui se trompent parfois. Elle ne dit pas non plus combien de "
                "gens lisent ces articles.\n\n"
                "Pour les fabricants d'IA, le tri devient un vrai casse-tête. Personne ne sait encore suivre à grande échelle l'origine "
                "d'un texte. Les écrits dont on est sûr qu'ils viennent d'un humain n'en ont que plus de valeur.\n\n"
                "Sources : Graphite, AI Now Writes as Many Online Articles as Humans, 15 mai 2026 (premier trimestre 2026, détecteurs "
                "Pangram, Copyleaks et GPTZero) : "
                "https://graphite.io/research/ai-now-writes-as-many-online-articles-as-humans-do"
            ),
        },
    ],
})
