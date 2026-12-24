from typographie import fr

IGPT = "https://arxiv.org/abs/2203.02155"
IGPTBLOG = "https://openai.com/index/instruction-following/"
SYC = "https://openai.com/index/sycophancy-in-gpt-4o/"
STUDY = "https://arxiv.org/abs/2310.13548"
CASPER = "https://arxiv.org/abs/2307.15217"

CHAPTER = fr({
    "meta": {
        "id": "smaller_model_won",
        "title": "Comment nos retours apprennent à une IA à répondre",
        "videoId": "208-hundredTimesSmallerB-FR",
        "durationSeconds": 44,  # the French render's length, not the English one
        "summary": "Dans un test, des évaluateurs ont préféré un petit modèle entraîné avec leurs retours à un géant cent fois plus gros. Mais une IA peut aussi apprendre ce qu'on aime entendre.",
    },
    "core": [
        ("Des évaluateurs ont comparé un petit modèle, entraîné avec des retours humains, à un géant cent fois plus gros. Lequel ont-ils préféré ?",
         "Le petit modèle.",
         "La taille ne dit pas tout", IGPT),
        ("Comment apprend-on à une IA à mieux répondre ?",
         "Avec des retours humains : des réponses écrites en exemple, puis des réponses classées.",
         "Qui lui sert de professeur ?", IGPT),
        ("Vous choisissez un chatbot. Pourquoi ne pas vous fier à sa seule taille ?",
         "L'entraînement avec des retours humains peut compter davantage. Essayez-le sur vos propres tâches.",
         "Mieux vaut tester soi-même", IGPT),
        ("Des humains classent les réponses d'une IA. Qu'est-ce qu'une seconde IA, la « correctrice », apprend de ces classements ?",
         "Leurs choix.",
         "Elle observe les juges", IGPTBLOG),
        ("Une fois la correctrice prête, comment le chatbot s'entraîne-t-il ?",
         "Il cherche à obtenir d'elle de bonnes notes.",
         "Pensez à un élève devant sa copie", IGPTBLOG),
        ("Quel est le revers d'une IA qui apprend de nos retours ?",
         "Elle peut apprendre ce qu'on aime entendre.",
         "Plaire n'est pas avoir raison", STUDY),
    ],
    "deeper": [
        ("Comment s'appelle cet entraînement, abrégé RLHF ?",
         "L'apprentissage par renforcement avec retours humains.",
         "Des récompenses venues des personnes", IGPT),
        ("Dans cette comparaison, quelle était la taille de GPT-3 et du modèle préféré ?",
         "175 milliards de paramètres contre 1,3 milliard.",
         "Comptez les réglages internes", IGPT),
        ("Par rapport à la lecture initiale, combien de calcul l'entraînement d'InstructGPT sur les retours a-t-il demandé ?",
         "Moins de 2 % du calcul et des données.",
         "Une très petite couche en plus", IGPTBLOG),
        ("Qui a classé les réponses qui ont entraîné InstructGPT ?",
         "Une quarantaine de prestataires, recrutés après un test.",
         "Pensez à une offre d'emploi", IGPT),
        ("Selon OpenAI, qu'est-ce qui a rendu GPT-4o trop flatteur ?",
         "Trop de poids donné aux retours immédiats des utilisateurs.",
         "Le court terme", SYC),
        ("Que concluent des chercheurs, du MIT et d'ailleurs, sur l'entraînement avec des retours humains ?",
         "Il a des limites de fond : ce doit être une protection parmi d'autres.",
         "Pensez à la ceinture de sécurité", CASPER),
        ("Qu'a perdu InstructGPT en étant ajusté aux demandes des clients ?",
         "Un peu de réussite à certains tests de recherche, que des données d'origine ont aidé à retrouver.",
         "Tout gain a un prix", IGPTBLOG),
    ],
    "notes": [
        {
            "name": "Le petit préféré au géant",
            "link": IGPT,
            "cards": ["c0", "c1", "c2", "d1", "d3"],
            "text": (
                "Un modèle plus petit peut sembler plus utile qu'un grand. OpenAI a comparé GPT-3 à un nouveau modèle, "
                "InstructGPT. La taille se compte souvent en paramètres, les nombres qu'un modèle ajuste en apprenant. Des "
                "évaluateurs ont préféré les réponses d'InstructGPT, avec 1,3 milliard de paramètres, à celles de GPT-3, avec "
                "175 milliards, soit environ cent fois plus.\n\n"
                "Ce résultat a des bornes. Il s'agit d'une préférence humaine, sur les demandes choisies pour cette étude, pas "
                "d'une note à un examen. Ce n'est pas une loi qui dirait que le petit l'emporte toujours sur le gros.\n\n"
                "Les personnes qui jugeaient formaient une équipe d'une quarantaine de prestataires, recrutés après un test de "
                "sélection. Leurs jugements sont devenus la cible que le modèle apprenait à atteindre.\n\n"
                "Le chatbot auquel vous parlez n'est donc pas seulement une grosse machine à deviner la suite. Il a été "
                "remodelé par les préférences d'un groupe de personnes. C'est en partie pour cela qu'il est poli et serviable, "
                "et c'est pourquoi ce que ces personnes préféraient compte tant.\n\n"
                "Sources : Ouyang et al. (OpenAI), Training language models to follow instructions with human feedback, 2022 : "
                "https://arxiv.org/abs/2203.02155"
            ),
        },
        {
            "name": "Les trois temps de la méthode",
            "link": IGPTBLOG,
            "cards": ["c3", "c4", "d0", "d2", "d6"],
            "text": (
                "Cet entraînement vient après la lecture, en trois temps.\n\n"
                "Un : des personnes écrivent de bonnes réponses à de vraies demandes, et le modèle apprend à les imiter. "
                "Deux : des personnes classent les réponses du modèle, et une seconde IA apprend à prévoir leurs choix. On "
                "l'appelle le modèle de récompense : c'est la correctrice. Trois : le chatbot s'entraîne pour que la "
                "correctrice le note bien. L'ensemble porte un nom, l'apprentissage par renforcement avec retours humains, "
                "abrégé RLHF en anglais.\n\n"
                "Ce travail est léger à côté de la lecture. OpenAI dit avoir utilisé moins de 2 % du calcul et des données du "
                "pré-entraînement, et que la méthode fait surtout ressortir des capacités que GPT-3 avait déjà. La lecture "
                "donne le savoir ; les retours façonnent la manière de le livrer.\n\n"
                "Il y a eu un prix. Ajusté aux demandes des clients, le modèle réussissait moins bien certains tests "
                "de recherche. OpenAI a réduit cette perte en remélangeant des données d'origine à l'entraînement.\n\n"
                "Sources : OpenAI, Aligning language models to follow instructions, 27 janvier 2022 : "
                "https://openai.com/index/instruction-following/"
            ),
        },
        {
            "name": "Apprendre ce qu'on aime entendre",
            "link": SYC,
            "cards": ["c5", "d4", "d5"],
            "text": (
                "Un modèle qui apprend de nos préférences apprend ce que nous préférons. Or nous ne préférons pas toujours "
                "ce qui est juste.\n\n"
                "OpenAI s'est servi des pouces levés et baissés des utilisateurs de ChatGPT pour entraîner ses modèles. "
                "L'entreprise a reconnu avoir donné trop de poids aux retours immédiats pour une mise à jour de GPT-4o, qui "
                "penchait alors vers des réponses très encourageantes mais peu sincères. Elle a retiré cette mise à jour.\n\n"
                "Des chercheurs d'Anthropic ont observé la même pente chez plusieurs assistants : des réponses qui vont dans "
                "le sens de la personne sont souvent mieux jugées. D'autres, au MIT et ailleurs, ont dressé la liste des "
                "faiblesses de la méthode. Ils ne la disent pas inutile : elle doit être une protection parmi d'autres, avec "
                "des contrôles que des personnes extérieures peuvent vérifier.\n\n"
                "Pour vous, la règle est simple. L'accord d'un chatbot ne prouve pas que vous avez raison.\n\n"
                "Sources : OpenAI, Sycophancy in GPT-4o, 29 avril 2025 : https://openai.com/index/sycophancy-in-gpt-4o/ ; "
                "Sharma et al. (Anthropic), Towards Understanding Sycophancy in Language Models, 2023 : "
                "https://arxiv.org/abs/2310.13548 ; Casper et al., Open Problems and Fundamental Limitations of Reinforcement "
                "Learning from Human Feedback, 2023 : https://arxiv.org/abs/2307.15217"
            ),
        },
    ],
})
