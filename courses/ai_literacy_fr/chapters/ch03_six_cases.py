from typographie import fr

MATA = "https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf"
DOCKET = "https://www.courtlistener.com/docket/63107798/mata-v-avianca-inc/"
HALL = "https://openai.com/index/why-language-models-hallucinate/"

CHAPTER = fr({
    "meta": {
        "id": "six_cases",
        "title": "Six affaires qui n'ont jamais existé",
        "videoId": "202-sixCases-FR",
        "durationSeconds": 44,  # the uploaded French Short (ffprobe, 2026-12-16 new voice render)
        "summary": "En 2023, un avocat new-yorkais cite six affaires trouvées par ChatGPT. Noms, tribunaux, dates, citations : tout y est, et tout est inventé. Le juge inflige 5 000 dollars d'amende aux avocats et à leur cabinet. C'est ce qu'on appelle une hallucination. La parade : vérifier chaque source.",
    },
    "core": [
        ("Un avocat new-yorkais cite six affaires trouvées par ChatGPT. Quel est le problème ?",
         "Aucune n'existe : ChatGPT les a inventées.",
         "Essayez de les retrouver", MATA),
        ("Pourquoi un chatbot inventerait-il une affaire de justice ?",
         "Sans outil de recherche, il prédit du texte. Une référence assurée lui semble plus probable qu'un « je ne sais pas ».",
         "Il imite une forme", HALL),
        ("Un chatbot vous donne trois études pour un exposé. Que faire avant de les citer ?",
         "Retrouver chacune vous-même, l'ouvrir et lire le passage utile.",
         "Le réflexe du documentaliste", DOCKET),
        ("L'avocat demande à ChatGPT si l'une des affaires est réelle. Que répond-il ?",
         "Oui, alors qu'elle était inventée.",
         "Il n'a pas reculé", MATA),
        ("Pourquoi ne sert-il à rien de demander à un chatbot si sa source existe ?",
         "L'outil qui l'a peut-être inventée se porte garant de lui-même.",
         "Juge et partie", MATA),
        ("Quand un chatbot invente un fait et l'affirme comme vrai, comment appelle-t-on ça ?",
         "Une hallucination.",
         "Comme voir ce qui n'est pas là", HALL),
        ("Pourquoi les fausses affaires avaient-elles l'air vraies ?",
         "Elles avaient tous les détails d'une vraie référence, jusqu'aux citations.",
         "Un déguisement complet", MATA),
        ("Qu'ont coûté les affaires inventées aux avocats et à leur cabinet ?",
         "Une amende de 5 000 dollars.",
         "La décision du juge", MATA),
    ],
    "deeper": [
        ("Selon le juge, à quelle condition un avocat peut-il se servir d'une IA ?",
         "Il doit s'assurer que tout ce qu'il dépose au tribunal est exact.",
         "Qui signe le mémoire ?", MATA),
        ("Qu'est-ce qui a aggravé le cas des avocats ?",
         "Ils ont continué à défendre les fausses affaires après les questions du tribunal.",
         "La seconde chance manquée", MATA),
        ("Comment a-t-on découvert que les affaires étaient fausses ?",
         "Les avocats de la compagnie aérienne n'arrivaient pas à en retrouver la plupart.",
         "La partie adverse lit tout", MATA),
        ("Qu'a dit le juge du raisonnement juridique d'une des fausses décisions ?",
         "Que c'était du charabia.",
         "Il n'a pas mâché ses mots", MATA),
        ("Pourquoi noter un modèle sur ses seules bonnes réponses le pousse-t-il à deviner ?",
         "Deviner peut rapporter un point. Dire « je ne sais pas » n'en rapporte jamais.",
         "Souvenez-vous des QCM", HALL),
        ("Que propose OpenAI pour que les modèles devinent moins ?",
         "Sanctionner davantage une erreur affirmée qu'un doute avoué.",
         "Changer le barème", HALL),
        ("Où lire gratuitement les pièces de cette affaire américaine ?",
         "Sur CourtListener, un site d'archives judiciaires ouvert à tous.",
         "Ces documents sont publics", DOCKET),
    ],
    "notes": [
        {
            "name": "L'affaire des six affaires",
            "link": MATA,
            "cards": ["c0", "c3", "c6", "c7", "d0", "d1", "d3"],
            "text": (
                "Un avocat new-yorkais dépose un mémoire qui cite six décisions de justice. Aucune n'existe. ChatGPT les a "
                "inventées, avec les noms, les tribunaux, les dates et même des citations.\n\n"
                "Au départ, un dossier banal : un passager poursuit la compagnie Avianca, car un chariot métallique lui a heurté le "
                "genou en vol. Pour appuyer sa demande, le mémoire cite des procès contre China Southern, Egyptair, Iran Air, Delta, "
                "KLM et United. L'avocat a pourtant posé la question. Il a demandé à ChatGPT si l'une des affaires était réelle. Réponse : "
                "oui, et on la trouve dans les grandes bases de données juridiques. Devant le tribunal, il dira n'avoir jamais "
                "imaginé que tout cela pouvait être inventé.\n\n"
                "Le juge fédéral inflige 5 000 dollars d'amende aux deux avocats et à leur cabinet. Il leur ordonne aussi d'écrire à "
                "leur client, et à chaque juge bien réel présenté à tort comme l'auteur d'une fausse décision.\n\n"
                "Le juge ne condamne pas l'IA. Se servir d'un outil fiable n'a rien d'anormal, écrit-il, mais l'avocat reste "
                "responsable de ce qu'il dépose. Ce qui a pesé lourd, c'est la suite : alertés par le tribunal, ils ont continué à "
                "défendre leurs références.\n\n"
                "Sources : Mata v. Avianca, Inc., décision sur les sanctions, tribunal fédéral du district sud de New York, "
                "22 juin 2023 : "
                "https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf"
            ),
        },
        {
            "name": "Pourquoi une IA invente une référence",
            "link": HALL,
            "cards": ["c1", "c5", "d3", "d4", "d5"],
            "text": (
                "Sans outil de recherche, un chatbot ne consulte rien. Il prédit du texte, et une référence juridique est facile à "
                "imiter : deux noms, un « v. », un tribunal, une année, une citation. Il écrit ce à quoi ressemble une référence. Il "
                "ne l'a pas trouvée.\n\n"
                "Le juge a lu de près l'une des fausses décisions. La forme y était, pas le fond : il parle de charabia, et d'un "
                "texte qui s'arrête net, sans conclusion. Certaines décisions citées à l'intérieur existaient bel et bien, mais ne "
                "contenaient pas les phrases qu'on leur prêtait.\n\n"
                "OpenAI décrit le même défaut côté fabricant. Pour l'entreprise, une hallucination est une affirmation plausible "
                "mais fausse, et la façon dont on évalue les modèles l'encourage. Pensez à un QCM : une réponse au hasard peut "
                "rapporter un point, une case vide n'en rapporte aucun. Noté ainsi, un modèle apprend à deviner. OpenAI propose "
                "donc de sanctionner plus durement l'erreur affirmée que le doute avoué.\n\n"
                "De meilleurs barèmes réduiront peut-être les inventions. En attendant, c'est à vous de vérifier.\n\n"
                "Sources : OpenAI, Why language models hallucinate, septembre 2025 : "
                "https://openai.com/index/why-language-models-hallucinate/ ; décision du 22 juin 2023, à propos de la fausse "
                "affaire Varghese v. China Southern Airlines : "
                "https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf"
            ),
        },
        {
            "name": "Vérifier une source pour de bon",
            "link": DOCKET,
            "cards": ["c2", "c4", "d2", "d6"],
            "text": (
                "Demander au chatbot si sa source existe ne vérifie rien. L'avocat l'a fait, et la réponse était oui. Un outil qui "
                "prédit du texte peut prédire une réponse rassurante aussi bien qu'une fausse référence.\n\n"
                "Commencez par chercher la source là où elle devrait se trouver : le site de la revue pour une étude, celui de "
                "l'administration pour une loi ou une statistique, une base de jurisprudence pour un jugement. Ouvrez-la, puis "
                "lisez le passage qui vous intéresse, car une vraie source peut très bien ne pas dire ce qu'on lui fait dire. Vous "
                "ne la trouvez nulle part ? Ne la citez pas.\n\n"
                "C'est d'ailleurs comme ça que tout s'est su. Les avocats de la compagnie aérienne ont signalé qu'ils ne "
                "retrouvaient pas la plupart des affaires citées, et le tribunal n'a pas eu plus de chance.\n\n"
                "Vous pouvez suivre le dossier vous-même. Aux États-Unis, ces pièces sont publiques, et le site gratuit CourtListener "
                "les rassemble, sanction comprise.\n\n"
                "Sources : CourtListener, dossier Mata v. Avianca, Inc. : "
                "https://www.courtlistener.com/docket/63107798/mata-v-avianca-inc/"
            ),
        },
    ],
})
