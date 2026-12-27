#!/usr/bin/env python3
"""Build rappelia/sample_decks_v2.json and rappelia/deck_migration_v3.json from rappelia/sample_decks.json.

One deck per topic (Hervé, 25 Dec 2026, https://github.com/RVciTo/Rappelia/issues/289).
sample_decks.json stays the catalog of app 2.4.1 and older and is never changed here. This script writes:

- sample_decks_v2.json: every deck of sample_decks.json, then one merged deck per topic (`minAppVersion` 2.5.0),
  then the two AI courses again with their recap chapter (`minAppVersion` 2.5.0; the first entry gets 2.4.99 max).
  Each old deck of a topic becomes one or more chapters of the merged deck; it stays in the file for apps
  below 2.5.0 with `"maxAppVersion": "2.4.99"`. "AI Literacy Essentials" and "Littératie IA (essentiels)"
  join the two AI courses as a last "Essentials recap" chapter, minus the cards whose question the course
  already asks.
- deck_migration_v3.json: for each old deck, the new deck and chapter, and where each of its cards and
  notes now sits, so an app keeps the learner's progress.

Card text, hints and links are copied as they are (an em dash becomes a comma). Chapters hold 5 to 25 cards:
an old deck over 25 cards is cut, in its own card order, at the points listed below.

Usage: python3 scripts/build_v2.py          write both files
       python3 scripts/build_v2.py --check  exit 1 if either file is not what the script would write
"""
import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'courses' / 'ai_literacy_fr'))
from typographie import fr as fr_typo  # noqa: E402

FLAT = ROOT / 'rappelia' / 'sample_decks.json'
V2 = ROOT / 'rappelia' / 'sample_decks_v2.json'
MIGRATION = ROOT / 'rappelia' / 'deck_migration_v3.json'

MERGED_MIN = '2.5.0'        # the first app that reads merged decks and maxAppVersion
SPLIT_MAX = '2.4.99'        # old split decks stay for apps below MERGED_MIN
COURSE_MIN = '2.4.2'        # the AI courses, as before (2.4.2 reads chapters)
CHAPTER_CARDS = (5, 25)
EM_DASH = '\u2014'

