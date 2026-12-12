"""Contenu du portfolio : une seule source pour la page d'accueil et les pages projet."""

GITHUB = "https://github.com/pat-pajero85"
LINKEDIN = "https://www.linkedin.com/in/patrick-mwania-data-analyst"
CV = "assets/CV_Patrick_Mwania_Data_Analyst.pdf"

A_PROPOS = [
    "Après plusieurs années au contact des clients et des fournisseurs, notamment chez Noz à Saint-Berthevin, "
    "je me suis formé à la data et à l'IA à la Wild Code School (titre RNCP niveau 6, 2026).",
    "Ma spécialité : les données publiques et territoriales. Je pars d'une vraie question sur les Pays de la Loire "
    "(transport, emploi, logement), je vais chercher les données officielles, je les nettoie, je les relie, puis je "
    "réponds avec des chiffres, un tableau de bord et une explication claire.",
    "Ce qui me distingue : je documente mes choix et je dis toujours ce que mes résultats ne montrent pas. "
    "Le code et les tests de chaque projet ci-dessous sont publics sur GitHub.",
]

PROJETS = [
    {
        "slug": "assistant-sql",
        "titre": "Assistant SQL en langage naturel",
        "question": "Peut-on interroger des données en français, sans écrire une ligne de SQL ?",
        "reponse": "Oui : l'IA écrit la requête, des garde-fous la contrôlent, la base répond. "
                   "Chaque réponse montre son SQL pour être vérifiable.",
        "stack": ["Python", "SQL", "IA générative (Gemini)", "Streamlit", "pytest"],
        "image": "assistant-sql",
        "repo": f"{GITHUB}/ASSISTANT_SQL_DATA",
        "demo": "https://assistant-sql-patrick.streamlit.app/",
        "contexte": "Dans beaucoup d'équipes, une question chiffrée simple attend que quelqu'un de l'équipe data "
                    "écrive la requête. Ce projet donne un accès direct aux résultats de mes deux autres projets "
                    "(emploi data et valeur verte), en français, avec une sécurité suffisante pour une démo publique.",
        "donnees": "Les résultats agrégés publiés par mes projets « Observatoire de l'emploi data » et « Valeur verte », "
                   "réunis dans une base SQLite de 14 tables (offres et tension par métier, décote par étiquette DPE, prix "
                   "médians au m² par type de bien, par année et par étiquette…), décrite colonne par colonne et "
                   "complétée par un glossaire des indicateurs (décote, passoire thermique, prix observé…).",
        "methode": [
            "La question est envoyée à l'API Gemini avec la description des tables, le glossaire et des exemples.",
            "Le modèle renvoie une requête SQL et une explication en une ou deux phrases pour un non-technicien.",
            "Avant exécution, la requête est contrôlée : lecture seule, une seule instruction, tables connues, "
            "200 lignes et 3 secondes au maximum. Une question hors sujet est signalée au lieu d'être inventée.",
            "Quand la donnée exacte n'existe pas, le modèle répond avec la plus proche et l'appli l'affiche "
            "dans un encadré « Réponse approchée ».",
            "Si le modèle principal est saturé ou son quota gratuit épuisé, l'appli bascule sur un modèle de secours ; "
            "un script GitHub Actions réveille la démo toutes les 8 heures.",
            "Un jeu de 46 questions, dont 10 pièges (tentatives de modification, questions hors sujet), mesure la "
            "justesse, le temps de réponse et la consommation.",
        ],
        "resultats": [
            "100 % de réponses justes sur 33 questions de test, 10 pièges bloqués sur 10.",
            "Quand la donnée exacte manque, l'assistant répond avec la plus proche et le signale (3 cas sur 3).",
            "Les 7 exemples de la consigne comptent : sans eux, 93 % seulement, le modèle devenant trop prudent.",
            "L'évaluation a révélé un vrai bug de données (noms de département vides), corrigé et testé.",
            "Six questions suggérées répondent instantanément, sans appel à l'IA.",
            "105 tests automatisés, dont des tests de l'interface.",
        ],
        "conclusion": "L'IA ne remplace pas la rigueur : ce sont le dictionnaire de données, le glossaire et les "
                      "garde-fous qui rendent les réponses justes et vérifiables.",
        "illustrations": [("assistant-sql", "Une question suggérée : graphique, tableau et requête SQL affichés")],
    },
    {
        "slug": "valeur-verte",
        "titre": "Valeur verte des logements",
        "question": "Un logement bien classé au DPE se vend-il plus cher qu'une passoire thermique ?",
        "reponse": "Oui : à caractéristiques égales, une maison classée G se vend 19,5 % moins cher "
                   "qu'une maison classée D, et jusqu'à 26 % en Mayenne et en Sarthe.",
        "stack": ["Python", "SQLite", "statsmodels", "Power BI", "pytest"],
        "image": "valeur-verte",
        "repo": f"{GITHUB}/VALEUR_VERTE_PDL",
        "demo": None,
        "contexte": "Depuis 2025, les logements classés G ne peuvent plus être mis en location ; les F suivront en "
                    "2028. Propriétaires, notaires et collectivités ont besoin de savoir ce que l'étiquette énergétique "
                    "change réellement au prix de vente en Pays de la Loire.",
        "donnees": "246 453 ventes de logements (DVF géolocalisées, juillet 2021 – décembre 2025) et 831 312 "
                   "diagnostics de performance énergétique de l'ADEME, sur les cinq départements de la région.",
        "methode": [
            "Les deux bases n'ont aucun identifiant commun : rapprochement par adresse normalisée, puis par "
            "proximité géographique (50 m au plus), en écartant les 35 523 cas ambigus.",
            "75 756 ventes reliées à leur DPE (30,7 %).",
            "Modèle de prix hédonique : écart de prix au m² par étiquette, à surface, commune, époque de "
            "construction et trimestre de vente égaux, avec intervalles de confiance.",
            "Tableau de bord Power BI de 3 pages ; seuls des résultats agrégés sont publiés.",
        ],
        "resultats": [
            "Maison A : +13,4 % ; maison G : −19,5 % ; appartement G : −11,0 % par rapport à la classe D.",
            "Décote d'une maison G : environ −26 % en Mayenne et en Sarthe, −15 % en Loire-Atlantique.",
            "8,2 % des DPE de la région sont classés F ou G.",
            "Prix médian observé d'une maison dans la région : 2 869 €/m² en classe A contre 1 667 €/m² en G. "
            "Cet écart brut mélange l'étiquette, le lieu et l'âge du logement : c'est pourquoi le modèle compare "
            "à caractéristiques égales.",
            "La comparaison naïve entre communes exagère fortement l'effet : elle mélange l'étiquette et "
            "l'écart entre villes et campagne.",
        ],
        "conclusion": "L'étiquette énergétique pèse sur les prix, surtout là où le marché est détendu. Le modèle "
                      "mesure un écart à caractéristiques observées égales, pas une causalité stricte.",
        "illustrations": [("valeur-verte", "Écart de prix par étiquette et par département"),
                          ("valeur-verte-naif", "Le piège de la comparaison entre communes"),
                          ("valeur-verte-carte", "Où sont les passoires thermiques ?")],
    },
    {
        "slug": "observatoire-emploi",
        "titre": "Observatoire de l'emploi data",
        "question": "Où sont les offres d'emploi data en Pays de la Loire, et vers quels postes un junior "
                    "doit-il se tourner ?",
        "reponse": "1 590 offres data en un an, dont 68 % en Loire-Atlantique. L'analyste décisionnel BI offre "
                   "presque autant de postes que le data analyst, avec très peu de candidats.",
        "stack": ["Python", "API France Travail", "SQLite", "Power BI"],
        "image": "observatoire",
        "repo": f"{GITHUB}/observatoire-emploi-data",
        "demo": None,
        "contexte": "En recherche d'emploi dans la région, je voulais décider où candidater à partir de données "
                    "officielles plutôt que d'impressions.",
        "donnees": "Statistiques de France Travail (API Marché du travail : offres, demandeurs d'emploi, tension) "
                   "pour 9 métiers data, et référentiel des métiers et compétences ROME 4.0.",
        "methode": [
            "169 appels d'API sur la région, ses 5 départements et la France métropolitaine ; réponses brutes "
            "conservées en SQLite.",
            "Indicateurs : volume d'offres, demandeurs par offre, tension, évolution depuis fin 2021.",
            "Comparaison des compétences de chaque métier avec mon profil.",
            "Tableau de bord Power BI de 2 pages, dont une page « Où postuler ? ».",
        ],
        "resultats": [
            "Les offres data reculent de 5 % depuis fin 2021 dans la région, contre 21 % en France.",
            "Data engineer domine (550 offres) ; data analyst compte 210 offres et 0,76 demandeur par offre.",
            "Analyste décisionnel BI : 200 offres pour seulement 10 demandeurs d'emploi.",
            "86 % de CDI ; un Bac+5 est demandé dans 53 % des offres.",
        ],
        "conclusion": "Pour un profil junior Python, SQL et Power BI, l'analyste décisionnel BI est la cible la plus "
                      "prometteuse : forte demande, peu de concurrence et bonne adéquation des compétences.",
        "illustrations": [("observatoire", "Le marché data en Pays de la Loire"),
                          ("observatoire-2", "Où postuler ? Volume d'offres et adéquation avec mon profil"),
                          ("observatoire-evol", "Évolution des offres data depuis fin 2021")],
    },
    {
        "slug": "transport",
        "titre": "Offre de transport en Pays de la Loire",
        "question": "Où l'offre de transport collectif est-elle la plus faible dans la région ?",
        "reponse": "Un jour ouvré, 34 % des 7 654 arrêts ont moins de 5 départs, surtout sur le réseau "
                   "interurbain ALEOP.",
        "stack": ["Python", "SQL", "FastAPI", "scikit-learn", "Power BI"],
        "image": "transport",
        "repo": f"{GITHUB}/projet-final-patrick",
        "demo": None,
        "contexte": "Projet final de la formation Wild Code School : repérer les arrêts et créneaux les moins "
                    "bien desservis, et prévoir l'offre attendue par arrêt, jour et période horaire.",
        "donnees": "Horaires publiés au format GTFS par DESTINEO : 4 millions de passages, 20 170 arrêts, "
                   "1 029 lignes. Il s'agit de l'offre planifiée, pas de la fréquentation.",
        "methode": [
            "Diagnostic qualité, nettoyage en SQL et base SQLite normalisée (clés, contraintes, vues).",
            "API REST FastAPI pour consulter arrêts, référentiels et indicateurs, avec tests automatisés.",
            "Analyse exploratoire par période, type de jour et nombre de lignes.",
            "Prévision de l'offre : 5 méthodes comparées, dont du gradient boosting.",
            "Audit de la première évaluation, qui portait sur des dates presque vides : méthode entièrement revue.",
        ],
        "resultats": [
            "20 % des arrêts n'ont aucun départ entre 6 h et 9 h un jour ouvré.",
            "L'offre baisse de 27 % le samedi et de 73 % le dimanche.",
            "Un profil calendaire simple prévoit l'offre avec une erreur moyenne de 0,115 départ, près de 4 fois "
            "moins que le gradient boosting.",
        ],
        "conclusion": "Une méthode simple et bien calée bat le machine learning ici, et l'audit de ma propre "
                      "évaluation a changé les conclusions : c'est la partie du projet dont je suis le plus fier.",
        "illustrations": [("transport", "Tableau de bord : où l'offre est-elle la plus faible ?"),
                          ("transport-carte", "Offre par arrêt un jour ouvré"),
                          ("transport-prevision", "Prévision et offre réelle sur 5 semaines de test")],
    },
    {
        "slug": "fao-datalab",
        "titre": "FAO DataLab : sécurité alimentaire",
        "question": "Qu'est-ce qui, dans l'alimentation d'un pays, est associé à la sous-nutrition ?",
        "reponse": "La disponibilité calorique est le signal le plus fort (corrélation de −0,89). Un profil "
                   "« régime céréalier pauvre » concentre 65 % des personnes sous-alimentées mesurées.",
        "stack": ["Python", "pandas", "scikit-learn", "Jupyter"],
        "image": "fao",
        "repo": f"{GITHUB}/fao-datalab",
        "demo": None,
        "contexte": "Projet de formation : aider à cibler l'aide alimentaire en comprenant quelles régions sont les "
                    "plus touchées et quels profils alimentaires sont associés à la sous-nutrition.",
        "donnees": "Données FAO 2013 (bilans alimentaires, population, sous-alimentation) de 174 pays et territoires.",
        "methode": [
            "Diagnostic qualité des 5 fichiers avec un profiler Python testé, une décision documentée par anomalie.",
            "Corrélations de Spearman et tests de Kruskal-Wallis.",
            "Régression log-linéaire pour estimer les taux manquants, signalés comme tels.",
            "ACP et clustering K-Means pour définir des profils alimentaires.",
        ],
        "resultats": [
            "Taux médian de sous-nutrition d'environ 23 % en Afrique subsaharienne ; l'Asie regroupe près de 70 % "
            "des personnes sous-alimentées mesurées.",
            "Modèle d'imputation : R² de 0,76 en validation croisée, erreur moyenne d'environ 5 points.",
            "4 profils alimentaires, dont un « régime céréalier pauvre » de 49 pays.",
        ],
        "conclusion": "Les profils alimentaires donnent une grille simple pour prioriser l'aide ; les valeurs "
                      "imputées restent distinguées des valeurs mesurées.",
        "illustrations": [("fao", "Disponibilité calorique et taux de sous-nutrition"),
                          ("fao-clusters", "Les 4 profils alimentaires")],
    },
]

