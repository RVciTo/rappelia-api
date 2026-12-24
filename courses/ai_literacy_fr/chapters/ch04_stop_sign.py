from typographie import fr

EYK = "https://arxiv.org/abs/1707.08945"
CVPR = "https://openaccess.thecvf.com/content_cvpr_2018/html/Eykholt_Robust_Physical-World_Attacks_CVPR_2018_paper.html"
GF = "https://arxiv.org/abs/1412.6572"
CNIL = "https://www.cnil.fr/fr/definition/attaque-par-exemples-contradictoires-adversarial-examples-attack"

CHAPTER = fr({
    "meta": {
        "id": "stop_sign",
        "title": "Quelques autocollants sur un stop",
        "videoId": "204-stopSign-FR",
        "durationSeconds": 38,  # the uploaded French Short (ffprobe, 2026-12-16 new voice render)
        "summary": "Des chercheurs collent quelques autocollants noirs et blancs sur un vrai stop. Une IA de recherche y lit une limitation de vitesse : sur 100 % des photos en labo, et sur 84,8 % des images filmées en voiture. Elle avait appris des motifs de pixels fragiles. On appelle ça un exemple contradictoire.",
    },
    "core": [
        ("Quelques autocollants sur un stop ont trompé une IA. Qu'a-t-elle lu à la place ?",
         "Une limitation de vitesse.",
         "Un autre panneau", EYK),
        ("Pourquoi quelques autocollants ont-ils suffi à faire basculer la réponse de l'IA ?",
         "Elle avait appris des motifs de pixels fragiles, pas ce qu'est un stop.",
         "Elle ne voit pas comme nous", EYK),
        ("On vous vante une IA de reconnaissance d'images « fiable à 99 % ». Que demander ?",
         "Ce qu'elle donne quand quelqu'un cherche exprès à la tromper.",
         "Fiable dans quelles conditions ?", CVPR),
        ("Comment appelle-t-on une image modifiée exprès pour qu'une IA se trompe ?",
         "Un exemple contradictoire.",
         "Il contredit ce que l'on voit", CNIL),
        ("Pourquoi avoir donné aux autocollants un air de graffiti ?",
         "Un panneau tagué n'étonne personne.",
         "Passer inaperçu", EYK),
        ("Quelle IA les chercheurs ont-ils trompée avec leur stop ?",
         "Un modèle de recherche, pas une voiture du commerce.",
         "D'où sortait-elle ?", EYK),
    ],
    "deeper": [
        ("En labo, sur quelle part des photos l'IA s'est-elle trompée ?",
         "Sur 100 % des photos.",
         "Les conditions étaient idéales", EYK),
        ("Filmé depuis une voiture en marche, dans quelle part des images le stop était-il encore mal lu ?",
         "Dans 84,8 % des images.",
         "Un peu moins qu'en labo", EYK),
        ("Pourquoi refaire le test depuis une voiture, et pas seulement sur des photos ?",
         "Une ruse qui marche sur une photo nette peut échouer sur la route.",
         "Distance, angle, lumière", CVPR),
        ("Une retouche invisible à l'œil nu a fait dire à une IA qu'un panda était quoi ?",
         "Un gibbon, avec 99,3 % de confiance.",
         "Un autre animal", GF),
        ("Quel objet du quotidien les chercheurs du stop ont-ils aussi fait mal lire, avec un seul autocollant ?",
         "Un micro-ondes, pris pour un téléphone.",
         "Dans votre cuisine", EYK),
        ("Pourquoi publier une attaque comme celle du stop ?",
         "Pour que les concepteurs sachent quoi tester et construisent des IA plus solides.",
         "Comme un exercice incendie", CVPR),
        ("Quelle conclusion ne faut-il pas tirer de l'étude du stop ?",
         "Que n'importe quelle voiture se laisserait tromper : les autocollants visaient un modèle précis.",
         "Attention à généraliser", EYK),
    ],
    "notes": [
        {
            "name": "Le stop devenu limitation de vitesse",
            "link": EYK,
            "cards": ["c0", "c4", "c5", "d0", "d1", "d4", "d6"],
            "text": (
                "Quelques autocollants noirs et blancs, collés sur un vrai stop. À nos yeux, de simples graffitis. Une IA, elle, y a "
                "lu « Speed Limit 45 », une limitation de vitesse américaine, en miles à l'heure.\n\n"
                "Les chercheurs visaient un classifieur, un programme qui dit quel panneau figure sur une photo. En labo, il s'est "
                "trompé sur 100 % des images. Filmé depuis une voiture en marche, le stop était encore mal lu dans 84,8 % des images. "
                "Sans autocollants, un stop filmé en roulant était reconnu à chaque fois.\n\n"
                "L'allure de graffiti était voulue : personne ne s'arrête devant un panneau tagué. La méthode dépasse d'ailleurs la "
                "route. Avec un seul autocollant, les mêmes chercheurs ont fait passer un micro-ondes pour un téléphone.\n\n"
                "L'étude a deux limites. Il s'agissait d'un modèle de recherche, pas du système d'une voiture du commerce, et les "
                "autocollants avaient été calculés pour ce modèle-là. Elle prouve qu'on peut tromper une IA avec un objet bien réel. "
                "Elle ne prouve pas que toutes les voitures s'y laisseraient prendre.\n\n"
                "Sources : Eykholt et al., Robust Physical-World Attacks on Deep Learning Visual Classification, CVPR 2018 : "
                "https://arxiv.org/abs/1707.08945"
            ),
        },
        {
            "name": "Les exemples contradictoires",
            "link": GF,
            "cards": ["c1", "c3", "d3"],
            "text": (
                "L'IA ne voyait pas un panneau comme nous. Elle avait appris des motifs de pixels fragiles : changez-en "
                "quelques-uns, et la réponse bascule. Une image modifiée exprès pour provoquer l'erreur s'appelle un exemple "
                "contradictoire.\n\n"
                "Le cas le plus connu est celui du panda. Un réseau reconnaît l'animal sur une photo, avec 57,7 % de confiance. Les "
                "chercheurs ajoutent à l'image un léger bruit, calculé avec soin et invisible pour nous. Le même réseau voit "
                "maintenant un gibbon, et il en est sûr à 99,3 %.\n\n"
                "Comment si peu peut-il changer autant ? Selon les auteurs, ces réseaux réagissent de façon presque proportionnelle "
                "à chaque pixel. Une retouche minuscule ne pèse rien. Des milliers de retouches minuscules, toutes poussées dans le "
                "même sens, finissent par renverser la réponse.\n\n"
                "Un bon score ne protège donc pas. Le modèle du stop reconnaissait 91 % de ses images de test habituelles. Ce chiffre "
                "mesurait sa réussite sur des images honnêtes, rien de plus.\n\n"
                "Sources : Goodfellow, Shlens et Szegedy, Explaining and Harnessing Adversarial Examples, 2014 : "
                "https://arxiv.org/abs/1412.6572 ; CNIL, définition « Attaque par exemples contradictoires » : "
                "https://www.cnil.fr/fr/definition/attaque-par-exemples-contradictoires-adversarial-examples-attack"
            ),
        },
        {
            "name": "Tester une IA contre les ruses",
            "link": CVPR,
            "cards": ["c2", "d1", "d2", "d5"],
            "text": (
                "Une IA qui agit d'après ce qu'elle voit doit être testée contre les ruses, pas seulement sur des photos propres. "
                "Faute de méthode établie, les chercheurs du stop en ont proposé une, en deux temps.\n\n"
                "D'abord le labo : on photographie le panneau modifié de près, de loin, de face, de biais. Puis le terrain : on roule "
                "vers un carrefour en filmant, sans rien contrôler de la lumière ni des mouvements, et on regarde ce que le modèle "
                "lit image par image. Une ruse peut marcher sur une photo parfaite et échouer dehors. Celle-ci a tenu sur "
                "84,8 % des images.\n\n"
                "Publier une telle attaque peut choquer. Les auteurs s'en expliquent : ils veulent aider à construire des modèles "
                "plus solides et alerter sur les risques. On ne répare bien que les failles qu'on connaît.\n\n"
                "Gardez la question pour la prochaine annonce. Fiable à 99 %, mais sur quoi ? Des images propres, ou des images "
                "abîmées, inhabituelles, truquées ? Pour une machine qui roule dans nos rues, la deuxième réponse compte davantage.\n\n"
                "Sources : la même étude dans les actes de la conférence CVPR 2018 : "
                "https://openaccess.thecvf.com/content_cvpr_2018/html/Eykholt_Robust_Physical-World_Attacks_CVPR_2018_paper.html"
            ),
        },
    ],
})