# Old deck: (chapter cut points as start indices after 0, [(title, summary) per chapter]).
# A deck with no cut keeps its own description as the chapter summary when summary is None.
CHAPTERS = {
    # CS50, English
    'computer_science_cs50_foundations': ([16], [
        ('Scratch, algorithms and binary', 'What computer science is, loops and functions in Scratch, and how computers store numbers and colors in binary.'),
        ('Solving problems step by step', 'Decomposition, abstraction, pseudocode, testing and debugging.')]),
    'cs50_c_programming_basics': ([16], [
        ('C: types, printf and conditions', 'Why CS50 starts with C, its data types, printf format codes, comparisons and switch.'),
        ('C: loops, functions and testing', 'Loops, functions and return types, off-by-one errors and testing with different inputs.')]),
    'cs50_arrays_algorithms': ([15], [
        ('Arrays, strings and searching', 'Arrays and strings in C, command-line arguments, linear and binary search.'),
        ('Sorting and Big O', 'Sorting algorithms and how Big O measures their cost.')]),
    'cs50_memory_data_structures': ([14], [
        ('Memory and pointers', 'Hexadecimal addresses, pointers, malloc and free, and what causes a segfault.'),
        ('Data structures', 'Linked lists, hash tables, tries, stacks and queues, and how to choose between them.')]),
    'cs50_python_sql_web': ([17], [
        ('Python and SQL', 'Why CS50 moves to Python, lists and dictionaries, CSV files and SQL queries.'),
        ('Web development and security', 'HTML, CSS, HTTP, Flask, sessions, and how to keep a web app and its passwords safe.')]),
    # CS50, French
    'informatique_fondements_cs50': ([17], [
        ('Pensée informatique, binaire et Scratch', 'Décomposition, abstraction, binaire, ASCII et Unicode, et les bases de Scratch.'),
        ('Structures de données et efficacité', 'Tableaux, piles et files, notation O, récursivité et bugs.')]),
    'cs50_programmation_c_bases': ([15], [
        ('Le C : types, printf et saisie', "Pourquoi CS50 commence par le C, ses types, printf et la lecture de l'entrée."),
        ('Le C : conditions, boucles et fonctions', 'Conditions, boucles, fonctions, compilation et débogage.')]),
    'cs50_tableaux_algorithmes': ([10], [
        ('Tableaux, chaînes et recherche', 'Tableaux et chaînes en C, argc et argv, recherche linéaire et binaire.'),
        ('Tris et notation O', 'Tri à bulles, tri par sélection, tri fusion et ce que mesure la notation O.')]),
    'cs50_memoire_structures_donnees': ([15], [
        ('Mémoire, pointeurs et listes chaînées', 'Hexadécimal, pointeurs, malloc et free, et les listes chaînées.'),
        ('Tables de hachage, tries et débogage', 'Tables de hachage, tries, piles, outils de débogage, pile et tas.')]),
    'cs50_python_sql_web_fr': ([19], [
        ('Python et SQL', 'Passer du C à Python, les listes, les fichiers CSV et les requêtes SQL.'),
        ('Le web et sa sécurité', 'HTML, CSS, JavaScript, HTTP, Flask, HTTPS et les failles web courantes.')]),
    # Web3, English
    'web3_blockchain_basics': ([8], [
        ('Blocks, hashes and consensus', 'How hashing chains blocks together, proof of work, proof of stake and finality.'),
        ('Nodes, forks and transactions', 'Full and light nodes, forks, UTXO and account models, gas and fees.')]),
    'web3_smart_contracts_ethereum': ([12], [
        ('The EVM and tokens', 'What the Ethereum Virtual Machine does, why storage costs gas, ERC-20 tokens and NFTs.'),
        ('Contract security and scaling', 'Reentrancy, oracles, flash loans, upgrades and layer 2 rollups.')]),
    'web3_defi_governance': ([12], [
        ('DeFi: exchanges, lending and stablecoins', 'Automated market makers, yield farming, liquidation and stablecoins.'),
        ('Tokenomics and DAOs', 'Token supply, DAO governance, MEV and treasury management.')]),
    # Web3, French
    'web3_blockchain_bases': ([8], [
        ('Blocs, hash et consensus', "Comment le hash relie les blocs, preuve de travail, preuve d'enjeu et finalité."),
        ('Nœuds, forks et transactions', 'Nœuds complets et légers, forks, modèles UTXO et de compte, gaz et frais.')]),
    'web3_contrats_intelligents_ethereum': ([12], [
        ("L'EVM et les tokens", 'Le rôle de la machine virtuelle Ethereum, le coût du stockage, les tokens ERC-20 et les NFT.'),
        ("Sécurité des contrats et passage à l'échelle", 'Réentrance, oracles, flash loans, mises à jour des contrats et rollups.')]),
    'web3_defi_gouvernance': ([15], [
        ('DeFi : échanges, prêts et stablecoins', 'Teneurs de marché automatisés, yield farming, liquidation, stablecoins et offre de tokens.'),
        ('DAO et gouvernance', 'Gouvernance on-chain, MEV, gestion de trésorerie et vote escrow.')]),
    # Money, English
    'budget_basics_everyday_money': ([15], [
        ('Budgeting: the basics', 'What a budget is, fixed and variable costs, paying yourself first and zero-based budgets.'),
        ('Budgeting: habits that last', 'Weekly check-ins, variable income, goals, cash flow and sinking funds.')]),
    'debt_credit_basics': ([9], [
        ('Interest and minimum payments', 'How interest and compound interest make debt grow, and why minimum payments keep you in it.'),
        ('Credit scores and paying off debt', 'Credit utilization, scores and reports, identity theft and payoff strategies.')]),
    'investing_basics_wealth_building': ([10], [
        ('Stocks, bonds and diversification', 'Compound growth, what a share and a bond are, and why diversification protects you.'),
        ('Investing for the long run', 'Regular investing, fees, index funds, asset allocation and taxes.')]),
    # Money, French
    'budget_personnel_bases': ([22], [
        ('Le budget : les bases', "Ce qu'est un budget, la règle 50/30/20, payer d'abord son épargne et les objectifs SMART."),
        ('Le budget au quotidien', 'Revenus variables, abonnements, budget annuel et sources fiables.')]),
    'dette_credit_bases': ([20], [
        ('Intérêts, mensualités et surendettement', 'Intérêts, TAEG, découvert, mensualités, stratégies de remboursement et surendettement.'),
        ('Comparer et suivre un crédit', "Assurance emprunteur, tableau d'amortissement, regroupement de crédits, taux d'endettement et sources officielles.")]),
    'investissement_epargne_bases': ([15], [
        ('Intérêts composés, ETF et placements', 'Intérêts composés, ETF, investissement régulier, assurance-vie, PEA, Livret A et inflation.'),
        ('Investir sans se mettre en danger', "Réserve d'urgence, choix d'un ETF, obligations, effet de levier, frais et rééquilibrage.")]),
    # Health, English
    'human_body_energy_basics': ([17], [
        ('Energy, muscles and stress', 'Energy balance, metabolism, how muscles grow, fitness and the stress response.'),
        ('Body systems and recovery', 'Insulin, the immune, heart and hormone systems, injuries and recovery.')]),
    'nutrition_science_basics': ([14], [
        ('Macronutrients and energy', 'Proteins, carbohydrates and fats, energy density, sugar and supplements.'),
        ('Fiber, blood sugar and food safety', 'Glycemic index, gut health, caffeine, alcohol, whole grains and safe food handling.')]),
    'mental_health_wellbeing_basics': ([12], [
        ('Stress, anxiety and sleep', 'The stress response, anxiety symptoms, therapy, sleep and exercise.'),
        ('Resilience and getting help', 'Social connection, self-compassion, medication, supporting others and breathing.')]),
    # Health, French
    'corps_humain_energie_bases': ([20], [
        ('Énergie, muscles et stress', 'Bilan énergétique, métabolisme, croissance musculaire, condition physique et stress.'),
        ('Les systèmes du corps et la récupération', 'Immunité, cœur et vaisseaux, hormones, température, blessures et récupération.')]),
    'nutrition_science_bases': ([15], [
        ('Macronutriments et énergie', 'Protéines, glucides et lipides, densité énergétique, sucre et compléments.'),
        ('Fibres, alcool et sécurité alimentaire', 'Fibres, moment des repas et des protéines, alcool, sodium et sécurité des aliments.')]),
    'sante_mentale_bien_etre_bases': ([16], [
        ('Stress, pensées et isolement', "La réaction au stress, les distorsions cognitives, la rumination, l'isolement et la TCC."),
        ("Prendre soin de soi et demander de l'aide", 'Vitamine D, alcool, exposition graduelle, burnout et deuil.')]),
    # Science, English
    'scientific_method_evidence': ([15], [
        ('How science tests ideas', 'Hypotheses, laws, confounders, blinding, and correlation versus causation.'),
        ('Reading the evidence', 'Effect sizes, preprints, burden of proof, confidence intervals, and absolute versus relative risk.')]),
    'reasoning_with_data_science_lit': ([], [('Reasoning with data', None)]),
    'climate_environment_science': ([7], [
        ('The greenhouse effect', 'How greenhouse gases warm the planet, feedback loops and rising seas.'),
        ('Impacts, solutions and climate claims', 'Biodiversity, warming scenarios, renewable energy, carbon pricing and checking climate claims.')]),
    # Science, French
    'methode_scientifique_preuves': ([15], [
        ('Comment la science teste une idée', 'Objectif de la méthode, lois, facteurs de confusion, aveugle, corrélation et causalité.'),
        ('Lire les preuves', "Taille d'effet, biais de publication, charge de la preuve, intervalle de confiance, risque absolu et relatif.")]),
    'raisonner_avec_donnees': ([], [('Raisonner avec les données', None)]),
    'climat_environnement_science': ([12], [
        ('Effet de serre et boucles de rétroaction', "L'effet de serre, le permafrost, le GIEC et les îlots de chaleur."),
        ('Énergie, politiques et points de bascule', 'Renouvelables, taxe carbone, alimentation, déforestation et subventions aux énergies fossiles.')]),
    # General culture, English
    'general_culture_history_civics': ([19], [
        ('Key dates and how states work', 'Landmark dates, industrialization, political systems, GDP and the separation of powers.'),
        ('Empires, colonialism and world politics', 'Historical sources, empires, colonialism, political ideas, treaties and the veto.')]),
    'general_culture_geography_world_basics': ([12], [
        ('Maps, climate and resources', 'Continents, latitude and longitude, resources and sustainable development.'),
        ('Cities, trade and the world economy', 'Capitals, urbanization, pandemics, BRICS, desertification and trade.')]),
    'general_culture_philosophy_thinking': ([8], [
        ('Arguments and fallacies', 'What makes an argument valid, and the fallacies that weaken one.'),
        ('Knowledge, ethics and critical thinking', 'Epistemology, confirmation bias, the trolley problem, the Socratic method and paradigm shifts.')]),
    # General culture, French
    'culture_generale_reperes_essentiels': ([14], [
        ('Dates clés et institutions', "Grandes dates, Lumières, séparation des pouvoirs, ONU et sources historiques."),
        ('Empires, décolonisation et idées politiques', "Route de la soie, âge d'or islamique, décolonisation, révolutions et nationalisme.")]),
    'culture_generale_geographie_monde': ([9], [
        ('Cartes, climat et ressources', 'Latitude, projections cartographiques et ressources renouvelables.'),
        ('Échanges, migrations et géopolitique', "Chaînes d'approvisionnement, migrations, route de la soie, régions géopolitiques et investissements.")]),
    'culture_generale_philosophie_pensee': ([13], [
        ('Arguments et sophismes', 'Évaluer un argument et une source, et repérer les sophismes.'),
        ('Éthique et esprit critique', 'Utilitarisme, dilemme du tramway, méthode socratique, corrélation et pensée de groupe.')]),
    # Code de la route
    'code_route_panneaux_signalisation': ([17, 30], [
        ('Formes, couleurs et interdictions', 'Lire un panneau à sa forme et à sa couleur, et les principales interdictions.'),
        ('Panneaux de danger', 'Les panneaux triangulaires qui annoncent un danger.'),
        ('Indications, services et zones réglementées', 'Directions, services, tunnels et zones à règles particulières.')]),
    'code_route_priorites_intersections': ([25], [
        ('Priorité à droite, feux et stop', 'Qui passe en premier aux intersections, aux feux et aux stops.'),
        ('Giratoires et situations délicates', 'Sas vélo, chaussées rétrécies, bus, dépassements et cas inhabituels.')]),
    'code_route_vitesse_distances_conditions': ([20], [
        ('Limites de vitesse et distances', 'Les vitesses maximales, la distance de sécurité et la distance de réaction.'),
        ('Conduire par mauvais temps', 'Aquaplanage, verglas, feux, deux-roues, autoroute et tunnels.')]),
    'code_route_securite_vehicule_premiers_secours': ([22], [
        ('Contrôler son véhicule', 'Le tour du véhicule, les pneus, les réglages et les voyants.'),
        ('Panne, accident et premiers secours', "Que faire en cas de panne ou d'accident, et les gestes qui sauvent.")]),
    'code_route_ecoconduite_partage_route': ([16], [
        ("L'éco-conduite", 'Conduire en consommant moins : rapports, pression des pneus, anticipation.'),
        ('Partager la route', 'Covoiturage, angle mort, deux-roues, transports collectifs et courtoisie.')]),
    # Cybersecurity, English
    'cybersecurity_privacy_essentials': ([], [('Security and privacy essentials', None)]),
    'practical_cybersecurity_foundations': ([19], [
        ('Threat modeling and incident response', 'Threat models, zero trust, sandboxing, macOS persistence, outbound traffic and logs.'),
        ('Keys, the cloud and the supply chain', 'Supply-chain attacks, API keys, OAuth scopes, defense in depth and cloud security.')]),
}

