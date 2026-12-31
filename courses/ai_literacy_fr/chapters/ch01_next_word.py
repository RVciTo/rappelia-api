from typographie import fr

GPT3 = "https://arxiv.org/abs/2005.14165"
TIK = "https://github.com/openai/tiktoken"
OAI_TOK = "https://help.openai.com/fr-fr/articles/4936856"
GPT4 = "https://arxiv.org/abs/2303.08774"
SAMPLE = "https://arxiv.org/abs/1904.09751"
JI = "https://arxiv.org/abs/2202.03629"
TC = "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/"

CHAPTER = fr({
    "meta": {
        "id": "next_word",
        "title": "Votre chatbot ne vous répond pas, il prédit",
        "videoId": "201-nextWord-FR",
        "durationSeconds": 37,  # the uploaded French Short (ffprobe, 2026-12-16 new voice render)
        "summary": "Complétez : « La capitale de la France est... » Un chatbot fait pareil. Sans outil de recherche, il ne vérifie rien : il note chaque morceau de texte qu'il connaît, en choisit un probable, puis recommence. D'où ses phrases si fluides, et ses erreurs dites avec le même aplomb.",
    },
    "core": [
        ("« La capitale de la France est... » Quel mot obtient la meilleure note chez un chatbot ?",
         "Paris. En général, c'est donc lui qui sort.",
         "Complétez de tête", GPT3),
        ("Sans outil de recherche, comment un chatbot fabrique-t-il sa réponse ?",
         "Il prédit : il choisit un morceau de texte probable, l'ajoute, puis recommence.",
         "Pensez au clavier de votre téléphone", GPT3),
        ("Sans outil de recherche, un chatbot affirme d'un ton fluide et assuré qu'un musée tout proche ouvre le lundi. Que consulter avant d'y aller ?",
         "Les horaires du musée lui-même. Le chatbot prédit du texte probable : une phrase assurée n'est pas une preuve.",
         "Qui gère le lieu ?", GPT4),
        ("Un chatbot peut lire « strawberry » en trois morceaux : « st », « raw », « berry ». Comment s'appellent ces morceaux ?",
         "Des tokens. Un token, c'est un mot court ou un bout de mot.",
         "Le mot vient de l'anglais", OAI_TOK),
        ("Où un chatbot a-t-il appris quel morceau vient après quel autre ?",
         "À l'entraînement, en lisant des milliards de mots.",
         "Bien avant votre question", GPT3),
        ("Pourquoi la même question peut-elle donner deux réponses différentes ?",
         "Le choix comporte une petite part de hasard : un morceau moins bien noté sort parfois.",
         "Ce n'est pas un distributeur de boissons", SAMPLE),
    ],
    "deeper": [
        ("Que devient le texte d'un modèle qui prend toujours le morceau le mieux noté ?",
         "Il devient plat et se répète.",
         "La prudence a un prix", SAMPLE),
        ("Parmi combien de tokens GPT-4o choisit-il, environ ?",
         "Environ 200 000.",
         "Plus qu'un gros dictionnaire", TIK),
        ("Dans quelle unité les services d'IA mesurent-ils l'usage et les limites ?",
         "En tokens : c'est ce que le modèle lit et écrit.",
         "Pensez à un compteur", OAI_TOK),
        ("Noter, choisir, recommencer : à quel moment le chatbot vérifie-t-il que sa phrase est vraie ?",
         "À aucun. Rien dans cette boucle ne contrôle les faits.",
         "Cherchez l'étape manquante", GPT3),
        ("Que dit OpenAI de la fiabilité de GPT-4 dans son rapport technique ?",
         "Que le modèle n'est pas totalement fiable : il peut inventer des faits.",
         "L'aveu du fabricant", GPT4),
        ("Les textes d'IA sont devenus plus fluides. Quel défaut est resté, selon une revue de la recherche ?",
         "Les systèmes inventaient toujours du contenu.",
         "Bien écrit, et pourtant...", JI),
    ],
    "notes": [
        {
            "name": "Noter, choisir, recommencer",
            "link": GPT3,
            "cards": ["c0", "c1", "c4", "c5", "d0", "d3"],
            "text": (
                "Complétez : « La capitale de la France est... » Vous avez pensé à Paris. Un chatbot fait à peu près la même "
                "chose. Sans outil de recherche, il ne va pas chercher la réponse : il donne une note à chaque morceau de "
                "texte qu'il connaît, en choisit un probable, l'ajoute, puis recommence.\n\n"
                "Paris a la meilleure note, donc Paris sort en général. Pas toujours : la plupart des applis ajoutent un peu de "
                "hasard au tirage, et un morceau moins bien noté passe de temps en temps. C'est pour cela que la même question "
                "peut donner deux réponses différentes.Ce hasard a son utilité. Des chercheurs ont montré qu'un modèle qui "
                "prend toujours le premier choix écrit des textes plats, qui tournent en rond.\n\n"
                "Les notes, elles, viennent de l'entraînement. Avant de parler à qui que ce soit, le modèle a lu des milliards de "
                "mots et retenu quels morceaux suivent souvent quels autres.\n\n"
                "Tout ce qu'écrit un chatbot sort de cette boucle. La phrase sonne juste parce que chaque morceau était "
                "probable. Aucune étape ne vérifie qu'elle est vraie.\n\n"
                "Sources : Brown et al. (OpenAI), Language Models are Few-Shot Learners, 2020, l'article sur GPT-3 : "
                "https://arxiv.org/abs/2005.14165 ; Holtzman et al., The Curious Case of Neural Text Degeneration, 2019 : "
                "https://arxiv.org/abs/1904.09751"
            ),
        },
        {
            "name": "Des morceaux appelés tokens",
            "link": TIK,
            "cards": ["c3", "d1", "d2"],
            "text": (
                "Un chatbot ne lit ni lettre par lettre, ni tout à fait mot par mot. Il lit par morceaux. Écrit seul, "
                "« strawberry » (fraise, en anglais) est découpé en « st », « raw », « berry ». Ces morceaux s'appellent des "
                "tokens. Un token peut être un mot entier, un bout de mot, un seul caractère ou un signe de ponctuation.\n\n"
                "La liste complète des tokens d'un modèle forme son vocabulaire. Celui de GPT-4o en compte environ 200 000. "
                "Chacun porte un numéro, et le modèle ne manipule que ces numéros. En anglais, OpenAI donne un ordre de "
                "grandeur : 100 tokens font à peu près 75 mots.\n\n"
                "Le découpage dépend de ce qui précède. Dans une phrase, « strawberry » arrive avec l'espace qui le sépare du mot "
                "d'avant, et GPT-4o en fait un seul token. Écrit seul, sans espace, il se casse en trois. Chaque modèle a sa "
                "propre liste : un numéro valable chez l'un ne veut rien dire chez l'autre.\n\n"
                "Comme le token est l'unité de travail du modèle, c'est aussi celle des services d'IA, qui comptent en tokens "
                "l'usage, les limites et les prix.\n\n"
                "Sources : tiktoken, la bibliothèque d'OpenAI qui contient le découpage de GPT-4o (o200k_base) : "
                "https://github.com/openai/tiktoken ; OpenAI, Comprendre et compter les tokens : "
                "https://help.openai.com/fr-fr/articles/4936856"
            ),
        },
        {
            "name": "Fluide ne veut pas dire vrai",
            "link": JI,
            "cards": ["c2", "d4", "d5"],
            "text": (
                "Un chatbot dit le vrai et le faux sur le même ton. Ses phrases coulent bien parce qu'il a appris, sur une masse "
                "de textes humains, ce qui vient d'habitude après quoi. Cela favorise ce qui ressemble à une bonne réponse. "
                "Cela ne garantit pas qu'elle soit bonne.\n\n"
                "Deux questions suffisent pour le voir. « C'est quoi, un trou noir ? » Réponse claire et juste : une région de "
                "l'espace où la gravité est si forte que même la lumière ne peut pas s'en échapper. « Combien de R dans "
                "strawberry ? » Les meilleurs chatbots ont répondu deux. Il y en a trois. Même boucle, même aplomb.\n\n"
                "Les fabricants le disent aussi. Le rapport technique d'OpenAI sur GPT-4 prévient que le modèle n'est pas "
                "totalement fiable, qu'il invente des faits et fait des erreurs de raisonnement. Des chercheurs indépendants "
                "arrivent au même constat : les textes générés ont gagné en fluidité, mais les systèmes continuent d'inventer.\n\n"
                "Le ton d'un chatbot vous renseigne sur son style, pas sur son exactitude. Une date, un nom ou un chiffre compte "
                "pour vous ? Allez le lire ailleurs.\n\n"
                "Sources : OpenAI, GPT-4 Technical Report, 2023 : https://arxiv.org/abs/2303.08774 ; Ji et al. (Hong Kong "
                "University of Science and Technology), Survey of Hallucination in Natural Language Generation, 2022 : "
                "https://arxiv.org/abs/2202.03629 ; TechCrunch, Why AI can't spell 'strawberry', 27 août 2024 : "
                "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/"
            ),
        },
    ],
})
