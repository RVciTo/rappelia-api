from typographie import fr

LOST = "https://arxiv.org/abs/2307.03172"
LOSTPDF = "https://arxiv.org/pdf/2307.03172"
LIM25 = "https://arxiv.org/abs/2508.07479"
OAI_TOK = "https://help.openai.com/fr-fr/articles/4936856"

CHAPTER = fr({
    "meta": {
        "id": "lost_in_middle",
        "title": "Perdu au milieu",
        "videoId": "210-lostInTheMiddle-FR",
        "durationSeconds": 38,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "Au milieu d'un long texte, votre IA peut rater l'essentiel. Avec 20 documents, GPT-3.5 trouvait la bonne réponse 75,8 % du temps quand elle était dans le premier, et 53,8 % quand elle était au milieu : moins bien que sans aucun document. Mettez l'essentiel au début ou à la fin.",
    },
    "core": [
        ("Une IA reçoit vingt documents, un seul contient la réponse. À quelle place la rate-t-elle le plus ?",
         "Au milieu : à peine plus d'une bonne réponse sur deux.",
         "Là où l'on décroche aussi", LOSTPDF),
        ("Pourquoi un chatbot peut-il passer à côté d'une information que vous lui avez donnée ?",
         "Il utilise mieux le début et la fin d'un long texte que le milieu.",
         "Tout dépend de l'endroit", LOST),
        ("Vous collez un long texte dans un chatbot. Où mettre l'essentiel ?",
         "Au début ou à la fin.",
         "Évitez le ventre mou", LOST),
        ("La réponse était au milieu des documents. Que valait le score de l'IA, comparé à celui obtenu sans aucun document ?",
         "Il était un peu moins bon.",
         "Le résultat a surpris", LOST),
        ("Comment s'appelle tout ce qu'un modèle peut lire d'un coup ?",
         "Sa fenêtre de contexte.",
         "Au-delà, il ne voit plus", OAI_TOK),
        ("Un chatbot affirme qu'un long document ne parle pas d'un sujet. Que faire ?",
         "Cherchez le mot vous-même dans le document.",
         "Ctrl+F ne se fatigue pas", LOST),
    ],
    "deeper": [
        ("Réponse dans le premier document : quel score pour GPT-3.5 ?",
         "75,8 % de bonnes réponses.",
         "Sa meilleure place", LOSTPDF),
        ("Début ou fin d'un long texte : quelle place aidait le plus GPT-3.5 ?",
         "Le début. La fin aidait aussi, mais moins.",
         "Les deux bords ne se valent pas", LOSTPDF),
        ("On trace le score selon la place de la réponse. Quelle forme a la courbe ?",
         "Un U : haute aux deux bouts, creuse au centre.",
         "Pensez à une lettre", LOST),
        ("Pourquoi une fenêtre de contexte plus grande ne règle-t-elle pas forcément le problème ?",
         "Pouvoir lire plus de texte ne veut pas dire mieux s'en servir.",
         "Un plus grand sac, mieux rangé ?", LOST),
        ("En 2025, des chercheurs ont refait l'essai avec des modèles plus récents. Qu'ont-ils constaté ?",
         "Tous les modèles testés peinaient encore au milieu.",
         "Deux ans après, où en est-on ?", LIM25),
        ("Vous avez dix documents à faire lire à un chatbot. Comment limiter les oublis ?",
         "Posez vos questions sur un seul document à la fois.",
         "Découpez le travail", LOST),
    ],
    "notes": [
        {
            "name": "Le début, la fin, et le reste",
            "link": LOST,
            "cards": ["c1", "c2", "c4", "c5", "d2", "d3", "d5"],
            "text": (
                "Glissez une information au milieu d'un long texte, et votre IA risque de la rater. Elle se sert mieux de ce qui se "
                "trouve tout au début ou tout à la fin.\n\n"
                "Ce qu'un modèle lit d'un coup s'appelle sa fenêtre de contexte. Elle se mesure en tokens, ces morceaux de texte qu'il "
                "manipule, et tout s'y entasse : votre question, les documents collés, la conversation depuis le début. Des chercheurs "
                "ont voulu savoir si un modèle lisait toute cette fenêtre avec la même attention. Non. Le score dessine un U, haut "
                "aux deux bouts et creux au centre. Les versions à plus grande fenêtre ne s'en sortaient pas forcément mieux.\n\n"
                "Cela change deux ou trois habitudes. Dans un long message, placez la question ou le point clé en tête, ou gardez-le "
                "pour la fin. Si vous avez plusieurs documents, prenez-les un par un. Ne collez que la partie utile quand vous la "
                "connaissez.\n\n"
                "Méfiez-vous surtout des absences. « Le document n'en parle pas » veut parfois dire « je suis passé à côté ». Une "
                "recherche de mot dans le fichier prend dix secondes, et elle ne saute aucune page.\n\n"
                "Sources : Liu et al. (Stanford, Berkeley, Samaya AI), Lost in the Middle: How Language Models Use Long Contexts, "
                "2023 : https://arxiv.org/abs/2307.03172"
            ),
        },
        {
            "name": "Vingt documents, une réponse",
            "link": LOSTPDF,
            "cards": ["c0", "c3", "d0", "d1"],
            "text": (
                "L'expérience est simple. On donne à l'IA une question et vingt documents, dont un seul contient la réponse. On "
                "déplace ce document de la première à la dernière place, et on compte les bonnes réponses.\n\n"
                "Avec GPT-3.5, un modèle qui a fait tourner ChatGPT, voici ce que cela donne. Réponse dans le premier document : 75,8 %. "
                "Dans le dixième : 53,8 %. Dans le vingtième : 63,2 %. La fin vaut mieux que le milieu, sans rattraper le début.\n\n"
                "Le chiffre le plus étonnant est ailleurs. Sans aucun document, en répondant de mémoire, le même modèle avait juste "
                "56,1 % du temps. Autrement dit, quand la bonne réponse se trouvait au milieu de la pile, il aurait mieux fait de ne "
                "rien lire.\n\n"
                "Les chercheurs ont recommencé avec dix puis trente documents, et avec un exercice plus mécanique : retrouver une "
                "valeur dans une longue liste de codes. Ces scores précis datent, les modèles ont changé depuis. Le conseil, lui, ne "
                "coûte rien : l'essentiel d'abord, ou l'essentiel en dernier.\n\n"
                "Sources : texte intégral, tableau 1 et annexe G.2, Liu et al., 2023 : https://arxiv.org/pdf/2307.03172"
            ),
        },
        {
            "name": "Et les modèles récents ?",
            "link": LIM25,
            "cards": ["c1", "c4", "d4"],
            "text": (
                "On pourrait croire le problème réglé. Les modèles d'aujourd'hui acceptent des textes bien plus longs que ceux de la "
                "première étude. Des chercheurs ont donc refait l'essai, deux ans plus tard, avec des modèles plus récents : Llama 3, "
                "Mistral, Qwen et Gemma.\n\n"
                "Le creux du milieu était toujours là, chez tous les modèles testés. Ils ont aussi remarqué quand il se creuse le plus : "
                "tant que le texte occupe jusqu'à la moitié de la fenêtre de contexte, l'effet est fort. Quand la fenêtre se remplit "
                "presque entièrement, il s'atténue.\n\n"
                "Il faut rester prudent. Tous les travaux ne concordent pas : un autre test, la même année, trouve la plupart des "
                "modèles actuels plus solides sur ce point. Selon le modèle, la longueur du texte et la question, vous verrez donc "
                "l'effet ou non.\n\n"
                "Vous n'avez aucun moyen simple de le savoir à l'avance. Gardez l'habitude : le plus important au début ou à la fin, et "
                "une vérification quand la réponse compte.\n\n"
                "Sources : Positional Biases Shift as Inputs Approach Context Window Limits, COLM 2025 : "
                "https://arxiv.org/abs/2508.07479 ; le test plus favorable est LongPiBench, ACL Findings 2025"
            ),
        },
    ],
})