# Merged decks, appended to v2 in this order. Chapters follow the order of `sources`.
TOPICS = [
    dict(stableId='cs50_computer_science', name='CS50: Computer Science', language='en',
         description="Harvard's CS50 in one deck: computational thinking, C, algorithms, memory, then Python, SQL and the web.",
         color='red', category='Technology', difficulty='Beginner',
         tags=['cs50', 'computer_science', 'c_programming', 'algorithms', 'python', 'web'],
         sources=['computer_science_cs50_foundations', 'cs50_c_programming_basics', 'cs50_arrays_algorithms',
                  'cs50_memory_data_structures', 'cs50_python_sql_web']),
    dict(stableId='cs50_informatique', name='CS50 : informatique', language='fr',
         description="Le cours CS50 de Harvard, du premier algorithme au web : pensée informatique, C, algorithmes, mémoire, Python et SQL.",
         color='red', category='Technology', difficulty='Débutant',
         tags=['cs50', 'informatique', 'programmation', 'algorithmes', 'python', 'web'],
         sources=['informatique_fondements_cs50', 'cs50_programmation_c_bases', 'cs50_tableaux_algorithmes',
                  'cs50_memoire_structures_donnees', 'cs50_python_sql_web_fr']),
    dict(stableId='web3', name='Web3', language='en',
         description='How blockchains work, from blocks and consensus to smart contracts, DeFi and DAOs.',
         color='purple', category='Technology', difficulty='Intermediate',
         tags=['web3', 'blockchain', 'ethereum', 'smart-contracts', 'defi', 'governance'],
         sources=['web3_blockchain_basics', 'web3_smart_contracts_ethereum', 'web3_defi_governance']),
    dict(stableId='web3_fr', name='Web3', language='fr',
         description='Comment fonctionne une blockchain, des blocs et du consensus aux smart contracts, à la DeFi et aux DAO.',
         color='purple', category='Technology', difficulty='Intermédiaire',
         tags=['web3', 'blockchain', 'ethereum', 'smart-contracts', 'defi', 'gouvernance'],
         sources=['web3_blockchain_bases', 'web3_contrats_intelligents_ethereum', 'web3_defi_gouvernance']),
    dict(stableId='money_basics', name='Money basics', language='en',
         description='Everyday money: build a budget, handle debt and credit, and start investing.',
         color='green', category='Economics', difficulty='Beginner',
         tags=['personal_finance', 'budget', 'debt', 'credit', 'investing', 'savings'],
         sources=['budget_basics_everyday_money', 'debt_credit_basics', 'investing_basics_wealth_building']),
    dict(stableId='bases_argent', name="Les bases de l'argent", language='fr',
         description="L'argent au quotidien en France : faire son budget, maîtriser le crédit, épargner et investir.",
         color='blue', category='Economics', difficulty='Débutant',
         tags=['argent', 'budget', 'credit', 'epargne', 'investissement', 'france'],
         sources=['budget_personnel_bases', 'dette_credit_bases', 'investissement_epargne_bases']),
    dict(stableId='health_basics', name='Health basics', language='en',
         description='How your body uses energy, what to eat, and how to look after your mental health.',
         color='green', category='Health', difficulty='Beginner',
         tags=['health', 'biology', 'nutrition', 'mental_health', 'sleep', 'exercise'],
         sources=['human_body_energy_basics', 'nutrition_science_basics', 'mental_health_wellbeing_basics']),
    dict(stableId='sante_bases', name='Santé : les bases', language='fr',
         description="Comment le corps utilise l'énergie, comment bien manger et comment prendre soin de sa santé mentale.",
         color='green', category='Health', difficulty='Débutant',
         tags=['sante', 'biologie', 'nutrition', 'sante_mentale', 'sommeil', 'sport'],
         sources=['corps_humain_energie_bases', 'nutrition_science_bases', 'sante_mentale_bien_etre_bases']),
    dict(stableId='science_literacy', name='Science literacy', language='en',
         description='How science works, how to reason with data, and what the evidence says about the climate.',
         color='green', category='Science', difficulty='Beginner',
         tags=['science', 'evidence', 'statistics', 'critical_thinking', 'climate'],
         sources=['scientific_method_evidence', 'reasoning_with_data_science_lit', 'climate_environment_science']),
    dict(stableId='culture_scientifique', name='Culture scientifique', language='fr',
         description='Comment fonctionne la science, comment raisonner avec des données et ce que disent les preuves sur le climat.',
         color='green', category='Science', difficulty='Débutant',
         tags=['science', 'preuves', 'statistiques', 'esprit_critique', 'climat'],
         sources=['methode_scientifique_preuves', 'raisonner_avec_donnees', 'climat_environnement_science']),
    dict(stableId='general_culture', name='General culture', language='en',
         description='Key history and civics, world geography, and the basics of philosophy and critical thinking.',
         color='orange', category='General Culture', difficulty='Beginner',
         tags=['history', 'civics', 'geography', 'philosophy', 'critical_thinking'],
         sources=['general_culture_history_civics', 'general_culture_geography_world_basics',
                  'general_culture_philosophy_thinking']),
    dict(stableId='culture_generale', name='Culture générale', language='fr',
         description="Repères d'histoire et de société, géographie du monde, bases de la philosophie et de l'esprit critique.",
         color='orange', category='General Culture', difficulty='Débutant',
         tags=['culture_generale', 'histoire', 'geographie', 'philosophie', 'esprit_critique'],
         sources=['culture_generale_reperes_essentiels', 'culture_generale_geographie_monde',
                  'culture_generale_philosophie_pensee']),
    dict(stableId='code_de_la_route', name='Code de la route', language='fr',
         description='Tout le Code de la route : panneaux, priorités, vitesses et distances, sécurité du véhicule, premiers secours et éco-conduite.',
         color='red', category='Driving', difficulty='Débutant',
         tags=['code', 'route', 'conduite', 'panneaux', 'priorite', 'securite'],
         sources=['code_route_panneaux_signalisation', 'code_route_priorites_intersections',
                  'code_route_vitesse_distances_conditions', 'code_route_securite_vehicule_premiers_secours',
                  'code_route_ecoconduite_partage_route']),
    dict(stableId='cybersecurity', name='Cybersecurity', language='en',
         description='Protect your accounts, devices and data, then go further with threat modeling, secrets and incident response.',
         color='red', category='Technology', difficulty='Beginner',
         tags=['cybersecurity', 'privacy', 'passwords', 'phishing', 'threat_modeling'],
         sources=['cybersecurity_privacy_essentials', 'practical_cybersecurity_foundations']),
]

