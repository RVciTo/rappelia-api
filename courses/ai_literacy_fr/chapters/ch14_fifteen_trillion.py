from typographie import fr

L4 = "https://ai.meta.com/blog/llama-4-multimodal-intelligence/"
IGPTBLOG = "https://openai.com/index/instruction-following/"
IGPT = "https://arxiv.org/abs/2203.02155"
TOKENS = "https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them"
L2 = "https://arxiv.org/abs/2307.09288"
C4 = "https://arxiv.org/abs/2104.08758"

CHAPTER = fr({
    "meta": {
        "id": "fifteen_trillion",
        "title": "Pourquoi une IA brute ne vous répond pas",
        "videoId": "207-fifteenTrillionB-FR",
        "durationSeconds": 40,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "Une IA brute n'a fait qu'une étape : lire, en devinant à chaque fois le morceau suivant. Elle parle bien, mais elle n'est pas encore utile : il lui faut une deuxième étape, avec des humains.",
    },
    "core": [
        ("Vous posez une question à une IA brute, et elle en ajoute d'autres au lieu de répondre. Pourquoi ?",
         "Elle est faite pour continuer un texte.",
         "Pensez à ce qu'elle a appris à faire", IGPTBLOG),
        ("Qu'appelle-t-on une IA « brute » ?",
         "Une IA qui n'a fait que la première étape : lire.",
         "Un apprentissage à peine commencé", IGPTBLOG),
        ("Pendant cette première lecture, quelle est la seule tâche de l'IA ?",
         "Deviner le morceau suivant, vérifier, corriger.",
         "Pensez à un texte à trous", IGPTBLOG),
        ("Après la lecture seule, qu'est-ce qui manque à une IA pour vous être utile ?",
         "Une deuxième étape : des humains lui montrent des réponses idéales et classent les siennes.",
         "Qui peut lui servir de guide ?", IGPT),
        ("En résumé, qu'apprend une IA en lisant, et qu'apprend-elle grâce aux retours humains ?",
         "Lire lui apprend à parler. Les retours humains lui apprennent à répondre.",
         "Une paire de verbes", IGPT),
        ("De quoi sont faites les données que lit Llama 4, un modèle de Meta ?",
         "De texte, d'images et de vidéos.",
         "Pas seulement de l'écrit", L4),
    ],
    "deeper": [
        ("Comment s'appelle la première étape, où l'IA apprend en lisant ?",
         "Le pré-entraînement.",
         "Ce qui précède la formation", IGPTBLOG),
        ("Sur combien de morceaux de données (tokens) Meta a-t-il entraîné Llama 4 ?",
         "Plus de 30 000 milliards.",
         "Bien plus qu'une bibliothèque", L4),
        ("Que peut être un token ?",
         "Un caractère, un morceau de mot, un mot entier ou un signe de ponctuation.",
         "La taille varie", TOKENS),
        ("Rendre un modèle de langage plus gros suffit-il à lui faire suivre ce que vous voulez ?",
         "Non. La taille seule ne le rend pas meilleur pour suivre votre intention.",
         "Pensez à un géant qui écoute mal", IGPT),
        ("Quand Meta a entraîné Llama 2, pourquoi lui a-t-il montré plus souvent les sources les plus factuelles ?",
         "Pour accroître ses connaissances et réduire les réponses inventées.",
         "La qualité avant la quantité", L2),
        ("Qu'est-ce que Meta a cherché à retirer des textes lus par Llama 2 ?",
         "Les sites connus pour contenir beaucoup d'informations personnelles sur des particuliers.",
         "Pensez aux annuaires", L2),
        ("Un filtre de mots interdits a nettoyé C4, un grand ensemble de pages web. Quels textes a-t-il retirés plus que les autres ?",
         "Ceux qui viennent de minorités ou qui parlent d'elles.",
         "Qui disparaît au tri ?", C4),
        ("Quel texte, écrit par personne, des chercheurs ont-ils trouvé dans C4 ?",
         "Du texte produit par des machines, comme des traductions automatiques.",
         "Pensez à un robot rédacteur", C4),
    ],
    "notes": [
        {
            "name": "Elle a lu avant de savoir répondre",
            "link": L4,
            "cards": ["c0", "c1", "c2", "c5", "d0", "d1", "d2"],
            "text": (
                "Avant de pouvoir vous aider, une IA lit. Cette première étape s'appelle le pré-entraînement : le modèle "
                "parcourt d'immenses quantités de données et, à chaque position, devine le morceau suivant, que l'on appelle "
                "un token. Il compare avec le vrai, puis se corrige. Encore et encore.\n\n"
                "L'échelle est difficile à imaginer. Meta dit avoir entraîné Llama 4 sur plus de 30 000 milliards de tokens. "
                "Il ne s'agit pas que de mots : le mélange réunit du texte, des images et des vidéos. Dans un texte, un token "
                "peut être un mot, un morceau de mot, un caractère ou un signe de ponctuation.\n\n"
                "Au bout de cette lecture, l'IA parle bien. Elle n'est pas encore utile pour autant. Elle est faite pour "
                "continuer un texte, pas pour suivre une consigne. Posez-lui « Quelle est la capitale de la France ? » : elle "
                "peut très bien enchaîner avec d'autres questions, comme le ferait une liste de quiz. Cet exemple est une "
                "illustration, pas une réponse relevée sur un modèle précis.\n\n"
                "Retenez la différence. Une réponse bien tournée montre que l'IA a beaucoup lu, pas qu'elle a compris ce que "
                "vous attendiez.\n\n"
                "Sources : Meta AI, The Llama 4 herd, 5 avril 2025 : https://ai.meta.com/blog/llama-4-multimodal-intelligence/ ; "
                "OpenAI, Aligning language models to follow instructions, 27 janvier 2022 : "
                "https://openai.com/index/instruction-following/"
            ),
        },
        {
            "name": "La deuxième étape : des humains",
            "link": IGPT,
            "cards": ["c3", "c4", "d3"],
            "text": (
                "Lire ne suffit pas à faire un assistant. Il faut une deuxième étape, et elle passe par des personnes.\n\n"
                "Des chercheurs d'OpenAI l'ont décrite pour un modèle appelé InstructGPT. D'abord, des humains montrent le "
                "comportement attendu : ils écrivent des réponses idéales, et le modèle apprend à les imiter. Ensuite, ils "
                "classent plusieurs réponses du modèle, de la meilleure à la moins bonne. Ces classements servent à "
                "l'entraîner encore.\n\n"
                "Les auteurs partent d'un constat simple : rendre un modèle de langage plus gros ne le rend pas, en soi, "
                "meilleur pour suivre l'intention de la personne. Un grand modèle peut produire des réponses fausses, nocives "
                "ou tout simplement inutiles. La taille et la lecture donnent des capacités. Les retours apprennent à s'en "
                "servir pour répondre à quelqu'un.\n\n"
                "Le chatbot que vous utilisez porte donc la trace de choix humains : ce que des personnes ont jugé être une "
                "bonne réponse.\n\n"
                "Sources : Ouyang et al. (OpenAI), Training language models to follow instructions with human feedback, 2022 : "
                "https://arxiv.org/abs/2203.02155"
            ),
        },
        {
            "name": "Ce qu'on lui donne à lire",
            "link": C4,
            "cards": ["d4", "d5", "d6", "d7"],
            "text": (
                "Ce qu'un modèle sait dépend de ce que des personnes ont choisi de lui faire lire.\n\n"
                "Meta l'a expliqué pour Llama 2, un modèle plus ancien. L'entreprise a montré plus souvent au modèle les "
                "sources les plus factuelles, pour accroître ses connaissances et réduire les réponses inventées. Elle a aussi "
                "cherché à écarter les sites connus pour rassembler beaucoup d'informations personnelles sur des "
                "particuliers.\n\n"
                "Des chercheurs ont, eux, examiné C4, un grand ensemble public de textes tirés du web. Ils y ont trouvé des "
                "sources inattendues, comme des brevets ou des sites militaires américains, et du texte produit par des "
                "machines, par exemple des traductions automatiques. Le filtre censé écarter des mots interdits avait retiré "
                "de façon disproportionnée des textes qui viennent de minorités ou qui parlent d'elles.\n\n"
                "La taille d'un ensemble de données dit donc peu de chose à elle seule. Ce qu'on garde, ce qu'on écarte et "
                "d'où cela vient pèsent sur ce que le modèle pourra savoir.\n\n"
                "Sources : Touvron et al. (Meta), Llama 2: Open Foundation and Fine-Tuned Chat Models, 2023 : "
                "https://arxiv.org/abs/2307.09288 ; Dodge et al., Documenting Large Webtext Corpora: A Case Study on the "
                "Colossal Clean Crawled Corpus, 2021 : https://arxiv.org/abs/2104.08758"
            ),
        },
    ],
})
