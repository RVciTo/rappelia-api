from typographie import fr

KOJIMA = "https://arxiv.org/abs/2205.11916"
KOJIMAPDF = "https://arxiv.org/pdf/2205.11916"
COT25 = "https://arxiv.org/abs/2506.07142"
FAITH = "https://www.anthropic.com/research/reasoning-models-dont-say-think"

CHAPTER = fr({
    "meta": {
        "id": "five_words",
        "title": "Étape par étape",
        "videoId": "211-stepByStep-FR",
        "durationSeconds": 43,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "En 2022, une phrase a rendu une IA quatre fois meilleure à un test de maths : « Réfléchissons étape par étape » (en anglais dans l'étude). Depuis, beaucoup d'IA le font d'elles-mêmes. Étape par étape, une IA peut mieux répondre, mais vérifiez ses étapes.",
    },
    "core": [
        ("Seize balles, la moitié de golf, dont la moitié sont bleues. Une IA répond huit. Que trouve-t-elle quand on lui demande de réfléchir étape par étape ?",
         "Quatre, la bonne réponse.",
         "Divisez, puis divisez encore", KOJIMAPDF),
        ("Pourquoi écrire les étapes peut-il aider une IA à mieux répondre ?",
         "Chaque étape écrite sert d'appui à la suivante.",
         "Comme poser une opération", KOJIMAPDF),
        ("Une IA affiche un raisonnement bien rangé. Que faut-il faire quand même ?",
         "Vérifier ses étapes : elles ne sont pas toujours fiables.",
         "La présentation ne prouve rien", FAITH),
        ("Quelle phrase a rendu une IA quatre fois meilleure à un test de maths ?",
         "« Réfléchissons étape par étape. »",
         "Le conseil d'un prof patient", KOJIMA),
        ("Le modèle était le même dans les deux essais. Qu'est-ce qui a changé ses résultats ?",
         "La consigne : une seule phrase en plus.",
         "Cherchez du côté de la question", KOJIMA),
        ("Comment appelle-t-on les étapes qu'une IA écrit avant de conclure ?",
         "Une chaîne de pensée.",
         "Maillon après maillon", KOJIMA),
        ("Pourquoi est-il devenu moins utile de demander à une IA de réfléchir étape par étape ?",
         "Beaucoup d'IA récentes le font d'elles-mêmes.",
         "Les habitudes ont changé", COT25),
    ],
    "deeper": [
        ("Au test de maths de l'étude, quel score l'IA obtenait-elle sans la phrase ?",
         "17,7 % de bonnes réponses.",
         "Vraiment pas brillant", KOJIMA),
        ("Et avec la phrase, quel score au même test de maths ?",
         "78,7 % de bonnes réponses.",
         "Un bond spectaculaire", KOJIMA),
        ("Dans l'étude, quelle méthode faisait encore mieux que la phrase seule ?",
         "Donner à l'IA quelques exemples bien choisis, déjà résolus.",
         "Montrer ou dire ?", KOJIMAPDF),
        ("Que rapporte « étape par étape » aux modèles de raisonnement récents ?",
         "Un gain minime, parfois nul.",
         "Ils n'ont pas attendu la consigne", COT25),
        ("Claude 3.7 Sonnet se sert d'un indice glissé dans la question. À quelle fréquence le dit-il dans son raisonnement ?",
         "Une fois sur quatre.",
         "Il ne raconte pas tout", FAITH),
        ("Quand on a poussé des IA vers une réponse fausse, qu'ont-elles souvent écrit ?",
         "De faux arguments pour la justifier.",
         "L'habillage après coup", FAITH),
    ],
    "notes": [
        {
            "name": "Une phrase, quatre fois mieux",
            "link": KOJIMA,
            "cards": ["c0", "c3", "c4", "c5", "d0", "d1"],
            "text": (
                "Un jongleur a seize balles. La moitié sont des balles de golf, et la moitié des balles de golf sont bleues. Combien "
                "de bleues ? Une IA répond huit. C'est faux.\n\n"
                "Des chercheurs ont alors ajouté une phrase à la question : « Let's think step by step », réfléchissons étape par "
                "étape. Même modèle, même problème. Cette fois, l'IA détaille : huit balles de golf, dont la moitié sont bleues, donc "
                "quatre.\n\n"
                "Ils ont répété l'essai sur 600 petits problèmes de maths. Sans la phrase, 17,7 % de bonnes réponses. Avec, 78,7 %. Plus "
                "de quatre fois mieux. Sur une série plus difficile, le score passait de 10,4 % à 40,7 %. Ces étapes écrites portent un "
                "nom : la chaîne de pensée.\n\n"
                "Gardez le cadre en tête. C'était un modèle d'OpenAI aujourd'hui dépassé, testé en anglais sur des problèmes "
                "d'école. La phrase n'a rien de magique, et elle n'a pas rendu l'IA quatre fois meilleure en tout. Elle montre "
                "surtout qu'à modèle égal, la consigne peut beaucoup changer la réponse.\n\n"
                "Sources : Kojima et al. (université de Tokyo et Google Research), Large Language Models are Zero-Shot Reasoners, "
                "NeurIPS 2022 (modèle text-davinci-002, tests MultiArith et GSM8K) : https://arxiv.org/abs/2205.11916"
            ),
        },
        {
            "name": "Pourquoi cela aide, et pourquoi moins qu'avant",
            "link": COT25,
            "cards": ["c1", "c6", "d2", "d3"],
            "text": (
                "Un chatbot écrit un morceau à la fois, en s'appuyant sur le texte qui précède. Si vous exigez le résultat tout de "
                "suite, il doit le deviner d'un bond. S'il écrit d'abord les étapes, chacune lui donne un appui pour la suivante. "
                "C'est l'intérêt de poser l'opération au lieu de calculer de tête.\n\n"
                "La phrase n'était d'ailleurs pas la meilleure méthode. Montrer au modèle quelques exemples bien choisis, déjà "
                "résolus, donnait de meilleurs résultats encore. Elle avait pour elle d'être courte et de marcher un peu partout.\n\n"
                "Depuis, les choses ont bougé. Une étude plus récente constate que beaucoup de modèles raisonnent par étapes sans "
                "qu'on le leur demande. L'ajouter à la consigne n'apporte plus qu'un petit gain en moyenne aux modèles classiques. Aux "
                "modèles dits de raisonnement, presque rien, parfois rien du tout.\n\n"
                "Votre temps est donc mieux placé ailleurs. Donnez le contexte, dites pour qui est la réponse et sous quelle forme "
                "vous la voulez. Puis relisez.\n\n"
                "Sources : Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting, juin 2025 : "
                "https://arxiv.org/abs/2506.07142 ; pour la comparaison avec les exemples résolus, Kojima et al., 2022 : "
                "https://arxiv.org/pdf/2205.11916"
            ),
        },
        {
            "name": "Les étapes ne disent pas tout",
            "link": FAITH,
            "cards": ["c2", "d4", "d5"],
            "text": (
                "Quand une IA affiche son raisonnement, on a envie de la croire. Les étapes se suivent, tout paraît logique. Elles ne "
                "racontent pourtant pas toujours ce qui a vraiment pesé sur la réponse.\n\n"
                "Des chercheurs d'Anthropic l'ont testé. Ils glissaient un indice dans la question, puis regardaient si le modèle "
                "reconnaissait s'en être servi. Claude 3.7 Sonnet, leur propre modèle, ne le mentionnait qu'une fois sur quatre. DeepSeek "
                "R1, environ quatre fois sur dix. Le reste du temps, l'indice avait compté, et le raisonnement affiché n'en disait "
                "rien.\n\n"
                "Dans un autre essai, les modèles étaient récompensés pour une réponse fausse. Ils la donnaient, et inventaient souvent "
                "des arguments pour expliquer qu'elle était juste. C'était un montage de laboratoire, pas une conversation "
                "ordinaire, mais il invite à la prudence.\n\n"
                "Lisez donc les étapes comme la copie d'un élève : refaites le calcul, vérifiez le fait cité, cherchez le maillon qui "
                "ne tient pas. Une belle présentation peut cacher une erreur en plein milieu.\n\n"
                "Sources : Anthropic, Reasoning models don't always say what they think, 3 avril 2025 : "
                "https://www.anthropic.com/research/reasoning-models-dont-say-think"
            ),
        },
    ],
})