# Essentials decks that join an AI course as a last chapter. `duplicates` maps a card of the essentials deck
# to the course card (by its exact front) whose question it repeats: that card is dropped, and a learner's
# progress on it goes to the course card.
RECAPS = [
    # `at`: the published position of the first recap card. Course cards written later go after the recap,
    # as the app derives a catalog card's id from its position.
    dict(source='ai_literacy_essentials', course='ai_literacy_course', chapterId='essentials_recap', at=452,
         title='Essentials recap',
         summary='The basics behind AI: how machines learn, where bias comes from, what AI means for jobs and '
                 'rules, and how to judge claims about it.',
         duplicates={
             4: 'What is training, for an AI?',
             6: 'On its own, with no search tool, how does a chatbot produce a reply?',
             7: "What is a chatbot's context window?",
             8: 'What is an AI hallucination?',
             9: 'In the score, pick and repeat loop, which step checks that a sentence is true?',
             10: "Nobody wrote bias into the face AIs' code. Where did the gap come from?",
             18: ('One AI sounds sure: your bus fare is 2 euros. Another hesitates, says 3 and links the bus '
                  "company's fare page, which shows 3. What should you believe, and why?"),
             19: 'What is the alignment problem, in plain words?',
             23: "Nobody wrote bias into the face AIs' code. Where did the gap come from?",
             24: 'What is an adversarial example?',
         }),
    dict(source='litteratie_ia_essentiels', course='ai_literacy_course_fr', chapterId='essentials_recap',
         title='Récapitulatif des essentiels',
         summary="Les bases de l'IA : comment une machine apprend, d'où viennent les biais, ce que l'IA change pour "
                 "l'emploi et la société, et comment juger ce qu'on en dit.",
         duplicates={
             3: 'Sans outil de recherche, comment un chatbot fabrique-t-il sa réponse ?',
             4: "Personne n'a codé ce biais. D'où peut venir un tel écart ?",
             18: "Comment appelle-t-on l'étude de ce qui se passe à l'intérieur d'une IA ?",
         }),
]


