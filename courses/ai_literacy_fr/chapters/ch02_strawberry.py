from typographie import fr

TC = "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/"
TIK = "https://github.com/openai/tiktoken"
OAI_TOK = "https://help.openai.com/fr-fr/articles/4936856"
TOKPAGE = "https://platform.openai.com/tokenizer"
PETROV = "https://arxiv.org/abs/2305.15425"
YJ = "https://www.artfish.ai/p/all-languages-are-not-created-tokenized"

CHAPTER = fr({
    "meta": {
        "id": "strawberry",
        "title": "Combien de R dans « strawberry » ?",
        "videoId": "203-strawberry-FR",
        "durationSeconds": 36,  # the uploaded French Short (ffprobe, 2026-12-16 new voice render)
        "summary": "En 2024, les meilleurs chatbots voyaient deux R dans « strawberry » (fraise, en anglais). Il y en a trois. L'explication probable : le modèle ne voit pas les lettres. Le texte est d'abord découpé en tokens, et dans une question, GPT-4o lit ce mot comme un seul numéro. Lui demander d'épeler d'abord aide, en général.",
    },
    "core": [
        ("« Combien de R dans strawberry ? » Que répondaient les meilleurs chatbots ?",
         "Deux. Il y en a trois.",
         "Comptez d'abord vous-même", TC),
        ("Pourquoi un chatbot compte-t-il mal les R de « strawberry » ?",
         "Sans doute parce qu'il ne voit pas les lettres : le mot lui arrive sous la forme d'un seul numéro.",
         "Que reçoit-il vraiment ?", TC),
        ("Vous voulez qu'un chatbot compte les lettres d'un mot. Comment l'aider ?",
         "Demandez-lui d'abord d'épeler le mot, puis de compter.",
         "Comme à la dictée", TOKPAGE),
        ("Qu'arrive-t-il à votre question avant que le modèle la lise ?",
         "Elle est découpée en tokens, et chaque token devient un numéro.",
         "Une étape que vous ne voyez pas", TC),
        ("Pourquoi épeler un mot aide-t-il un chatbot à compter ses lettres ?",
         "Une fois épelé, le mot donne un token par lettre. Le modèle peut enfin les lire.",
         "Qu'est-ce qui devient visible ?", TIK),
        ("Un chatbot a épelé le mot avant de compter. Pourquoi peut-il encore se tromper ?",
         "Parce qu'il prédit toujours : il peut sauter ou doubler une lettre.",
         "Plus facile, pas infaillible", TOKPAGE),
    ],
    "deeper": [
        ("« strawberry » fait un token dans une phrase et trois quand il est seul. Qu'est-ce qui change ?",
         "L'espace placé devant le mot modifie le découpage.",
         "Regardez juste avant le mot", TIK),
        ("Pourquoi ne pas faire lire les modèles lettre par lettre ?",
         "Cela demanderait trop de calcul aux modèles actuels.",
         "Une question de coût", TC),
        ("« Il ne voit pas les lettres » : pourquoi parler d'explication probable, et pas de preuve ?",
         "Elle colle aux faits, mais personne n'a suivi pas à pas comment le modèle arrive à sa réponse.",
         "Une bonne piste d'enquêteur", TC),
        ("Pourquoi un numéro de token de GPT-4o ne sert-il à rien avec un autre modèle ?",
         "Chaque modèle découpe le texte avec sa propre liste.",
         "Comme des plans de métro", OAI_TOK),
        ("Où voir comment une phrase est découpée en tokens ?",
         "Sur la page Tokenizer d'OpenAI : on colle un texte, le découpage s'affiche.",
         "Le fabricant a un outil", TOKPAGE),
        ("Le même texte, traduit, peut demander bien plus de tokens d'une langue à l'autre. Jusqu'à combien de fois plus ?",
         "Jusqu'à 15 fois plus, selon une étude.",
         "L'écart est énorme", PETROV),
        ("Votre langue demande plus de tokens que l'anglais. Quelle conséquence sur le prix ?",
         "Le même message coûte plus cher, car les services facturent au token.",
         "Regardez la facture", PETROV),
    ],
    "notes": [
        {
            "name": "Ce que le modèle reçoit à la place des lettres",
            "link": TC,
            "cards": ["c0", "c1", "c3", "d0", "d1", "d2"],
            "text": (
                "Combien de R dans strawberry ? Les meilleurs chatbots, GPT-4o et Claude compris, répondaient deux. Il y en a "
                "trois.\n\n"
                "L'explication probable : le modèle ne voit jamais ces lettres. Avant d'être lu, un texte est découpé en morceaux, les tokens, et chaque token devient un numéro. Dans une "
                "question, GPT-4o reçoit « strawberry » comme un seul token, le numéro 101830. Dix lettres, un numéro. Compter les "
                "R revient à deviner ce qu'il y a dedans.\n\n"
                "Un détail surprend : écrit seul, sans espace devant, le même mot se casse en trois morceaux, « st », « raw », "
                "« berry ». Cela n'arrange rien, les lettres restent cachées. Alors pourquoi ne pas donner les lettres au modèle ? "
                "Ce serait sans doute mieux, selon un avis recueilli par TechCrunch, mais le calcul serait trop lourd pour les "
                "modèles actuels.\n\n"
                "Reste une nuance. Cette explication est probable, elle n'est pas démontrée : personne ne sait encore suivre chaque "
                "étape qui mène un modèle à une réponse. Et les modèles changent d'une version à l'autre.\n\n"
                "Sources : TechCrunch, Why AI can't spell 'strawberry', 27 août 2024, avec Matthew Guzdial (université de "
                "l'Alberta) et Sheridan Feucht (Northeastern University) : "
                "https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/ ; tiktoken, découpage o200k_base de GPT-4o : "
                "https://github.com/openai/tiktoken"
            ),
        },
        {
            "name": "Faites-le épeler d'abord",
            "link": TOKPAGE,
            "cards": ["c2", "c4", "c5", "d4"],
            "text": (
                "Une consigne simple règle souvent le problème : « Épelle strawberry lettre par lettre, puis compte les R. » Le "
                "chatbot écrit s-t-r-a-w-b-e-r-r-y, et en trouve trois.\n\n"
                "Les tokens expliquent pourquoi. Écrit avec des tirets, le mot donne dix tokens chez GPT-4o, un par lettre. Or le "
                "modèle relit tout ce qu'il vient d'écrire avant de continuer. Les lettres font désormais partie de son texte : il "
                "n'a plus à deviner ce que cache un numéro.\n\n"
                "Cela aide en général, pas à coup sûr. Le modèle prédit toujours un token après l'autre, et il peut sauter une "
                "lettre ou en doubler une. Pour une grille de mots croisés ou un nombre de caractères à respecter, recomptez "
                "vous-même.\n\n"
                "Envie de voir le découpage ? La page Tokenizer d'OpenAI colore les tokens de n'importe quel texte. Essayez un mot "
                "seul, puis le même au milieu d'une phrase, puis épelé. Les morceaux changent à chaque fois.\n\n"
                "Sources : OpenAI, page Tokenizer : https://platform.openai.com/tokenizer ; tiktoken, la bibliothèque d'OpenAI : "
                "https://github.com/openai/tiktoken"
            ),
        },
        {
            "name": "Toutes les langues ne coûtent pas pareil",
            "link": PETROV,
            "cards": ["d3", "d5", "d6"],
            "text": (
                "Le même message peut demander beaucoup plus de tokens dans une langue que dans une autre. Comme les services d'IA "
                "comptent en tokens, cet écart a un prix.\n\n"
                "Une équipe universitaire a comparé le découpage d'un même texte traduit dans de nombreuses langues. La longueur "
                "varie parfois du simple au quinzuple, et l'écart subsiste avec des outils conçus pour être multilingues. Les "
                "auteurs y voient trois désavantages : une facture plus élevée, un traitement plus lent, et moins de place pour le "
                "contenu dans ce que le modèle peut lire d'un coup.\n\n"
                "Une autre analyse a passé de courts messages en 52 langues dans les outils d'OpenAI. L'anglais était le plus "
                "économe, avec 7 tokens par message en valeur médiane. Le birman était le plus gourmand : 72. Le hindi et le "
                "bengali en demandaient environ cinq fois plus que l'anglais.\n\n"
                "Ces chiffres valent pour les outils testés. Chaque modèle découpe à sa façon : pour connaître le coût d'un texte en "
                "français, mesurez-le avec l'outil du modèle que vous utilisez.\n\n"
                "Sources : Petrov et al. (université d'Oxford), Language Model Tokenizers Introduce Unfairness Between Languages, "
                "2023 : https://arxiv.org/abs/2305.15425 ; Yennie Jun, All languages are NOT created (tokenized) equal, 2023 : "
                "https://www.artfish.ai/p/all-languages-are-not-created-tokenized"
            ),
        },
    ],
})
