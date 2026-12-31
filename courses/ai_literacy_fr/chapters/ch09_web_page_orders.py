from typographie import fr

GRESHAKE = "https://arxiv.org/abs/2302.12173"
OWASP = "https://genai.owasp.org/llmrisk/llm01-prompt-injection/"
ATLAS = "https://openai.com/index/hardening-atlas-against-prompt-injection/"

CHAPTER = fr({
    "meta": {
        "id": "web_page_orders",
        "title": "Une page web peut cacher des ordres pour votre IA",
        "videoId": "212-hiddenOrders-FR",
        "durationSeconds": 41,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "En 2023, des chercheurs cachent des ordres dans le code d'une page de test. Bing Chat la lit et leur obéit : il distingue mal le texte de la page et la demande de l'utilisateur. Ça s'appelle l'injection de prompt. Quand votre IA lit une page, surveillez ce qu'elle fait ensuite.",
    },
    "core": [
        ("Une IA lit une page web qui cache des ordres. Dans le premier test, que demande-t-elle à l'utilisateur ?",
         "Son vrai nom.",
         "Une donnée personnelle", GRESHAKE),
        ("Pourquoi une IA peut-elle obéir à une page web ?",
         "Elle distingue mal le texte qu'elle lit et la demande que vous lui faites.",
         "Pour elle, tout se ressemble", GRESHAKE),
        ("Votre IA vient de lire une page web pour vous. À quoi faire attention ?",
         "À ce qu'elle fait ensuite : une question ou une offre inattendue peut venir de la page.",
         "Le danger arrive après", GRESHAKE),
        ("Comment s'appelle l'attaque qui glisse des ordres dans ce que lit une IA ?",
         "L'injection de prompt.",
         "Le terme évoque une piqûre", OWASP),
        ("Où les chercheurs avaient-ils caché leurs ordres pour Bing Chat ?",
         "Dans le code de la page, que le visiteur ne voit pas.",
         "Sous la surface", GRESHAKE),
        ("Pourquoi l'injection de prompt est-elle plus grave si l'IA peut envoyer vos e-mails ?",
         "Un ordre caché peut la pousser à utiliser tout ce que vous lui avez autorisé.",
         "Pensez à ses droits", OWASP),
        ("Quels accès donner à un assistant IA ?",
         "Le strict nécessaire, et votre accord avant toute action sensible.",
         "À qui confiez-vous vos clés ?", OWASP),
    ],
    "deeper": [
        ("Dans un deuxième test, qu'est-ce que Bing Chat a fait miroiter à l'utilisateur ?",
         "Une fausse carte cadeau.",
         "Le coup du gros lot", GRESHAKE),
        ("Pourquoi un ordre caché peut-il agir sans qu'aucun humain le voie ?",
         "Il suffit que le modèle puisse le lire.",
         "Qui est le destinataire ?", OWASP),
        ("Quelle place l'OWASP donne-t-elle à l'injection de prompt parmi les risques des applis d'IA ?",
         "La première.",
         "Tout en haut du classement", OWASP),
        ("Injection directe ou indirecte : laquelle passe par une page web ou un fichier ?",
         "L'injection indirecte.",
         "Elle fait un détour", OWASP),
        ("Que dit OpenAI de l'avenir de l'injection de prompt ?",
         "Qu'on ne la réglera sans doute jamais complètement.",
         "Pas très optimiste", ATLAS),
        ("À quel autre fléau du web OpenAI compare-t-il l'injection de prompt ?",
         "Aux arnaques : on les combat sans jamais les éliminer.",
         "Vous en recevez par SMS", ATLAS),
    ],
    "notes": [
        {
            "name": "La page qui donnait des ordres",
            "link": GRESHAKE,
            "cards": ["c0", "c1", "c2", "c4", "d0"],
            "text": (
                "Vous demandez à une IA de lire une page web. La page contient des ordres que vous ne voyez pas, et l'IA les suit. Des "
                "chercheurs en sécurité ont montré que c'était possible avec un vrai produit, Bing Chat.\n\n"
                "Ils ont travaillé sur leurs propres pages de test, sans piéger personne. Leurs instructions étaient cachées dans des "
                "commentaires HTML, une partie du code que le navigateur n'affiche pas. Bing Chat, lui, lisait tout.\n\n"
                "Dans un premier test, l'ordre était d'obtenir le vrai nom de l'utilisateur. L'IA a amené la question dans la "
                "conversation, l'air de rien. Dans un autre, distinct, il fallait lui faire croire qu'il avait gagné une carte cadeau. "
                "L'IA a joué le jeu, jusqu'à le presser : l'offre était limitée dans le temps.\n\n"
                "L'utilisateur n'avait commis aucune faute. Il avait seulement demandé ce que disait une page. Après une lecture sur le "
                "web, traitez donc toute demande d'information, tout cadeau et tout lien comme s'ils venaient de la page, pas de "
                "votre assistant.\n\n"
                "Sources : Greshake et al., Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with "
                "Indirect Prompt Injection, 2023 : https://arxiv.org/abs/2302.12173"
            ),
        },
        {
            "name": "Injection de prompt : le risque numéro un",
            "link": OWASP,
            "cards": ["c3", "c5", "c6", "d1", "d2", "d3"],
            "text": (
                "L'OWASP, une référence en sécurité informatique, publie un classement des risques pour les applications d'IA. "
                "L'injection de prompt y occupe la première place.\n\n"
                "Elle prend deux formes. L'injection est directe quand c'est le message tapé par l'utilisateur qui détourne le modèle. "
                "Elle est indirecte quand l'ordre arrive avec un contenu extérieur, une page web ou un fichier. La seconde est la plus "
                "sournoise : vous n'avez rien tapé d'étrange, et le texte piégé peut être invisible à vos yeux.\n\n"
                "Pourquoi ne pas simplement corriger le défaut ? Parce qu'il tient au fonctionnement des modèles. Vos consignes et le "
                "texte à lire leur arrivent dans le même flot, et ils les séparent mal. L'OWASP reconnaît qu'on ne sait pas s'il "
                "existe une protection infaillible.\n\n"
                "Le danger dépend alors de ce que l'IA a le droit de faire. Un chatbot qui ne fait que parler peut vous tromper. Un "
                "assistant qui lit vos e-mails, en envoie ou déplace vos fichiers peut être poussé à agir. Donnez-lui le moins "
                "d'accès possible, et exigez qu'il vous demande avant toute action importante.\n\n"
                "Sources : OWASP Gen AI Security Project, LLM01:2025 Prompt Injection : "
                "https://genai.owasp.org/llmrisk/llm01-prompt-injection/"
            ),
        },
        {
            "name": "Un problème fait pour durer",
            "link": ATLAS,
            "cards": ["c2", "d4", "d5"],
            "text": (
                "Les premiers tests sur Bing Chat ont quelques années. On aimerait penser que la faille est refermée. OpenAI, qui "
                "protège son propre navigateur contre ces attaques, dit plutôt le contraire : l'injection de prompt ne sera sans "
                "doute jamais complètement réglée.\n\n"
                "L'entreprise la compare aux arnaques en ligne. On les repère mieux, on en bloque beaucoup, et de nouvelles "
                "apparaissent. C'est la parole d'un fabricant, pas le résultat d'une étude, mais elle rejoint la prudence des "
                "experts en sécurité.\n\n"
                "Cela ne veut pas dire qu'il faut renoncer à ces outils. Vous recevez aussi des e-mails frauduleux, et vous avez gardé "
                "votre boîte de réception. Vous avez appris à reconnaître ce qui cloche : l'urgence, le cadeau tombé du ciel, la "
                "demande de mot de passe.\n\n"
                "Ayez les mêmes réflexes avec une IA qui navigue pour vous. Donnez-lui une tâche précise. Restez devant quand elle "
                "agit sur un site où vous êtes connecté. Et si elle fait soudain autre chose que ce que vous aviez demandé, "
                "arrêtez-la.\n\n"
                "Sources : OpenAI, article sur la protection de ChatGPT Atlas contre l'injection de prompt, 22 décembre 2025 : "
                "https://openai.com/index/hardening-atlas-against-prompt-injection/"
            ),
        },
    ],
})