def no_dash(x):
    """Replace every em dash in a string, list or dict with a comma."""
    if isinstance(x, str):
        s = re.sub(r'\s*' + EM_DASH + r'\s*', ', ', x)
        return re.sub(r'^, ', '', s)
    if isinstance(x, list):
        return [no_dash(v) for v in x]
    if isinstance(x, dict):
        return {k: no_dash(v) for k, v in x.items()}
    return x


def plain(s):
    """A front with ordinary spaces, to match French fronts typed without no-break spaces."""
    return s.replace('\u00a0', ' ').replace('\u202f', ' ')


def text(s, lang):
    return fr_typo(s) if lang == 'fr' else s


def chapters_of(old, lang):
    """[(chapter id, start, end, title, summary)] for one old deck."""
    cuts, titles = CHAPTERS[old['stableId']]
    n = len(old['cards'])
    bounds = [0, *cuts, n]
    if len(titles) != len(bounds) - 1:
        sys.exit(f"{old['stableId']}: {len(bounds) - 1} chapters but {len(titles)} titles")
    out = []
    for k, ((a, b), (title, summary)) in enumerate(zip(zip(bounds, bounds[1:]), titles)):
        cid = old['stableId'] if k == 0 else f"{old['stableId']}_{k + 1}"
        out.append((cid, a, b, text(title, lang), text(summary if summary else no_dash(old['description']), lang)))
    return out


