"""Video 218 is dropped (Hervé, 22 Dec 2026): French text of the English chapter, no video.
The bare-number videoId is the README form for a chapter without a rendered video."""
from typographie import fr

GGC = "https://www.anthropic.com/news/golden-gate-claude"
MONO = "https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
ANTH = "https://www.anthropic.com/research/mapping-mind-language-model"
TM23 = "https://transformer-circuits.pub/2023/monosemantic-features/index.html"
SAE = "https://arxiv.org/abs/2309.08600"

CHAPTER = fr({
    "meta": {
        "id": "bridge_inside",
        "title": "Le pont à l'intérieur de l'IA",
        "videoId": "218",
        "summary": "Anthropic a trouvé dans Claude 3 Sonnet un motif lié au pont du Golden Gate, une « caractéristique » qui fonctionne comme un variateur, et l'a monté. Le modèle s'est mis à se prendre pour le pont. Trouver une notion dans un modèle et la modifier est un premier vrai outil pour vérifier ce qu'il fait.",
    },
    "core": [
        ("Des chercheurs ont trouvé dans une IA un motif lié au pont du Golden Gate et l'ont monté au maximum. Que s'est-il passé ?",
         "L'IA s'est mise à dire qu'elle était le pont du Golden Gate.",
         "Demandez-lui qui elle est", GGC),
        ("Qu'est-ce qu'une « caractéristique » (feature) à l'intérieur d'un modèle d'IA ?",
         "Un motif pour une idée, réparti sur de nombreux neurones. On peut le monter ou le baisser comme un variateur.",
         "Regardez l'ensemble du réseau", ANTH),
        ("Quelqu'un affirme qu'on sait désormais exactement comment les IA fonctionnent à l'intérieur. Qu'en penser ?",
         "Prudence : les chercheurs trouvent et règlent certains motifs, mais n'ont cartographié qu'une petite partie de ce qu'un grand modèle apprend.",
         "La première carte d'une côte", ANTH),
        ("Que permet de commencer à faire la découverte et le réglage d'un motif ?",
         "Vérifier ce qu'il y a dans une IA, pas seulement ce qu'elle dit.",
         "Pensez au scanner d'un médecin", GGC),
        ("En quoi Golden Gate Claude diffère-t-il d'un chatbot à qui l'on demande de faire semblant d'être un pont ?",
         "Les chercheurs ont changé le motif dans le modèle, pas ses consignes.",
         "Un costume ou une opération ?", GGC),
        ("Pourquoi monter ou baisser des motifs compte-t-il pour la sécurité ?",
         "La même méthode pourrait affaiblir des motifs liés à la tromperie ou au code dangereux.",
         "Cela ne vaut pas que pour les monuments", GGC),
        ("Jusqu'où les chercheurs ont-ils poussé le motif du pont ?",
         "À dix fois sa force maximale.",
         "Un bouton de volume bloqué", MONO),
    ],
    "deeper": [
        ("Combien de temps Golden Gate Claude a-t-il été ouvert au public ?",
         "24 heures, comme démonstration de recherche.",
         "Une boutique éphémère", GGC),
        ("Combien de caractéristiques contenait le plus grand dictionnaire d'Anthropic pour Claude 3 Sonnet ?",
         "Environ 34 millions.",
         "Un très gros lexique", MONO),
        ("À part les mots « Golden Gate Bridge », qu'est-ce qui activait le motif du pont ?",
         "Des images du pont, et des mentions dans d'autres langues.",
         "Le monument se reconnaît sans son nom anglais", MONO),
        ("Quels motifs se trouvaient près de celui du pont du Golden Gate ?",
         "D'autres idées liées à San Francisco, comme l'île d'Alcatraz et le film Sueurs froides (Vertigo).",
         "Des voisins dans la même ville", ANTH),
        ("Pourquoi un réseau répartit-il chaque idée sur de nombreux neurones ?",
         "Il range ainsi plus d'idées qu'il n'a de neurones.",
         "Lesquels sont les plus nombreux ?", TM23),
        ("Dans la première étude, plus ancienne, quelle était la taille du modèle qu'Anthropic a décortiqué ?",
         "Minuscule : une seule couche, avec 512 neurones.",
         "Un modèle pour s'entraîner", TM23),
        ("Qu'a montré une équipe indépendante sur la recherche de motifs dans les modèles de langage ?",
         "La même sorte de méthode trouve aussi des motifs lisibles dans de petits modèles ouverts.",
         "En dehors d'Anthropic", SAE),
        ("Si on lui demande à quoi il imagine ressembler, que répondrait sans doute Golden Gate Claude ?",
         "Au pont du Golden Gate.",
         "Son apparence physique", GGC),
    ],
    "notes": [
        {
            "name": "Le pont à l'intérieur de l'IA",
            "link": GGC,
            "cards": ["c0", "c3", "c4", "c5", "c6", "d0", "d7"],
            "text": (
                "Des chercheurs ont trouvé, à l'intérieur d'une IA, un motif lié au pont du Golden Gate. Puis ils l'ont monté, "
                "et l'IA s'est mise à dire qu'elle était le pont.\n\n"
                "Anthropic a présenté Golden Gate Claude après avoir trouvé des millions de caractéristiques dans Claude 3 "
                "Sonnet. Une caractéristique est un motif qui correspond à une idée, et elle fonctionne comme un variateur. "
                "L'une d'elles, « une combinaison précise de neurones », s'allumait dès que le modèle rencontrait une mention, "
                "ou une image, du pont. Les chercheurs l'ont poussée à dix fois son maximum. La plupart des réponses du modèle "
                "se sont mises à parler du pont du Golden Gate, même hors de propos. Demandez-lui comment dépenser 10 dollars : "
                "il proposait de traverser le pont et de payer le péage. Demandez-lui à quoi il imagine ressembler : il "
                "répondait sans doute au pont lui-même. Golden Gate Claude est resté en ligne 24 heures, comme démonstration de "
                "recherche.\n\n"
                "Anthropic a souligné ce qui le rendait différent : on ne demandait pas au modèle de jouer un rôle, et aucune "
                "consigne cachée ne lui disait de faire semblant. Le changement était fait dans le modèle, sur la "
                "caractéristique elle-même.\n\n"
                "Les mêmes techniques peuvent modifier la force de caractéristiques liées à la sécurité, comme le code "
                "informatique dangereux, les activités criminelles ou la tromperie. Selon Anthropic, des recherches "
                "supplémentaires pourraient ainsi aider à rendre les modèles plus sûrs. On peut commencer à vérifier ce qu'il y "
                "a dans une IA, et pas seulement ce qu'elle dit.\n\n"
                "Sources : Anthropic, Golden Gate Claude, 23 mai 2024 : https://www.anthropic.com/news/golden-gate-claude"
            ),
        },
        {
            "name": "D'un modèle minuscule à Claude : trouver les motifs",
            "link": TM23,
            "cards": ["c1", "c2", "d1", "d2", "d3", "d4", "d5"],
            "text": (
                "Dans un modèle, un seul neurone correspond rarement à une seule idée.\n\n"
                "Beaucoup de neurones réagissent à des mélanges sans rapport : un article plus ancien d'Anthropic décrit un "
                "neurone d'un petit modèle qui répond aux références de publications scientifiques, aux dialogues en anglais, "
                "aux requêtes web et au texte coréen. Une cause probable : un réseau range plus d'idées qu'il n'a de neurones, "
                "en répartissant chacune sur plusieurs.\n\n"
                "Les auteurs ont utilisé une technique appelée apprentissage de dictionnaire pour démêler ces idées en "
                "caractéristiques. Ils ont commencé petit : un modèle à une seule couche, avec 512 neurones dans la couche "
                "étudiée, décomposé en milliers de caractéristiques, comme une pour l'écriture arabe et une pour l'ADN.\n\n"
                "La méthode a ensuite changé d'échelle. Dans un second article, l'équipe l'a appliquée à la couche du milieu de "
                "Claude 3 Sonnet et a entraîné trois dictionnaires, dont le plus grand compte 33 554 432 caractéristiques, "
                "environ 34 millions. Beaucoup fonctionnent d'une langue à l'autre et sur des images : celle du pont du Golden "
                "Gate s'active sur son nom dans plusieurs langues et sur des photos, alors que le dictionnaire n'a appris que "
                "sur du texte. Les caractéristiques voisines portaient sur l'île d'Alcatraz et le film Sueurs froides. Pour "
                "vérifier qu'une caractéristique veut bien dire ce qu'elle semble dire, les chercheurs l'ont bloquée à dix fois "
                "son activation maximale. Le modèle s'est alors présenté comme le pont du Golden Gate.\n\n"
                "Sources : Bricken et al. (Anthropic), Towards Monosemanticity, octobre 2023 : "
                "https://transformer-circuits.pub/2023/monosemantic-features/index.html ; Templeton et al. (Anthropic), Scaling "
                "Monosemanticity, mai 2024 : https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html"
            ),
        },
        {
            "name": "Pas la découverte d'un seul laboratoire",
            "link": SAE,
            "cards": ["c1", "d4", "d6"],
            "text": (
                "Trouver des motifs lisibles dans un modèle de langage n'est pas l'affaire de la seule entreprise Anthropic. Une "
                "équipe indépendante a publié la même sorte de méthode et l'a testée sur de petits modèles ouverts, que chacun "
                "peut télécharger.\n\n"
                "Elle part du même problème : des neurones qui s'activent dans plusieurs contextes sans rapport, ce qui les rend "
                "difficiles à lire. Une cause probable est qu'un réseau range plus d'idées qu'il n'a de neurones, en répartissant "
                "chacune sur beaucoup d'entre eux. L'équipe a entraîné un « autoencodeur parcimonieux », un petit réseau ajouté "
                "qui sépare ces idées superposées en motifs distincts.\n\n"
                "Les motifs obtenus étaient plus faciles à interpréter que d'autres façons de découper le modèle, d'après des "
                "tests automatiques. Et sur une petite tâche de langue, ils permettaient de désigner plus précisément que les "
                "méthodes antérieures les parties qui causaient le comportement du modèle.\n\n"
                "La conclusion reste prudente : ces travaux indiquent que le problème peut être abordé avec une méthode qui "
                "change d'échelle. L'approche a depuis été appliquée à des modèles bien plus grands, dont Claude 3 Sonnet et son "
                "motif du pont du Golden Gate.\n\n"
                "Sources : Cunningham et al., Sparse Autoencoders Find Highly Interpretable Features in Language Models, "
                "septembre 2023 : https://arxiv.org/abs/2309.08600"
            ),
        },
    ],
})
