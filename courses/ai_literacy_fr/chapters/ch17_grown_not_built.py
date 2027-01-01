from typographie import fr

CBS = "https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/"
ANTH = "https://www.anthropic.com/research/mapping-mind-language-model"
BIO = "https://transformer-circuits.pub/2025/attribution-graphs/biology.html"
REVIEW = "https://arxiv.org/abs/2404.14082"

CHAPTER = fr({
    "meta": {
        "id": "grown_not_built",
        "title": "L'IA se cultive plus qu'elle ne se construit",
        "videoId": "206-grownNotBuiltC-FR",
        "durationSeconds": 36,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "Un pont se conçoit pièce par pièce. Une IA apprend à partir de masses de données et s'organise toute seule : des chercheurs l'étudient comme des biologistes. Si elle a l'air sûre d'elle, vérifiez.",
    },
    "core": [
        ("Un pont se conçoit pièce par pièce. Pourquoi compare-t-on plutôt la fabrication d'une IA à la culture d'une plante ?",
         "On conçoit sa structure et son entraînement, mais ce qu'elle apprend pousse à partir de masses de données.",
         "La graine et le terreau, pas le plan", CBS),
        ("Pourquoi des chercheurs étudient-ils une IA entraînée comme des biologistes étudient un être vivant ?",
         "Personne n'a dessiné ce qu'elle a appris : il faut regarder à l'intérieur.",
         "Un microscope plutôt qu'une notice", BIO),
        ("Ticket de bus : « 2 euros », assure une IA. « 3, je crois », dit une autre IA. Son lien mène aux tarifs de la compagnie : 3 euros. Quel prix croire ?",
         "3 euros : vous pouvez lire vous-même la page des tarifs. Un ton assuré ne prouve rien.",
         "Le ton ou le lien ?", CBS),
        ("Pourquoi ignorer comment un modèle fonctionne est-il un problème de sécurité ?",
         "Un comportement dangereux est plus difficile à repérer et à corriger.",
         "Une voiture au capot soudé", CBS),
        ("Comment appelle-t-on l'étude de ce qui se passe à l'intérieur d'une IA ?",
         "L'interprétabilité.",
         "Un travail de déchiffrage", BIO),
        ("Quand on fabrique une IA, qu'est-ce que personne n'écrit à la main ?",
         "Ce que le modèle finit par savoir.",
         "Cherchez ce qui n'est pas sur le plan", CBS),
    ],
    "deeper": [
        ("En recherche sur l'IA, qu'appelle-t-on une « caractéristique » (feature) ?",
         "Un motif d'activité dans le modèle qui correspond à une notion reconnaissable.",
         "Plus large qu'un seul neurone", ANTH),
        ("Pourquoi ne peut-on pas simplement lire les neurones d'une IA un par un ?",
         "Chaque notion est répartie sur de nombreux neurones, et chaque neurone sert à plusieurs notions.",
         "Une pelote emmêlée", ANTH),
        ("Quelle part de ce que le modèle Claude 3 Sonnet a appris les chercheurs ont-ils cartographiée ?",
         "Une petite part : tout trouver demanderait plus de calcul que l'entraînement lui-même.",
         "Pensez au coût", ANTH),
        ("Jusqu'où les chercheurs peuvent-ils suivre le cheminement d'un modèle vers sa réponse ?",
         "Certaines étapes, pour certaines réponses, pas tout.",
         "Une lampe dans une grande grotte", BIO),
        ("Quel grand défi une revue indépendante de ces recherches signale-t-elle ?",
         "Appliquer les méthodes à de grands modèles complexes.",
         "Là où les outils peinent", REVIEW),
        ("Pour fabriquer un modèle, qu'est-ce que des ingénieurs choisissent et écrivent eux-mêmes ?",
         "Sa structure et sa méthode d'entraînement.",
         "Le cadre, non le contenu", CBS),
    ],
    "notes": [
        {
            "name": "Cultivée, pas construite",
            "link": CBS,
            "cards": ["c0", "c2", "c3", "c5", "d5"],
            "text": (
                "Un pont se conçoit pièce par pièce : pylônes, tablier, câbles, tout est compris. Une IA se fabrique autrement, "
                "et la différence vaut la peine d'être bien saisie.\n\n"
                "Des personnes conçoivent beaucoup de choses. Des ingénieurs choisissent la structure du modèle et écrivent sa "
                "méthode d'entraînement. Ce qu'ils n'écrivent pas, c'est ce que le modèle finit par savoir. Des masses de "
                "données entrent, et le modèle ajuste des milliards de nombres jusqu'à mieux prédire. Le patron d'Anthropic l'a "
                "résumé à la télévision : « Ça ressemble un peu plus à faire pousser une plante qu'à concevoir un pont. » "
                "(traduit de l'anglais).\n\n"
                "Il en a tiré lui-même la conséquence : ne pas savoir comment ces systèmes fonctionnent est l'une des causes de "
                "ses inquiétudes sur leur sécurité. L'une des causes, pas la seule. C'est une déclaration forte venant du "
                "dirigeant d'une entreprise qui construit ces systèmes, et qui a son propre intérêt dans la façon dont on voit "
                "l'IA : elle mérite d'être lue à côté de travaux indépendants.\n\n"
                "Une dernière chose ne dépend pas de ce qu'il y a à l'intérieur : une réponse peut être fausse et avoir l'air "
                "sûre d'elle. Vérifiez.\n\n"
                "Sources : Dario Amodei, patron d'Anthropic, interrogé par Ross Douthat, 60 Minutes, CBS News, 13 décembre "
                "2026 : https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/"
            ),
        },
        {
            "name": "Étudier l'IA comme des biologistes",
            "link": BIO,
            "cards": ["c1", "c4", "d0", "d1", "d3"],
            "text": (
                "Sans plan à lire, des chercheurs étudient un modèle entraîné comme des biologistes étudient un être vivant : "
                "ils regardent à l'intérieur et fabriquent des outils pour voir ce que font les différentes parties. Ce travail "
                "s'appelle l'interprétabilité.\n\n"
                "La comparaison vient des chercheurs eux-mêmes. L'équipe d'Anthropic écrit que comprendre les modèles de langage "
                "ressemble aux défis des biologistes. Les êtres vivants naissent des règles simples de l'évolution et sont "
                "pourtant d'une complexité spectaculaire ; les modèles naissent de méthodes d'entraînement simples, et les "
                "mécanismes qui en sortent paraissent très complexes.\n\n"
                "Pourquoi ne pas observer les neurones, les plus petites pièces du modèle ? Chaque notion est répartie sur de "
                "nombreux neurones, et chaque neurone participe à de nombreuses notions : seul, il veut rarement dire quelque "
                "chose. Les chercheurs cherchent donc des motifs d'activité qui correspondent à des notions reconnaissables, "
                "appelés caractéristiques. Grâce à eux, ils suivent une partie du chemin entre la question et la réponse, et "
                "disent franchement que leurs outils n'éclairent que certaines demandes, et seulement en partie.\n\n"
                "C'est une science réelle, utile et jeune.\n\n"
                "Sources : Anthropic, On the Biology of a Large Language Model, 2025 : "
                "https://transformer-circuits.pub/2025/attribution-graphs/biology.html ; Anthropic, Mapping the Mind of a Large "
                "Language Model, 2024 : https://www.anthropic.com/research/mapping-mind-language-model"
            ),
        },
        {
            "name": "Un regard extérieur",
            "link": REVIEW,
            "cards": ["d0", "d2", "d4"],
            "text": (
                "Regarder à l'intérieur des modèles d'IA n'est pas le projet d'une seule entreprise, et les chercheurs "
                "extérieurs disent clairement où l'on en est.\n\n"
                "Deux chercheurs de l'université d'Amsterdam ont passé ce domaine en revue. Ils le décrivent comme une "
                "ingénierie à rebours : retrouver, dans ce qu'un réseau entraîné a appris, des notions et des étapes que des "
                "personnes peuvent comprendre. Leur revue va dans le même sens : les modèles rangent leurs connaissances dans "
                "des motifs d'activité, et les chercheurs construisent des méthodes pour les trouver et tester leur rôle.\n\n"
                "Elle est tout aussi nette sur les limites. Il reste à appliquer ces méthodes à de grands modèles complexes, à "
                "automatiser le travail et à passer de quelques exemples à une explication complète. Selon les auteurs, ces "
                "recherches pourraient aider à éviter des conséquences graves à mesure que les systèmes gagnent en puissance.\n\n"
                "Le bilan honnête est donc le même à l'intérieur et à l'extérieur des entreprises : on voit une partie de ce "
                "qu'il y a dans un modèle, pas tout. Anthropic reconnaît d'ailleurs que trouver l'ensemble des motifs de son "
                "modèle demanderait plus de calcul que son entraînement.\n\n"
                "Sources : Bereska et Gavves (université d'Amsterdam), Mechanistic Interpretability for AI Safety: A Review, "
                "2024 : https://arxiv.org/abs/2404.14082 ; Anthropic, Mapping the Mind of a Large Language Model, 2024 : "
                "https://www.anthropic.com/research/mapping-mind-language-model"
            ),
        },
    ],
})