def merge_topic(topic, flat, migration, stats):
    lang = topic['language']
    deck = {k: topic[k] for k in ('stableId', 'name', 'description', 'color', 'category', 'language',
                                  'difficulty', 'tags')}
    for k in ('name', 'description'):
        deck[k] = text(deck[k], lang)
    deck.update(cards=[], sampleIdeas=[], chapters=[])
    olds = [flat[s] for s in topic['sources']]
    active = [o.get('isActive', True) for o in olds]
    if not any(active):
        deck['isActive'] = False
    order = 0
    for old in olds:
        segs = chapters_of(old, lang)
        card_map = [None] * len(old['cards'])
        for cid, a, b, title, summary in segs:
            order += 1
            deck['chapters'].append({'id': cid, 'order': order, 'title': title, 'summary': summary})
            for i in range(a, b):
                card = no_dash(copy.deepcopy(old['cards'][i]))
                card['chapterId'] = cid
                card_map[i] = {'index': len(deck['cards']), 'chapterId': cid}
                deck['cards'].append(card)
        note_map = []
        for idea in old['sampleIdeas']:
            links = idea.get('linkedCardIndices', [])
            # A note joins the chapter that holds most of its cards (the first one on a tie);
            # links to cards of another chapter are dropped, as a note belongs to one chapter.
            counts = [sum(1 for i in links if a <= i < b) for _, a, b, _, _ in segs]
            seg = segs[counts.index(max(counts))] if links else segs[0]
            cid, a, b = seg[0], seg[1], seg[2]
            kept = [card_map[i]['index'] for i in links if a <= i < b]
            stats['links_dropped'] += len(links) - len(kept)
            new = no_dash(copy.deepcopy(idea))
            new['linkedCardIndices'] = kept
            new['chapterId'] = cid
            note_map.append({'index': len(deck['sampleIdeas']), 'chapterId': cid})
            deck['sampleIdeas'].append(new)
        migration[old['stableId']] = {'newDeckStableId': deck['stableId'], 'chapterId': segs[0][0],
                                      'cards': card_map, 'notes': note_map}
    deck['minAppVersion'] = MERGED_MIN
    return deck