COMPETENCES = [
    ("SQL", "Nettoyage, modélisation relationnelle, requêtes d'analyse", ["transport", "assistant-sql", "valeur-verte"]),
    ("Python", "pandas, NumPy, statsmodels, scikit-learn, pytest", ["valeur-verte", "fao-datalab", "transport"]),
    ("Power BI", "Modélisation, DAX, mise en forme conditionnelle, thèmes", ["valeur-verte", "observatoire-emploi", "transport"]),
    ("Statistiques et modélisation", "Régression, tests, validation croisée, clustering", ["valeur-verte", "fao-datalab", "transport"]),
    ("Données publiques et API", "France Travail, ADEME, DVF, GTFS, FAO", ["observatoire-emploi", "valeur-verte", "transport"]),
    ("IA générative appliquée aux données", "Prompting, sortie structurée, garde-fous, évaluation", ["assistant-sql"]),
    ("Applications et API", "FastAPI, Streamlit", ["transport", "assistant-sql"]),
    ("Versionnement", "Git et GitHub, README, tests automatisés", ["valeur-verte", "assistant-sql", "observatoire-emploi"]),
]

SOFT_SKILLS = [
    ("Rigueur", "Je documente mes décisions et je teste mon code."),
    ("Esprit critique", "J'ai remis en cause ma propre évaluation sur le projet transport."),
    ("Vulgarisation", "Chaque projet se résume en une question et une réponse compréhensibles par tous."),
    ("Autonomie", "Des données brutes au tableau de bord publié, de bout en bout."),
    ("Relation client", "Plusieurs années d'échanges avec clients et fournisseurs, en français et en anglais."),
]
