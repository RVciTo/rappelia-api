from typographie import fr

LIANG = "https://arxiv.org/abs/2304.02819"
LIANGPDF = "https://arxiv.org/pdf/2304.02819"
PARK = "https://arxiv.org/abs/2608.26710"

CHAPTER = fr({
    "meta": {
        "id": "detectors_human_essays",
        "title": "Accusé par un détecteur d'IA",
        "videoId": "214-humanEssays-FR",
        "durationSeconds": 42,  # the uploaded French render (content-factory PRODUCTION-LOG, rounded)
        "summary": "Un détecteur d'IA peut-il prouver que vous avez triché ? En 2023, sept détecteurs ont jugé « écrites par une IA » 61 % en moyenne de 91 rédactions d'anglais, toutes écrites par des humains. Un score n'est pas une preuve. Si l'on vous accuse, montrez vos brouillons.",
    },
    "core": [
        ("Sept détecteurs d'IA lisent 91 rédactions, toutes écrites par des humains. Que disent-ils ?",
         "Qu'une IA en a écrit plus de la moitié, en moyenne.",
         "Une avalanche de fausses alertes", LIANG),
        ("Pourquoi un détecteur d'IA peut-il accuser un texte humain ?",
         "Il se méfie des textes prévisibles, et un humain peut aussi en écrire.",
         "Qu'est-ce qui éveille ses soupçons ?", LIANGPDF),
        ("Un détecteur d'IA vous accuse à tort. Que faire ?",
         "Montrez vos brouillons et demandez qu'une personne juge.",
         "Comment le texte est-il né ?", LIANG),
        ("Un logiciel annonce « 90 % IA » pour la copie d'un élève. Que vaut ce score ?",
         "C'est un indice fragile, pas une preuve.",
         "Suffirait-il devant un juge ?", LIANG),
        ("Pourquoi les textes de non-anglophones étaient-ils plus souvent accusés, selon les auteurs ?",
         "Un vocabulaire simple se devine plus facilement.",
         "Pensez à vos rédactions d'anglais", LIANGPDF),
        ("Les mêmes détecteurs ont lu des rédactions d'élèves américains. Avec quel résultat ?",
         "Presque aucune erreur.",
         "Deux poids, deux mesures", LIANG),
        ("Deux détecteurs d'IA lisent le même texte. Pourquoi peuvent-ils se contredire ?",
         "Leur fiabilité varie énormément d'un outil à l'autre.",
         "Tous ne se valent pas", PARK),
    ],
    "deeper": [
        ("Sur les 91 rédactions, combien ont été accusées par les sept détecteurs à la fois ?",
         "18, soit environ une sur cinq.",
         "Unanimes, et dans l'erreur", LIANG),
        ("Sur les 91 rédactions, combien ont été accusées par au moins un détecteur ?",
         "89.",
         "Un seul vote suffit", LIANG),
        ("ChatGPT enrichit le vocabulaire des 91 rédactions. Que devient le taux de fausses alertes ?",
         "Il tombe de 61 % à 12 % environ.",
         "Le comble pour un détecteur d'IA", LIANG),
        ("Comment les chercheurs ont-ils fait passer des textes de ChatGPT sous le radar des détecteurs ?",
         "En lui demandant un style plus littéraire.",
         "Une consigne de plus", LIANGPDF),
        ("En 2026, une étude a testé 13 détecteurs publics. Entre quelles valeurs allaient leurs taux de fausses alertes ?",
         "De 0 à 100 %.",
         "Tout dépend de l'outil", PARK),
        ("Dans quel cadre les auteurs de l'étude de Stanford déconseillent-ils les détecteurs d'IA ?",
         "Pour évaluer ou noter des personnes.",
         "Là où l'erreur coûte cher", LIANG),
    ],
    "notes": [
        {
            "name": "91 rédactions humaines",
            "link": LIANG,
            "cards": ["c0", "c2", "c3", "c5", "d0", "d1", "d2", "d5"],
            "text": (
                "Des chercheurs de Stanford ont soumis 91 rédactions à sept détecteurs d'IA très utilisés. Toutes avaient été écrites "
                "par des humains, pour le TOEFL, un examen d'anglais destiné à ceux dont ce n'est pas la langue maternelle.\n\n"
                "En moyenne, 61 % ont été jugées écrites par une IA. Dix-huit ont été condamnées par les sept outils à la fois. Deux "
                "seulement n'ont éveillé aucun soupçon. Sur des rédactions d'élèves américains, de l'âge de nos élèves de quatrième, "
                "les mêmes détecteurs ne se trompaient presque jamais.\n\n"
                "Les chercheurs ont ensuite demandé à ChatGPT d'enrichir le vocabulaire de ces rédactions.Les fausses alertes sont "
                "tombées à 12 % environ. Autrement dit, pour passer pour un humain, mieux valait se faire aider par une IA. Les outils "
                "réagissaient aux mots choisis, pas à l'auteur.\n\n"
                "Les auteurs déconseillent d'utiliser ces détecteurs pour noter ou évaluer. Si vous enseignez, un score peut ouvrir "
                "une conversation, pas la clore. Et si c'est vous qu'on accuse, montrez ce qu'un logiciel ne voit pas : vos "
                "brouillons, vos notes, l'historique du document.\n\n"
                "Sources : Liang et al. (Stanford), GPT detectors are biased against non-native English writers, Patterns, 2023 (taux "
                "exacts : 61,22 % et 11,77 %) : https://arxiv.org/abs/2304.02819"
            ),
        },
        {
            "name": "Comment devine un détecteur",
            "link": LIANGPDF,
            "cards": ["c1", "c4", "d3"],
            "text": (
                "Un détecteur ne sait pas qui a écrit un texte. Il regarde si les mots étaient faciles à prévoir. Un chatbot choisit "
                "des mots probables, donc un texte très prévisible lui paraît suspect.\n\n"
                "Complétez : « Les résultats sont très... » Vous avez pensé à « bons ». Quelqu'un qui écrit dans une langue apprise "
                "aussi. Avec moins de mots à sa disposition, il prend les plus courants, et son texte devient facile à deviner. C'est "
                "la piste avancée par les auteurs : les rédactions accusées par les sept détecteurs étaient aussi les plus "
                "prévisibles.\n\n"
                "L'outil échoue aussi dans l'autre sens. Les chercheurs ont fait écrire à ChatGPT des textes de candidature à l'université. "
                "Les détecteurs les repéraient bien, jusqu'à ce qu'on demande au chatbot un style plus littéraire. Le taux de détection "
                "est alors passé de 100 % à 13 %.\n\n"
                "Un humain qui écrit simplement est accusé, une IA qui soigne ses phrases passe. Les auteurs parlent d'une étude "
                "pilote, sur de petits échantillons : retenez le sens du biais plus que les chiffres exacts.\n\n"
                "Sources : texte intégral de l'étude, avec l'analyse de la prévisibilité (perplexity en anglais), 2023 : "
                "https://arxiv.org/pdf/2304.02819"
            ),
        },
        {
            "name": "De 0 à 100 % de fausses alertes",
            "link": PARK,
            "cards": ["c3", "c6", "d4"],
            "text": (
                "Les détecteurs ont-ils progressé depuis ? Une étude plus récente en a testé treize, tous accessibles au public, sur "
                "des textes universitaires et des dossiers d'admission écrits par des auteurs non anglophones.\n\n"
                "Les textes étaient tous humains. Un outil n'en a accusé aucun. Un autre les a accusés tous. Les onze autres se "
                "placent entre ces deux extrêmes. Le même dossier peut donc être innocenté ou condamné selon le logiciel choisi par "
                "l'établissement.\n\n"
                "Deux précautions avant d'en tirer des conclusions. L'étude est une prépublication : d'autres spécialistes ne l'ont pas "
                "encore relue. Et elle ne porte sur aucun outil payant, alors que les écoles en utilisent. Un détecteur du commerce "
                "peut faire mieux, ou non. À son vendeur de le montrer.\n\n"
                "Si l'on vous oppose un score, posez des questions simples. Quel outil ? Quel taux de fausses alertes, mesuré sur "
                "quels textes ? Et qui a lu la copie ? Un score sans réponse à ces questions ne prouve rien.\n\n"
                "Sources : Park, Jeong et Kim, Style as a Confound: False Positives in AI Detection of Non-Native Academic Writing, "
                "août 2026 : https://arxiv.org/abs/2608.26710"
            ),
        },
    ],
})