def add_recap(recap, flat, course, migration, stats):
    src = flat[recap['source']]
    lang = src['language']
    at = recap.get('at', len(course['cards']))
    later = course['cards'][at:]
    del course['cards'][at:]
    size = sum(i not in recap['duplicates'] for i in range(len(src['cards'])))
    for idea in course['sampleIdeas']:
        idea['linkedCardIndices'] = [k + size if k >= at else k for k in idea['linkedCardIndices']]
    # Positions in the finished deck: the recap sits at `at`, the later course cards follow it.
    fronts = {plain(c['front']): i for i, c in enumerate(course['cards'])}
    fronts.update({plain(c['front']): at + size + i for i, c in enumerate(later)})
    by_index = {i: c for i, c in enumerate(course['cards'])}
    by_index.update({at + size + i: c for i, c in enumerate(later)})
    cid = recap['chapterId']
    if any(ch['id'] == cid for ch in course['chapters']):
        sys.exit(f"{course['stableId']}: chapter {cid} already exists")
    tiered = any('tier' in c for c in course['cards'])
    card_map = [None] * len(src['cards'])
    for i, card in enumerate(src['cards']):
        if i in recap['duplicates']:
            target = plain(recap['duplicates'][i])
            if target not in fronts:
                sys.exit(f"{recap['source']} card {i}: no course card with front {target!r}")
            j = fronts[target]
            card_map[i] = {'index': j, 'chapterId': by_index[j]['chapterId'], 'duplicate': True}
            stats['duplicates'][recap['source']] += 1
            continue
        new = no_dash(copy.deepcopy(card))
        new['chapterId'] = cid
        if tiered:
            new['tier'] = 'deeper'
        card_map[i] = {'index': len(course['cards']), 'chapterId': cid}
        course['cards'].append(new)
    course['cards'].extend(later)
    note_map = []
    for idea in src['sampleIdeas']:
        kept = [card_map[i]['index'] for i in idea.get('linkedCardIndices', [])
                if card_map[i]['chapterId'] == cid and not card_map[i].get('duplicate')]
        stats['links_dropped'] += len(idea.get('linkedCardIndices', [])) - len(kept)
        new = no_dash(copy.deepcopy(idea))
        new['linkedCardIndices'] = kept
        new['chapterId'] = cid
        note_map.append({'index': len(course['sampleIdeas']), 'chapterId': cid})
        course['sampleIdeas'].append(new)
    order = max(ch['order'] for ch in course['chapters']) + 1
    course['chapters'].append({'id': cid, 'order': order, 'title': text(recap['title'], lang),
                               'summary': text(recap['summary'], lang)})
    migration[recap['source']] = {'newDeckStableId': course['stableId'], 'chapterId': cid,
                                  'cards': card_map, 'notes': note_map}


def build():
    flat_list = json.loads(FLAT.read_text(encoding='utf-8'))
    flat = {d['stableId']: d for d in flat_list}
    v2 = copy.deepcopy(flat_list)
    by_id = {d['stableId']: d for d in v2}
    for cid in ('ai_literacy_course', 'ai_literacy_course_fr'):
        by_id[cid]['minAppVersion'] = COURSE_MIN
    migration = {}
    stats = {'links_dropped': 0, 'duplicates': {r['source']: 0 for r in RECAPS}}
    merged = []
    for topic in TOPICS:
        for s in topic['sources']:
            by_id[s]['maxAppVersion'] = SPLIT_MAX
        merged.append(merge_topic(topic, flat, migration, stats))
    # An AI course appears twice under one stableId, with disjoint version ranges: today's entry for
    # apps 2.4.x (unchanged, no recap chapter), and the entry with the recap chapter for 2.5.0 and later.
    courses = []
    for recap in RECAPS:
        by_id[recap['source']]['maxAppVersion'] = SPLIT_MAX
        old = by_id[recap['course']]
        new = copy.deepcopy(old)
        old['maxAppVersion'] = SPLIT_MAX
        new['minAppVersion'] = MERGED_MIN
        add_recap(recap, flat, new, migration, stats)
        courses.append(new)
    taken = set(by_id)
    for d in merged:
        if d['stableId'] in taken:
            sys.exit(f"merged stableId {d['stableId']} is already used")
        taken.add(d['stableId'])
    v2.extend(merged)
    v2.extend(courses)
    # Every chapter this script wrote holds 5 to 25 cards and no em dash.
    for d in merged + courses:
        for ch in d['chapters']:
            if 'videoId' in ch:
                continue
            n = sum(1 for c in d['cards'] if c['chapterId'] == ch['id'])
            if not CHAPTER_CARDS[0] <= n <= CHAPTER_CARDS[1]:
                sys.exit(f"{d['stableId']} chapter {ch['id']}: {n} cards")
    for d in merged + courses:
        if EM_DASH in json.dumps(d, ensure_ascii=False):
            sys.exit(f"{d['stableId']}: em dash left")
    mig = {
        'about': 'One deck per topic (Rappelia issue 289). For each old deck of the catalog: the merged deck, '
                 'its first chapter, and for each old card and note (by position) its position and chapter in '
                 'the new deck. "duplicate": true marks an old card dropped because the course asks the same '
                 'question; its progress goes to the card at that position. The AI courses gain an '
                 '"essentials_recap" chapter in 2.5.0: an install that already holds an AI course must ADD the '
                 'recap cards and notes (from card position '
                 + ', '.join(f"{r.get('at', len(flat[r['course']]['cards']))} in {r['course']}" for r in RECAPS)
                 + '), not only move progress onto them.',
        'minAppVersion': MERGED_MIN,
        'decks': migration,
    }
    return v2, mig, merged, stats


def dump(x):
    return json.dumps(x, ensure_ascii=False, indent=2)


def main(argv):
    v2, mig, merged, stats = build()
    out = {V2: dump(v2), MIGRATION: dump(mig) + '\n'}
    if '--check' in argv:
        stale = [p.name for p, s in out.items() if not p.exists() or p.read_text(encoding='utf-8') != s]
        if stale:
            print(f"out of date: {', '.join(stale)} (run python3 scripts/build_v2.py)")
            return 1
        print('OK: sample_decks_v2.json and deck_migration_v3.json are up to date')
        return 0
    for p, s in out.items():
        p.write_text(s, encoding='utf-8')
    for d in merged:
        print(f"{d['name']}: {len(d['chapters'])} chapters, {len(d['cards'])} cards, {len(d['sampleIdeas'])} notes")
    print(f"duplicates dropped: {stats['duplicates']}, note links dropped: {stats['links_dropped']}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
