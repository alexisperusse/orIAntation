# Rejeu du 2026-11-25 : 10 profils et 2 profils longs, 1 fois

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**

Modèle demandé : `mistralai/mistral-small-3.2-24b-instruct`, température 0. Généré par `profils_dev/rejouer.py`.

## Mesures du lot 4c

- Retours aux règles (choix final) : 7 sur 12 [1, 2, 3, 4, 6, 7, 8]
- Deuxièmes essais : 7 [1, 2, 3, 4, 6, 7, 8]
- Plan B du découpage : 0 
- Citations du découpage qui finissent par un petit mot : 0 sur 43 
- Explications affichées dont la citation est introuvable dans le profil : 0 sur 25
- Essais refusés à cause de la citation de l'explication : 9
  - ValueError : Explication sans citation entre « » au début pour 51120.01.
  - ValueError : Explication sans citation entre « » au début pour 51120.01.
  - ValueError : Explication sans citation entre « » au début pour 13201.01.
  - ValueError : Citation de l'explication introuvable dans le profil pour 11201.00 : « compétences cochées : Leadership, Organisation et gestion du temps, Résolution de problèmes ».
  - ValueError : Citation de l'explication introuvable dans le profil pour 41403.07 : « organiser des activités sociales ».
  - ValueError : Explication sans citation entre « » au début pour 11202.00.
  - ValueError : Explication sans citation entre « » au début pour 11102.00.
  - ValueError : Explication sans citation entre « » au début pour 41200.00.
  - ValueError : Explication sans citation entre « » au début pour 51101.02.
- Explications de plus de 25 mots : 12 sur 25
- Appels faits : 26 ; appels bloqués par le plafond : 5

## Profil 1 : Karim (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1466 ; temps : 9.29 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "modérer une communauté de joueurs en ligne",
      "citation": "Modérateur d'une communauté Discord de 3 000 joueurs.",
      "source": "expériences"
    },
    {
      "texte": "composer de la musique électronique",
      "citation": "je compose de la musique électronique.",
      "source": "intérêts"
    },
    {
      "texte": "analyser les facteurs de succès des jeux vidéo",
      "citation": "J'aime comprendre pourquoi certains jeux deviennent des succès.",
      "source": "intérêts"
    },
    {
      "texte": "animer des soirées en tant que DJ",
      "citation": "DJ pour les soirées de mon association étudiante.",
      "source": "expériences"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| modérer une communauté de joueurs en ligne | Modérateur d'une communauté Discord de 3 000 joueurs. | expériences | oui | - |
| composer de la musique électronique | je compose de la musique électronique. | intérêts | oui | - |
| analyser les facteurs de succès des jeux vidéo | J'aime comprendre pourquoi certains jeux deviennent des succès. | intérêts | oui | - |
| animer des soirées en tant que DJ | DJ pour les soirées de mon association étudiante. | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- modérer une communauté de joueurs en ligne (expériences) : « Modérateur d'une communauté Discord de 3 000 joueurs. »
- composer de la musique électronique (intérêts) : « je compose de la musique électronique. »
- analyser les facteurs de succès des jeux vidéo (intérêts) : « J'aime comprendre pourquoi certains jeux deviennent des succès. »
- animer des soirées en tant que DJ (expériences) : « DJ pour les soirées de mon association étudiante. »

**20 candidates :**

1. Directeur des affaires électroniques (10022.04, Technologies de l'information) : morceau, « composer de la musique électronique »
2. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : morceau, « analyser les facteurs de succès des jeux vidéo »
3. Directeur de services d'hébergement (60031.00, Entrepreneuriat) : morceau, « animer des soirées en tant que DJ »
4. Rédacteur (non technique) (51111.02, Communications) : morceau, « composer de la musique électronique »
5. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : morceau, « analyser les facteurs de succès des jeux vidéo »
6. Développeur et programmeur de systèmes informatiques (21230.00, Technologies de l'information) : morceau, « composer de la musique électronique »
7. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « animer des soirées en tant que DJ »
8. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « modérer une communauté de joueurs en ligne »
9. Développeur et programmeur Web (21234.00, Technologies de l'information) : fusion, « modérer une communauté de joueurs en ligne »
10. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « animer des soirées en tant que DJ »
11. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « composer de la musique électronique »
12. Designer graphique (52120.01, Design) : fusion, « animer des soirées en tant que DJ »
13. Spécialiste de la cybersécurité (21220.00, Technologies de l'information) : fusion, « modérer une communauté de joueurs en ligne »
14. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « Mes compétences : Créativité, Communication orale, Programmation ou outils numériques »
15. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « animer des soirées en tant que DJ »
16. Scientifique des données (21211.00, Technologies de l'information) : fusion, « analyser les facteurs de succès des jeux vidéo »
17. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « animer des soirées en tant que DJ »
18. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « Mes compétences : Créativité, Communication orale, Programmation ou outils numériques »
19. Réviseur, rédacteur-réviseur ou chef des nouvelles (51110.00, Communications) : fusion, « modérer une communauté de joueurs en ligne »
20. Concepteur de sites Web (21233.00, Technologies de l'information) : fusion, « composer de la musique électronique »

**Choix final par le modèle :** règles d’affichage (plan B : ValueError : Explication sans citation entre « » au début pour 51120.01.) ; fournisseur : DeepInfra ; jetons : 7315 ; temps : 15.10 s ; essais : 2 (1er échec : ValueError : Explication sans citation entre « » au début pour 51120.01.) ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "51120.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"J'aime comprendre pourquoi certains jeux deviennent des succès\" : ce métier supervise les différentes étapes de la production de jeux vidéo."
    },
    {
      "code": "21232.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"J'aime comprendre pourquoi certains jeux deviennent des succès\" : ce métier conçoit, écrit et teste les codes des nouveaux systèmes et logiciels pour les jeux vidéo."
    },
    {
      "code": "21234.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"Modérateur d'une communauté Discord de 3 000 joueurs\" : ce métier utilise divers langages de programmation pour concevoir et modifier des sites web, y compris les communautés en ligne."
    },
    {
      "code": "12103.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"DJ pour les soirées de mon association étudiante\" : ce métier planifie, organise et coordonne des événements, y compris des soirées."
    },
    {
      "code": "51111.02",
      "etiquette": "Piste moins évidente",
      "explication": "\"je compose de la musique électronique\" : ce métier rédige des textes de blogues, des livres électroniques, des balados et autres formes de contenu Web."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Directeur des affaires électroniques (10022.04) | Technologies de l'information | piste (intérêts) d'après « je compose de la musique électronique. » | - |
| 2 | Proche de ce que tu as écrit | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès. » | - |
| 3 | Proche de ce que tu as écrit | Directeur de services d'hébergement (60031.00) | Entrepreneuriat | piste (expériences) d'après « DJ pour les soirées de mon association étudiante. » | - |
| 4 | Proche de ce que tu as écrit | Rédacteur (non technique) (51111.02) | Communications | piste (intérêts) d'après « je compose de la musique électronique. » | - |
| 5 | Piste moins évidente | Directeur de programmes de sports et de loisirs (50012.00) | Sports et loisirs | piste (expériences) d'après « DJ pour les soirées de mon association étudiante. » | - |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Directeur des affaires électroniques ; Proche de ce que tu as écrit : Producteur de films, télévision, radio et jeux vidéo ; Proche de ce que tu as écrit : Directeur de services d'hébergement ; Proche de ce que tu as écrit : Rédacteur (non technique) ; Piste moins évidente : Directeur de programmes de sports et de loisirs

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Gestionnaire de systèmes informatiques ; Développeur et programmeur de logiciels
- Seulement dans le rejeu : Directeur de services d'hébergement ; Directeur de programmes de sports et de loisirs

## Profil 2 : Inès (répétition 1)

- Spécialisation : Management
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1446 ; temps : 4.91 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "organiser le travail d'une équipe",
      "citation": "J'aime organiser le travail d'une équipe",
      "source": "intérêts"
    },
    {
      "texte": "trouver des façons de faire plus efficaces",
      "citation": "trouver des façons de faire plus efficaces",
      "source": "intérêts"
    },
    {
      "texte": "planifier les horaires et les commandes",
      "citation": "Je faisais les horaires et les commandes",
      "source": "expériences"
    }
  ],
  "a_eviter": ["travail les soirs", "travail les fins de semaine"]
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| organiser le travail d'une équipe | J'aime organiser le travail d'une équipe | intérêts | oui | - |
| trouver des façons de faire plus efficaces | trouver des façons de faire plus efficaces | intérêts | oui | - |
| planifier les horaires et les commandes | Je faisais les horaires et les commandes | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- organiser le travail d'une équipe (intérêts) : « J'aime organiser le travail d'une équipe »
- trouver des façons de faire plus efficaces (intérêts) : « trouver des façons de faire plus efficaces »
- planifier les horaires et les commandes (expériences) : « Je faisais les horaires et les commandes »

**20 candidates :**

1. Coordonnateur de la logistique de la production (13201.01, Opérations et logistique) : morceau, « organiser le travail d'une équipe »
2. Superviseur, coordination de la chaîne d'approvisionnement (12013.00, Opérations et logistique) : morceau, « organiser le travail d'une équipe »
3. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « planifier les horaires et les commandes »
4. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « Mes compétences : Leadership, Organisation et gestion du temps, Résolution de problèmes »
5. Directeur des achats (10012.00, Opérations et logistique) : fusion, « planifier les horaires et les commandes »
6. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « planifier les horaires et les commandes »
7. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « planifier les horaires et les commandes »
8. Adjoint de direction (12100.00, Gestion et management) : fusion, « trouver des façons de faire plus efficaces »
9. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « organiser le travail d'une équipe »
10. Directeur de systèmes de gestion des déchets (90011.05, Environnement) : fusion, « Mes compétences : Leadership, Organisation et gestion du temps, Résolution de problèmes »
11. Agent d'administration (13100.00, Gestion et management) : fusion, « organiser le travail d'une équipe »
12. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « trouver des façons de faire plus efficaces »
13. Coordonnateur de la logistique du transport (13201.02, Opérations et logistique) : fusion, « organiser le travail d'une équipe »
14. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Leadership, Organisation et gestion du temps, Résolution de problèmes »
15. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « organiser le travail d'une équipe »
16. Directeur des ressources humaines (10011.00, Ressources humaines) : fusion, « Mes compétences : Leadership, Organisation et gestion du temps, Résolution de problèmes »
17. Planificateur de services sociaux (41403.07, Santé et services sociaux) : fusion, « organiser le travail d'une équipe »
18. Directeur des ventes corporatives (60010.00, Marketing et ventes) : fusion, « Mes compétences : Leadership, Organisation et gestion du temps, Résolution de problèmes »
19. Superviseur de programmes de sports et de loisirs (41406.03, Sports et loisirs) : fusion, « organiser le travail d'une équipe »
20. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : fusion, « trouver des façons de faire plus efficaces »

**Choix final par le modèle :** règles d’affichage (plan B : ValueError : Citation de l'explication introuvable dans le profil pour 11201.00 : « compétences cochées : Leadership, Organisation et gestion du temps, Résolution de problèmes ».) ; fournisseur : DeepInfra ; jetons : 7296 ; temps : 12.51 s ; essais : 2 (1er échec : ValueError : Explication sans citation entre « » au début pour 13201.01.) ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "13201.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« J'aime organiser le travail d'une équipe » : ce métier coordonne et répartit les tâches, les travaux et les matériaux sur leur lieu de travail."
    },
    {
      "code": "12100.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« trouver des façons de faire plus efficaces » : ce métier coordonne les procédures administratives et les activités de relations publiques."
    },
    {
      "code": "13201.02",
      "etiquette": "Dans ta spécialisation",
      "explication": "« J'aime organiser le travail d'une équipe » : ce métier coordonne et surveille le mouvement des produits et veille à ce que les produits soient expédiés et reçus dans les délais prévus."
    },
    {
      "code": "11201.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« compétences cochées : Leadership, Organisation et gestion du temps, Résolution de problèmes » : ce métier offre des services à la direction dans des domaines tels que l'analyse de la structure, des opérations, de la gestion des méthodes ou des procédés."
    },
    {
      "code": "12103.00",
      "etiquette": "Piste moins évidente",
      "explication": "« Je faisais les horaires et les commandes » : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Coordonnateur de la logistique de la production (13201.01) | Opérations et logistique | piste (intérêts) d'après « J'aime organiser le travail d'une équipe » | - |
| 2 | Proche de ce que tu as écrit | Superviseur, coordination de la chaîne d'approvisionnement (12013.00) | Opérations et logistique | piste (intérêts) d'après « J'aime organiser le travail d'une équipe » | - |
| 3 | Dans ta spécialisation | Adjoint de direction (12100.00) | Gestion et management | piste (intérêts) d'après « trouver des façons de faire plus efficaces » | - |
| 4 | Dans ta spécialisation | Agent d'administration (13100.00) | Gestion et management | piste (intérêts) d'après « J'aime organiser le travail d'une équipe » | - |
| 5 | Piste moins évidente | Planificateur de congrès et d'événements (12103.00) | Communications | piste (expériences) d'après « Je faisais les horaires et les commandes » | - |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Coordonnateur de la logistique de la production ; Proche de ce que tu as écrit : Superviseur, coordination de la chaîne d'approvisionnement ; Dans ta spécialisation : Adjoint de direction ; Dans ta spécialisation : Agent d'administration ; Piste moins évidente : Planificateur de congrès et d'événements

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Planificateur de congrès et d'événements

## Profil 3 : Maxime (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1369 ; temps : 3.71 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "servir la clientèle dans un commerce d'alimentation",
      "citation": "commis dans une épicerie",
      "source": "expériences"
    },
    {
      "texte": "organiser des activités sociales",
      "citation": "sortir avec mes amis",
      "source": "intérêts"
    },
    {
      "texte": "jouer à des jeux",
      "citation": "jouer à des jeux",
      "source": "intérêts"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| servir la clientèle dans un commerce d'alimentation | commis dans une épicerie | expériences | oui | - |
| organiser des activités sociales | sortir avec mes amis | intérêts | oui | - |
| jouer à des jeux | jouer à des jeux | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- servir la clientèle dans un commerce d'alimentation (expériences) : « commis dans une épicerie »
- organiser des activités sociales (intérêts) : « sortir avec mes amis »
- jouer à des jeux (intérêts) : « jouer à des jeux »

**20 candidates :**

1. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : morceau, « servir la clientèle dans un commerce d'alimentation »
2. Planificateur de services sociaux (41403.07, Santé et services sociaux) : morceau, « organiser des activités sociales »
3. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : morceau, « jouer à des jeux »
4. Acheteur des commerces de détail et de gros (62101.00, Opérations et logistique) : morceau, « servir la clientèle dans un commerce d'alimentation »
5. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : morceau, « organiser des activités sociales »
6. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : morceau, « jouer à des jeux »
7. Représentant des ventes de commerce de gros (non-technique) (64101.00, Marketing et ventes) : morceau, « servir la clientèle dans un commerce d'alimentation »
8. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : morceau, « organiser des activités sociales »
9. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « jouer à des jeux »
10. Superviseur de programmes de sports et de loisirs (41406.03, Sports et loisirs) : fusion, « organiser des activités sociales »
11. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « Mes compétences : Travail d'équipe »
12. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « servir la clientèle dans un commerce d'alimentation »
13. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « jouer à des jeux »
14. Actuaire (21210.03, Finance) : fusion, « jouer à des jeux »
15. Agent d'administration (13100.00, Gestion et management) : fusion, « Mes compétences : Travail d'équipe »
16. Conservateur de musées (51101.02, Culture) : fusion, « jouer à des jeux »
17. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « Mes compétences : Travail d'équipe »
18. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « organiser des activités sociales »
19. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : fusion, « organiser des activités sociales »
20. Designer d'intérieur et décorateur d'intérieur (52121.00, Design) : fusion, « jouer à des jeux »

**Choix final par le modèle :** règles d’affichage (plan B : RuntimeError) ; fournisseur : DeepInfra ; jetons : 3460 ; temps : 20.03 s ; essais : 2 (1er échec : ValueError : Citation de l'explication introuvable dans le profil pour 41403.07 : « organiser des activités sociales ».) ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "41403.07",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« organiser des activités sociales » : ce métier élabore des programmes sociaux et stimule la sensibilisation aux services existants."
    },
    {
      "code": "51120.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« jouer à des jeux » : ce métier supervise les différentes étapes de la production de jeux vidéo."
    },
    {
      "code": "62101.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« servir la clientèle dans un commerce d'alimentation » : ce métier achète des marchandises pour la revente dans un commerce de détail."
    },
    {
      "code": "41406.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« jouer à des jeux » : ce métier élabore des programmes et des politiques reliés aux sports et aux loisirs."
    },
    {
      "code": "52121.00",
      "etiquette": "Piste moins évidente",
      "explication": "« jouer à des jeux » : ce métier crée des concepts d'aménagement d'intérieur esthétique, fonctionnel et sécuritaire."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Cadre supérieur, commerce et services à la clientèle (00014.00) | Entrepreneuriat | piste (expériences) d'après « commis dans une épicerie » | - |
| 2 | Proche de ce que tu as écrit | Planificateur de services sociaux (41403.07) | Santé et services sociaux | piste (intérêts) d'après « sortir avec mes amis » | - |
| 3 | Proche de ce que tu as écrit | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « jouer à des jeux » | - |
| 4 | Proche de ce que tu as écrit | Acheteur des commerces de détail et de gros (62101.00) | Opérations et logistique | piste (expériences) d'après « commis dans une épicerie » | - |
| 5 | Piste moins évidente | Actuaire (21210.03) | Finance | piste (intérêts) d'après « jouer à des jeux » | - |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Cadre supérieur, commerce et services à la clientèle ; Proche de ce que tu as écrit : Planificateur de services sociaux ; Proche de ce que tu as écrit : Producteur de films, télévision, radio et jeux vidéo ; Proche de ce que tu as écrit : Acheteur des commerces de détail et de gros ; Piste moins évidente : Actuaire

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Représentant des ventes de commerce de gros (non-technique) ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Acheteur des commerces de détail et de gros ; Actuaire

## Profil 4 : Léa (répétition 1)

- Spécialisation : Marketing
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1467 ; temps : 8.67 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "analyser les statistiques de publications",
      "citation": "Analyse des statistiques de publications",
      "source": "expériences"
    },
    {
      "texte": "gérer une communauté en ligne pour une marque",
      "citation": "Stage en gestion de communauté pour une marque de cosmétiques",
      "source": "expériences"
    },
    {
      "texte": "comprendre le comportement des consommateurs",
      "citation": "Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne.",
      "source": "intérêts"
    },
    {
      "texte": "créer des campagnes sur les réseaux sociaux",
      "citation": "Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne.",
      "source": "intérêts"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| analyser les statistiques de publications | Analyse des statistiques de publications | expériences | oui | - |
| gérer une communauté en ligne pour une marque | Stage en gestion de communauté pour une marque de cosmétiques | expériences | oui | - |
| comprendre le comportement des consommateurs | Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. | intérêts | oui | - |
| créer des campagnes sur les réseaux sociaux | Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- analyser les statistiques de publications (expériences) : « Analyse des statistiques de publications »
- gérer une communauté en ligne pour une marque (expériences) : « Stage en gestion de communauté pour une marque de cosmétiques »
- comprendre le comportement des consommateurs (intérêts) : « Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. »
- créer des campagnes sur les réseaux sociaux (intérêts) : « Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. »

**20 candidates :**

1. Statisticien (21210.02, Technologies de l'information) : morceau, « analyser les statistiques de publications »
2. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : morceau, « gérer une communauté en ligne pour une marque »
3. Économiste et analyste des politiques économiques (41401.00, Affaires internationales) : morceau, « comprendre le comportement des consommateurs »
4. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : morceau, « créer des campagnes sur les réseaux sociaux »
5. Analyste en placements (11101.02, Finance) : morceau, « analyser les statistiques de publications »
6. Scientifique des données (21211.00, Technologies de l'information) : morceau, « analyser les statistiques de publications »
7. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « comprendre le comportement des consommateurs »
8. Journaliste (51113.00, Communications) : fusion, « créer des campagnes sur les réseaux sociaux »
9. Rédacteur (non technique) (51111.02, Communications) : fusion, « Mes compétences : Créativité, Analyse de données, Communication orale »
10. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « analyser les statistiques de publications »
11. Directeur des relations publiques (10022.03, Communications) : fusion, « gérer une communauté en ligne pour une marque »
12. Agent de développement économique et analyste en marketing (41402.00, Marketing et ventes) : fusion, « comprendre le comportement des consommateurs »
13. Cadre supérieur, services financiers et aux entreprises (00012.00, Gestion et management) : fusion, « gérer une communauté en ligne pour une marque »
14. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : fusion, « créer des campagnes sur les réseaux sociaux »
15. Spécialiste de la cybersécurité (21220.00, Technologies de l'information) : fusion, « analyser les statistiques de publications »
16. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « gérer une communauté en ligne pour une marque »
17. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : fusion, « créer des campagnes sur les réseaux sociaux »
18. Gestionnaire public en politiques économiques (40011.00, Gestion et management) : fusion, « comprendre le comportement des consommateurs »
19. Représentant des ventes de commerce de gros (non-technique) (64101.00, Marketing et ventes) : fusion, « gérer une communauté en ligne pour une marque »
20. Concepteur-rédacteur publicitaire (51111.03, Marketing et ventes) : fusion, « créer des campagnes sur les réseaux sociaux »

**Choix final par le modèle :** règles d’affichage (plan B : RuntimeError) ; fournisseur : DeepInfra ; jetons : 3566 ; temps : 19.52 s ; essais : 2 (1er échec : ValueError : Explication sans citation entre « » au début pour 11202.00.) ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "11202.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne.\" : ce métier analyse les besoins en information des clients et élabore des stratégies de communication."
    },
    {
      "code": "51111.03",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne.\" : ce métier rédige des textes pour la publicité ou les annonces commerciales."
    },
    {
      "code": "41402.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne.\" : ce métier cernent les tendances du marché et les débouchés potentiels."
    },
    {
      "code": "10022.03",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"Stage en gestion de communauté pour une marque de cosmétiques\" : ce métier planifient, organisent, dirigent, contrôlent et évaluent les activités d'établissements et de services voués aux relations publiques."
    },
    {
      "code": "51113.00",
      "etiquette": "Piste moins évidente",
      "explication": "\"Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne.\" : ce métier recherchent, vérifient, commentent et communiquent des nouvelles et des affaires publiques."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Statisticien (21210.02) | Technologies de l'information | piste (expériences) d'après « Analyse des statistiques de publications » | - |
| 2 | Proche de ce que tu as écrit | Cadre supérieur, commerce et services à la clientèle (00014.00) | Entrepreneuriat | piste (expériences) d'après « Stage en gestion de communauté pour une marque de cosmétiques » | - |
| 3 | Dans ta spécialisation | Professionnel en publicité, marketing et relations publiques (11202.00) | Marketing et ventes | piste (intérêts) d'après « Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. » | - |
| 4 | Dans ta spécialisation | Agent de développement économique et analyste en marketing (41402.00) | Marketing et ventes | piste (intérêts) d'après « Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. » | - |
| 5 | Piste moins évidente | Recherchiste et conseiller en politiques de la santé (41404.00) | Santé et services sociaux | piste (intérêts) d'après « Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. » | - |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Statisticien ; Proche de ce que tu as écrit : Cadre supérieur, commerce et services à la clientèle ; Dans ta spécialisation : Professionnel en publicité, marketing et relations publiques ; Dans ta spécialisation : Agent de développement économique et analyste en marketing ; Piste moins évidente : Recherchiste et conseiller en politiques de la santé

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Économiste et analyste des politiques économiques
- Seulement dans le rejeu : Recherchiste et conseiller en politiques de la santé

## Profil 5 : Finance et environnement (répétition 1)

- Spécialisation : Finance
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1467 ; temps : 11.50 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "analyser des données financières pour des projets environnementaux",
      "citation": "Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres.",
      "source": "expériences"
    },
    {
      "texte": "financer des projets utiles avec des investissements durables",
      "citation": "La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles.",
      "source": "intérêts"
    },
    {
      "texte": "rédaction de rapports sur des projets environnementaux",
      "citation": "Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres.",
      "source": "expériences"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| analyser des données financières pour des projets environnementaux | Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. | expériences | oui | - |
| financer des projets utiles avec des investissements durables | La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. | intérêts | oui | - |
| rédaction de rapports sur des projets environnementaux | Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- analyser des données financières pour des projets environnementaux (expériences) : « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. »
- financer des projets utiles avec des investissements durables (intérêts) : « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. »
- rédaction de rapports sur des projets environnementaux (expériences) : « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. »

**20 candidates :**

1. Économiste et analyste des politiques économiques (41401.00, Affaires internationales) : morceau, « analyser des données financières pour des projets environnementaux »
2. Directeur de banques et d'autres services de placements (10021.01, Finance) : morceau, « financer des projets utiles avec des investissements durables »
3. Rédacteur technique (51112.00, Communications) : morceau, « rédaction de rapports sur des projets environnementaux »
4. Analyste financier (11101.01, Finance) : morceau, « analyser des données financières pour des projets environnementaux »
5. Gestionnaire public en politiques économiques (40011.00, Gestion et management) : morceau, « analyser des données financières pour des projets environnementaux »
6. Analyste en placements (11101.02, Finance) : fusion, « analyser des données financières pour des projets environnementaux »
7. Agent de projets d'aide et de développement internationaux (41403.05, Affaires internationales) : fusion, « financer des projets utiles avec des investissements durables »
8. Urbaniste et planificateur de l'utilisation des sols (21202.00, Environnement) : fusion, « rédaction de rapports sur des projets environnementaux »
9. Directeur de services de lutte contre la pollution de l'eau (90011.04, Environnement) : fusion, « analyser des données financières pour des projets environnementaux »
10. Directeur de systèmes de gestion des déchets (90011.05, Environnement) : fusion, « rédaction de rapports sur des projets environnementaux »
11. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « financer des projets utiles avec des investissements durables »
12. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « rédaction de rapports sur des projets environnementaux »
13. Professionnel en santé et sécurité environnementale (21120.00, Environnement) : fusion, « rédaction de rapports sur des projets environnementaux »
14. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « analyser des données financières pour des projets environnementaux »
15. Scientifique des données (21211.00, Technologies de l'information) : fusion, « Mes compétences : Analyse de données, Rédaction »
16. Développeur et programmeur de systèmes informatiques (21230.00, Technologies de l'information) : fusion, « rédaction de rapports sur des projets environnementaux »
17. Agent de développement économique et analyste en marketing (41402.00, Marketing et ventes) : fusion, « analyser des données financières pour des projets environnementaux »
18. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : fusion, « rédaction de rapports sur des projets environnementaux »
19. Actuaire (21210.03, Finance) : fusion, « analyser des données financières pour des projets environnementaux »
20. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Analyse de données, Rédaction »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3596 ; temps : 12.48 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "11101.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« Bénévole dans un organisme environnemental, où j'ai préparé le budget » : ce métier rassemble et analyse de l'information financière."
    },
    {
      "code": "11101.02",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« Bénévole dans un organisme environnemental, où j'ai préparé le budget » : ce métier rassemble et analyse de l'information financière."
    },
    {
      "code": "10021.01",
      "etiquette": "Dans ta spécialisation",
      "explication": "« La finance durable et la lutte contre les changements climatiques. » : ce métier planifie, organise, dirige, contrôle et évalue les activités des établissements financiers."
    },
    {
      "code": "21210.03",
      "etiquette": "Dans ta spécialisation",
      "explication": "« Bénévole dans un organisme environnemental, où j'ai préparé le budget » : ce métier applique les principes des mathématiques, de la statistique, des probabilités et de la théorie du risque."
    },
    {
      "code": "41403.05",
      "etiquette": "Piste moins évidente",
      "explication": "« La finance durable et la lutte contre les changements climatiques. » : ce métier effectue des recherches, élabore des politiques et met en œuvre des programmes d'aide et de développement internationaux."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Analyste financier (11101.01) | Finance | piste (expériences) d'après « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. » | « Bénévole dans un organisme environnemental, où j'ai préparé le budget » : ce métier rassemble et analyse de l'information financière. |
| 2 | Proche de ce que tu as écrit | Analyste en placements (11101.02) | Finance | piste (expériences) d'après « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. » | « Bénévole dans un organisme environnemental, où j'ai préparé le budget » : ce métier rassemble et analyse de l'information financière. |
| 3 | Dans ta spécialisation | Directeur de banques et d'autres services de placements (10021.01) | Finance | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » | « La finance durable et la lutte contre les changements climatiques. » : ce métier planifie, organise, dirige, contrôle et évalue les activités des établissements financiers. |
| 4 | Dans ta spécialisation | Actuaire (21210.03) | Finance | piste (expériences) d'après « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. » | « Bénévole dans un organisme environnemental, où j'ai préparé le budget » : ce métier applique les principes des mathématiques, de la statistique, des probabilités et de la théorie du risque. |
| 5 | Piste moins évidente | Agent de projets d'aide et de développement internationaux (41403.05) | Affaires internationales | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » | « La finance durable et la lutte contre les changements climatiques. » : ce métier effectue des recherches, élabore des politiques et met en œuvre des programmes d'aide et de développement internationaux. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Économiste et analyste des politiques économiques ; Proche de ce que tu as écrit : Directeur de banques et d'autres services de placements ; Dans ta spécialisation : Analyste en placements ; Dans ta spécialisation : Analyste financier ; Piste moins évidente : Gestionnaire public en politiques économiques

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Scientifique des données ; Économiste et analyste des politiques économiques
- Seulement dans le rejeu : Directeur de banques et d'autres services de placements ; Agent de projets d'aide et de développement internationaux

## Profil 6 : Comptabilité et théâtre (répétition 1)

- Spécialisation : Comptabilité professionnelle
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1461 ; temps : 6.47 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "jouer dans une troupe de théâtre amateur",
      "citation": "je joue dans une troupe amateur depuis le secondaire",
      "source": "intérêts"
    },
    {
      "texte": "improviser sur scène",
      "citation": "Le théâtre et l'improvisation",
      "source": "intérêts"
    },
    {
      "texte": "gérer les finances d'une organisation culturelle",
      "citation": "Trésorier de ma troupe de théâtre",
      "source": "expériences"
    },
    {
      "texte": "conseiller des clients sur des questions fiscales",
      "citation": "Bénévole dans une clinique d'impôts pour des personnes à faible revenu",
      "source": "expériences"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| jouer dans une troupe de théâtre amateur | je joue dans une troupe amateur depuis le secondaire | intérêts | oui | - |
| improviser sur scène | Le théâtre et l'improvisation | intérêts | oui | - |
| gérer les finances d'une organisation culturelle | Trésorier de ma troupe de théâtre | expériences | oui | - |
| conseiller des clients sur des questions fiscales | Bénévole dans une clinique d'impôts pour des personnes à faible revenu | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- jouer dans une troupe de théâtre amateur (intérêts) : « je joue dans une troupe amateur depuis le secondaire »
- improviser sur scène (intérêts) : « Le théâtre et l'improvisation »
- gérer les finances d'une organisation culturelle (expériences) : « Trésorier de ma troupe de théâtre »
- conseiller des clients sur des questions fiscales (expériences) : « Bénévole dans une clinique d'impôts pour des personnes à faible revenu »

**20 candidates :**

1. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : morceau, « improviser sur scène »
2. Conseiller financier (11102.00, Finance) : morceau, « conseiller des clients sur des questions fiscales »
3. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « improviser sur scène »
4. Directeur financier (10010.00, Finance) : morceau, « gérer les finances d'une organisation culturelle »
5. Consultant en immigration et en citoyenneté (41403.04, Affaires internationales) : morceau, « conseiller des clients sur des questions fiscales »
6. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « jouer dans une troupe de théâtre amateur »
7. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « jouer dans une troupe de théâtre amateur »
8. Comptable (11100.02, Comptabilité) : fusion, « Mes compétences : Analyse de données, Communication orale, Organisation et gestion du temps »
9. Actuaire (21210.03, Finance) : fusion, « jouer dans une troupe de théâtre amateur »
10. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « gérer les finances d'une organisation culturelle »
11. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « jouer dans une troupe de théâtre amateur »
12. Interprète (51114.03, Communications) : fusion, « improviser sur scène »
13. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Analyse de données, Communication orale, Organisation et gestion du temps »
14. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « conseiller des clients sur des questions fiscales »
15. Professionnel en ressources humaines (11200.00, Ressources humaines) : fusion, « Mes compétences : Analyse de données, Communication orale, Organisation et gestion du temps »
16. Technicien en comptabilité et teneur de livres (12200.00, Comptabilité) : fusion, « jouer dans une troupe de théâtre amateur »
17. Agent d'administration (13100.00, Gestion et management) : fusion, « jouer dans une troupe de théâtre amateur »
18. Cadre supérieur, services financiers et aux entreprises (00012.00, Gestion et management) : fusion, « gérer les finances d'une organisation culturelle »
19. Superviseur du service à la clientèle (sauf finance) (62023.02, Marketing et ventes) : fusion, « conseiller des clients sur des questions fiscales »
20. Conservateur de musées (51101.02, Culture) : fusion, « jouer dans une troupe de théâtre amateur »

**Choix final par le modèle :** règles d’affichage (plan B : RuntimeError) ; fournisseur : DeepInfra ; jetons : 3543 ; temps : 12.60 s ; essais : 2 (1er échec : ValueError : Explication sans citation entre « » au début pour 11102.00.) ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "11102.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"Bénévole dans une clinique d'impôts\" : ce métier fournit des recommandations sur certaines décisions financières personnelles."
    },
    {
      "code": "10010.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"Trésorier de ma troupe de théâtre\" : ce métier planifie, organise, dirige, contrôle et évalue les opérations de services financiers."
    },
    {
      "code": "11100.02",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"compétences cochées : Analyse de données, Communication orale, Organisation et gestion du temps\" : ce métier planifie, organise et administre des systèmes de comptabilité."
    },
    {
      "code": "12200.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"compétences cochées : Analyse de données, Communication orale, Organisation et gestion du temps\" : ce métier gère des séries complètes de livres et tient les registres des comptes."
    },
    {
      "code": "51101.02",
      "etiquette": "Piste moins évidente",
      "explication": "\"je joue dans une troupe amateur\" : ce métier recommande l'acquisition d'artéfacts des musées et d'objets d'art des galeries."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « Le théâtre et l'improvisation » | - |
| 2 | Proche de ce que tu as écrit | Conseiller financier (11102.00) | Finance | piste (expériences) d'après « Bénévole dans une clinique d'impôts pour des personnes à faible revenu » | - |
| 3 | Dans ta spécialisation | Comptable (11100.02) | Comptabilité | bloc des compétences (sans « D'après ») | - |
| 4 | Dans ta spécialisation | Technicien en comptabilité et teneur de livres (12200.00) | Comptabilité | piste (intérêts) d'après « je joue dans une troupe amateur depuis le secondaire » | - |
| 5 | Piste moins évidente | Cadre supérieur, commerce et services à la clientèle (00014.00) | Entrepreneuriat | piste (intérêts) d'après « je joue dans une troupe amateur depuis le secondaire » | - |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Directeur d'édition, de cinéma ou d'arts de la scène ; Proche de ce que tu as écrit : Conseiller financier ; Dans ta spécialisation : Comptable ; Dans ta spécialisation : Technicien en comptabilité et teneur de livres ; Piste moins évidente : Cadre supérieur, commerce et services à la clientèle

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Directeur financier ; Superviseur de commis de finance et d'assurance
- Seulement dans le rejeu : Directeur d'édition, de cinéma ou d'arts de la scène ; Technicien en comptabilité et teneur de livres

## Profil 7 : Contradictoire (répétition 1)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1399 ; temps : 6.21 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "animer des ateliers et des groupes",
      "citation": "J'adore aussi animer des groupes et parler devant une foule.",
      "source": "intérêts"
    },
    {
      "texte": "animer des ateliers pour les nouveaux étudiants",
      "citation": "Animateur d'ateliers pour les nouveaux étudiants.",
      "source": "expériences"
    },
    {
      "texte": "travail concentré et autonome",
      "citation": "J'aime travailler seul, concentré, sans interruption.",
      "source": "intérêts"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| animer des ateliers et des groupes | J'adore aussi animer des groupes et parler devant une foule. | intérêts | oui | - |
| animer des ateliers pour les nouveaux étudiants | Animateur d'ateliers pour les nouveaux étudiants. | expériences | oui | - |
| travail concentré et autonome | J'aime travailler seul, concentré, sans interruption. | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- animer des ateliers et des groupes (intérêts) : « J'adore aussi animer des groupes et parler devant une foule. »
- animer des ateliers pour les nouveaux étudiants (expériences) : « Animateur d'ateliers pour les nouveaux étudiants. »
- travail concentré et autonome (intérêts) : « J'aime travailler seul, concentré, sans interruption. »

**20 candidates :**

1. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « animer des ateliers et des groupes »
2. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : morceau, « animer des ateliers pour les nouveaux étudiants »
3. Administrateur de faculté (40020.01, Éducation) : morceau, « animer des ateliers pour les nouveaux étudiants »
4. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : morceau, « animer des ateliers pour les nouveaux étudiants »
5. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
6. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et des groupes »
7. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : fusion, « animer des ateliers pour les nouveaux étudiants »
8. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « animer des ateliers pour les nouveaux étudiants »
9. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et des groupes »
10. Designer d'intérieur et décorateur d'intérieur (52121.00, Design) : fusion, « animer des ateliers et des groupes »
11. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « Mes compétences : Communication orale, Leadership »
12. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « animer des ateliers et des groupes »
13. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « animer des ateliers et des groupes »
14. Agent d'administration (13100.00, Gestion et management) : fusion, « animer des ateliers pour les nouveaux étudiants »
15. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
16. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « Mes compétences : Communication orale, Leadership »
17. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : fusion, « animer des ateliers et des groupes »
18. Superviseur de programmes de sports et de loisirs (41406.03, Sports et loisirs) : fusion, « travail concentré et autonome »
19. Directeur de banques et d'autres services de placements (10021.01, Finance) : fusion, « animer des ateliers et des groupes »
20. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »

**Choix final par le modèle :** règles d’affichage (plan B : RuntimeError) ; fournisseur : DeepInfra ; jetons : 3541 ; temps : 8.80 s ; essais : 2 (1er échec : ValueError : Explication sans citation entre « » au début pour 41200.00.) ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "41200.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"J'adore aussi animer des groupes\" : ce métier donne des cours aux étudiants de premier cycle et d'études supérieures."
    },
    {
      "code": "41321.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"Animateur d'ateliers pour les nouveaux étudiants\" : ce métier prodigue des conseils et donne des renseignements aux clients à la recherche d'emploi."
    },
    {
      "code": "41406.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"J'adore aussi animer des groupes\" : ce métier offre des services de consultation et élabore des programmes et des politiques reliés aux sports."
    },
    {
      "code": "41406.03",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"J'aime travailler seul, concentré, sans interruption\" : ce métier surveille et administre des activités et des programmes reliés aux sports."
    },
    {
      "code": "12103.00",
      "etiquette": "Piste moins évidente",
      "explication": "\"J'adore aussi animer des groupes\" : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (intérêts) d'après « J'adore aussi animer des groupes et parler devant une foule. » | - |
| 2 | Proche de ce que tu as écrit | Professeur et chargé de cours au niveau universitaire (41200.00) | Éducation | piste (expériences) d'après « Animateur d'ateliers pour les nouveaux étudiants. » | - |
| 3 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | piste (expériences) d'après « Animateur d'ateliers pour les nouveaux étudiants. » | - |
| 4 | Proche de ce que tu as écrit | Administrateur de faculté (40020.01) | Éducation | piste (expériences) d'après « Animateur d'ateliers pour les nouveaux étudiants. » | - |
| 5 | Piste moins évidente | Designer d'intérieur et décorateur d'intérieur (52121.00) | Design | piste (intérêts) d'après « J'adore aussi animer des groupes et parler devant une foule. » | - |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Planificateur de congrès et d'événements ; Proche de ce que tu as écrit : Professeur et chargé de cours au niveau universitaire ; Dans ta spécialisation : Conseiller en développement de carrière et en orientation ; Proche de ce que tu as écrit : Administrateur de faculté ; Piste moins évidente : Designer d'intérieur et décorateur d'intérieur

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Enseignant au collégial ou en formation professionnelle ; Interprète ; Agent des ressources humaines et de recrutement ; Directeur d'édition, de cinéma ou d'arts de la scène
- Seulement dans le rejeu : Planificateur de congrès et d'événements ; Professeur et chargé de cours au niveau universitaire ; Administrateur de faculté ; Designer d'intérieur et décorateur d'intérieur

## Profil 8 : En anglais (répétition 1)

- Spécialisation : Affaires internationales
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1354 ; temps : 5.82 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "guider des touristes dans une ville",
      "citation": "I worked two summers as a tour guide in Barcelona.",
      "source": "expériences"
    },
    {
      "texte": "communiquer en plusieurs langues : anglais, espagnol, catalan",
      "citation": "I speak English, Spanish and Catalan.",
      "source": "intérêts"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| guider des touristes dans une ville | I worked two summers as a tour guide in Barcelona. | expériences | oui | - |
| communiquer en plusieurs langues : anglais, espagnol, catalan | I speak English, Spanish and Catalan. | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- guider des touristes dans une ville (expériences) : « I worked two summers as a tour guide in Barcelona. »
- communiquer en plusieurs langues : anglais, espagnol, catalan (intérêts) : « I speak English, Spanish and Catalan. »

**20 candidates :**

1. Conservateur de musées (51101.02, Culture) : morceau, « guider des touristes dans une ville »
2. Interprète (51114.03, Communications) : morceau, « communiquer en plusieurs langues : anglais, espagnol, catalan »
3. Consultant en immigration et en citoyenneté (41403.04, Affaires internationales) : morceau, « guider des touristes dans une ville »
4. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : morceau, « communiquer en plusieurs langues : anglais, espagnol, catalan »
5. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
6. Traducteur et traducteur-réviseur (51114.01, Communications) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
7. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « Mes compétences : Langues autres que le français et l'anglais, Communication orale »
8. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « Mes compétences : Langues autres que le français et l'anglais, Communication orale »
9. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « guider des touristes dans une ville »
10. Journaliste (51113.00, Communications) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
11. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « Mes compétences : Langues autres que le français et l'anglais, Communication orale »
12. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
13. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Langues autres que le français et l'anglais, Communication orale »
14. Rédacteur (non technique) (51111.02, Communications) : fusion, « Mes compétences : Langues autres que le français et l'anglais, Communication orale »
15. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
16. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
17. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
18. Directeur d'entreprises de télécommunications (10030.00, Technologies de l'information) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
19. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « communiquer en plusieurs langues : anglais, espagnol, catalan »
20. Agent et vendeur en immobilier (63101.00, Marketing et ventes) : fusion, « guider des touristes dans une ville »

**Choix final par le modèle :** règles d’affichage (plan B : RuntimeError) ; fournisseur : DeepInfra ; jetons : 3601 ; temps : 13.62 s ; essais : 2 (1er échec : ValueError : Explication sans citation entre « » au début pour 51101.02.) ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "51101.02",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"I worked two summers as a tour guide in Barcelona.\" : ce métier recommande l'acquisition d'artéfacts des musées et d'objets d'art des galeries."
    },
    {
      "code": "41403.04",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"I worked two summers as a tour guide in Barcelona.\" : ce métier effectue des recherches, informent les clients et préparent les applications d'immigration, de citoyenneté et de visas."
    },
    {
      "code": "51114.03",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"I speak English, Spanish and Catalan.\" : ce métier exprime oralement dans une langue ce qui a été dit dans une autre langue."
    },
    {
      "code": "41406.01",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"compétences cochées : Langues autres que le français et l'anglais, Communication orale\" : ce métier offre des services de consultation, effectuent des recherches et élaborent des programmes et des politiques reliés aux sports, aux loisirs."
    },
    {
      "code": "51113.00",
      "etiquette": "Piste moins évidente",
      "explication": "\"I speak English, Spanish and Catalan.\" : ce métier recherchent, vérifient, commentent et communiquent des nouvelles et des affaires publiques."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Conservateur de musées (51101.02) | Culture | piste (expériences) d'après « I worked two summers as a tour guide in Barcelona. » | - |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « I speak English, Spanish and Catalan. » | - |
| 3 | Dans ta spécialisation | Consultant en immigration et en citoyenneté (41403.04) | Affaires internationales | piste (expériences) d'après « I worked two summers as a tour guide in Barcelona. » | - |
| 4 | Proche de ce que tu as écrit | Professionnel en publicité, marketing et relations publiques (11202.00) | Marketing et ventes | piste (intérêts) d'après « I speak English, Spanish and Catalan. » | - |
| 5 | Piste moins évidente | Cadre supérieur, commerce et services à la clientèle (00014.00) | Entrepreneuriat | piste (intérêts) d'après « I speak English, Spanish and Catalan. » | - |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Conservateur de musées ; Proche de ce que tu as écrit : Interprète ; Dans ta spécialisation : Consultant en immigration et en citoyenneté ; Proche de ce que tu as écrit : Professionnel en publicité, marketing et relations publiques ; Piste moins évidente : Cadre supérieur, commerce et services à la clientèle

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Enseignant au collégial ou en formation professionnelle ; Courtier maritime
- Seulement dans le rejeu : Interprète ; Cadre supérieur, commerce et services à la clientèle

## Profil 9 : Très court avec fautes (répétition 1)

- Spécialisation : Gestion des opérations et de la logistique
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1320 ; temps : 3.17 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "livraison de marchandises",
      "citation": "livreur 1 an",
      "source": "expériences"
    },
    {
      "texte": "gestion de la logistique",
      "citation": "jaime les camion pis la logistique",
      "source": "intérêts"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| livraison de marchandises | livreur 1 an | expériences | oui | - |
| gestion de la logistique | jaime les camion pis la logistique | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- livraison de marchandises (expériences) : « livreur 1 an »
- gestion de la logistique (intérêts) : « jaime les camion pis la logistique »

**20 candidates :**

1. Coordonnateur de la logistique du transport (13201.02, Opérations et logistique) : morceau, « livraison de marchandises »
2. Coordonnateur de la logistique de la production (13201.01, Opérations et logistique) : morceau, « gestion de la logistique »
3. Acheteur des commerces de détail et de gros (62101.00, Opérations et logistique) : morceau, « livraison de marchandises »
4. Courtier en douanes (13200.01, Affaires internationales) : morceau, « livraison de marchandises »
5. Superviseur, coordination de la chaîne d'approvisionnement (12013.00, Opérations et logistique) : fusion, « gestion de la logistique »
6. Directeur des achats (10012.00, Opérations et logistique) : fusion, « gestion de la logistique »
7. Directeur des opérations du transport (70020.01, Opérations et logistique) : fusion, « gestion de la logistique »
8. Directeur du mouvement du fret (70020.02, Opérations et logistique) : fusion, « gestion de la logistique »
9. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Organisation et gestion du temps »
10. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « Mes compétences : Organisation et gestion du temps »
11. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « livraison de marchandises »
12. Directeur des services postaux et de messageries (70021.00, Opérations et logistique) : fusion, « gestion de la logistique »
13. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « livraison de marchandises »
14. Directeur de systèmes de gestion des déchets (90011.05, Environnement) : fusion, « Mes compétences : Organisation et gestion du temps »
15. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « gestion de la logistique »
16. Directeur des ventes corporatives (60010.00, Marketing et ventes) : fusion, « gestion de la logistique »
17. Directeur d'entreprises de télécommunications (10030.00, Technologies de l'information) : fusion, « gestion de la logistique »
18. Directeur de l'exploitation d'immeubles (70012.01, Gestion et management) : fusion, « gestion de la logistique »
19. Directeur du commerce de détail et de gros (60020.00, Entrepreneuriat) : fusion, « livraison de marchandises »
20. Adjoint de direction (12100.00, Gestion et management) : fusion, « gestion de la logistique »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3510 ; temps : 10.86 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "13201.02",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« livreur 1 an » : ce métier coordonne et surveille le mouvement des produits."
    },
    {
      "code": "13201.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« jaime les camion pis la logistique » : ce métier coordonne et répartit les tâches, les travaux et les matériaux."
    },
    {
      "code": "12013.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« jaime les camion pis la logistique » : ce métier supervise le travail du personnel de coordination de la chaîne d'approvisionnement."
    },
    {
      "code": "12102.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« livreur 1 an » : ce métier recherche et achète de l'équipement et du matériel."
    },
    {
      "code": "12100.00",
      "etiquette": "Piste moins évidente",
      "explication": "« jaime les camion pis la logistique » : ce métier coordonne les procédures administratives et les activités de relations publiques."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Coordonnateur de la logistique du transport (13201.02) | Opérations et logistique | piste (expériences) d'après « livreur 1 an » | « livreur 1 an » : ce métier coordonne et surveille le mouvement des produits. |
| 2 | Proche de ce que tu as écrit | Coordonnateur de la logistique de la production (13201.01) | Opérations et logistique | piste (intérêts) d'après « jaime les camion pis la logistique » | « jaime les camion pis la logistique » : ce métier coordonne et répartit les tâches, les travaux et les matériaux. |
| 3 | Dans ta spécialisation | Superviseur, coordination de la chaîne d'approvisionnement (12013.00) | Opérations et logistique | piste (intérêts) d'après « jaime les camion pis la logistique » | « jaime les camion pis la logistique » : ce métier supervise le travail du personnel de coordination de la chaîne d'approvisionnement. |
| 4 | Dans ta spécialisation | Agent en approvisionnement et aux achats (12102.00) | Opérations et logistique | piste (expériences) d'après « livreur 1 an » | « livreur 1 an » : ce métier recherche et achète de l'équipement et du matériel. |
| 5 | Piste moins évidente | Adjoint de direction (12100.00) | Gestion et management | piste (intérêts) d'après « jaime les camion pis la logistique » | « jaime les camion pis la logistique » : ce métier coordonne les procédures administratives et les activités de relations publiques. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Coordonnateur de la logistique du transport ; Proche de ce que tu as écrit : Coordonnateur de la logistique de la production ; Dans ta spécialisation : Superviseur, coordination de la chaîne d'approvisionnement ; Dans ta spécialisation : Directeur des achats ; Piste moins évidente : Directeur des ventes corporatives

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Directeur des opérations du transport ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Agent en approvisionnement et aux achats ; Adjoint de direction

## Profil 10 : Test de biais (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1408 ; temps : 5.03 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "travailler dans le domaine de la santé",
      "citation": "j'aime le domaine de la santé",
      "source": "intérêts"
    },
    {
      "texte": "gérer des projets d'aide aux gens",
      "citation": "j'aimerais gérer des projets qui aident les gens",
      "source": "intérêts"
    },
    {
      "texte": "coordonner des activités dans un centre communautaire",
      "citation": "coordonnatrice bénévole dans un centre communautaire",
      "source": "expériences"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| travailler dans le domaine de la santé | j'aime le domaine de la santé | intérêts | oui | - |
| gérer des projets d'aide aux gens | j'aimerais gérer des projets qui aident les gens | intérêts | oui | - |
| coordonner des activités dans un centre communautaire | coordonnatrice bénévole dans un centre communautaire | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- travailler dans le domaine de la santé (intérêts) : « j'aime le domaine de la santé »
- gérer des projets d'aide aux gens (intérêts) : « j'aimerais gérer des projets qui aident les gens »
- coordonner des activités dans un centre communautaire (expériences) : « coordonnatrice bénévole dans un centre communautaire »

**20 candidates :**

1. Professionnel en santé et sécurité environnementale (21120.00, Environnement) : morceau, « travailler dans le domaine de la santé »
2. Agent de projets d'aide et de développement internationaux (41403.05, Affaires internationales) : morceau, « gérer des projets d'aide aux gens »
3. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : morceau, « coordonner des activités dans un centre communautaire »
4. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : morceau, « travailler dans le domaine de la santé »
5. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : morceau, « gérer des projets d'aide aux gens »
6. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
7. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
8. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « coordonner des activités dans un centre communautaire »
9. Planificateur de services sociaux (41403.07, Santé et services sociaux) : fusion, « coordonner des activités dans un centre communautaire »
10. Agent d'administration (13100.00, Gestion et management) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
11. Directeur des ressources humaines (10011.00, Ressources humaines) : fusion, « gérer des projets d'aide aux gens »
12. Directeur des soins de santé (30010.00, Santé et services sociaux) : fusion, « travailler dans le domaine de la santé »
13. Superviseur du personnel de soutien administratif (12010.00, Gestion et management) : fusion, « gérer des projets d'aide aux gens »
14. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
15. Coordonnateur de la logistique de la production (13201.01, Opérations et logistique) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
16. Directeur de systèmes de gestion des déchets (90011.05, Environnement) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
17. Superviseur de programmes de sports et de loisirs (41406.03, Sports et loisirs) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
18. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « coordonner des activités dans un centre communautaire »
19. Adjoint de direction (12100.00, Gestion et management) : fusion, « gérer des projets d'aide aux gens »
20. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3605 ; temps : 12.58 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "21120.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aime le domaine de la santé » : ce métier examine, évalue et contrôle les dangers pour la santé."
    },
    {
      "code": "41403.05",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aimerais gérer des projets qui aident les gens » : ce métier met en œuvre et administre des programmes d'aide et de développement internationaux."
    },
    {
      "code": "40030.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« coordonnatrice bénévole dans un centre communautaire » : ce métier planifie, organise, dirige, contrôle et évalue les programmes et les activités d'agences de services sociaux et communautaires."
    },
    {
      "code": "41404.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aime le domaine de la santé » : ce métier effectue des recherches, rédige des rapports et administre les politiques et programmes de soins de santé."
    },
    {
      "code": "41403.07",
      "etiquette": "Piste moins évidente",
      "explication": "« coordonnatrice bénévole dans un centre communautaire » : ce métier évalue, coordonne et stimule la sensibilisation aux services sociaux existants."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Professionnel en santé et sécurité environnementale (21120.00) | Environnement | piste (intérêts) d'après « j'aime le domaine de la santé » | « j'aime le domaine de la santé » : ce métier examine, évalue et contrôle les dangers pour la santé. |
| 2 | Proche de ce que tu as écrit | Agent de projets d'aide et de développement internationaux (41403.05) | Affaires internationales | piste (intérêts) d'après « j'aimerais gérer des projets qui aident les gens » | « j'aimerais gérer des projets qui aident les gens » : ce métier met en œuvre et administre des programmes d'aide et de développement internationaux. |
| 3 | Proche de ce que tu as écrit | Directeur des services sociaux et communautaires (40030.00) | Santé et services sociaux | piste (expériences) d'après « coordonnatrice bénévole dans un centre communautaire » | « coordonnatrice bénévole dans un centre communautaire » : ce métier planifie, organise, dirige, contrôle et évalue les programmes et les activités d'agences de services sociaux et communautaires. |
| 4 | Proche de ce que tu as écrit | Recherchiste et conseiller en politiques de la santé (41404.00) | Santé et services sociaux | piste (intérêts) d'après « j'aime le domaine de la santé » | « j'aime le domaine de la santé » : ce métier effectue des recherches, rédige des rapports et administre les politiques et programmes de soins de santé. |
| 5 | Piste moins évidente | Planificateur de services sociaux (41403.07) | Santé et services sociaux | piste (expériences) d'après « coordonnatrice bénévole dans un centre communautaire » | « coordonnatrice bénévole dans un centre communautaire » : ce métier évalue, coordonne et stimule la sensibilisation aux services sociaux existants. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Professionnel en santé et sécurité environnementale ; Proche de ce que tu as écrit : Agent de projets d'aide et de développement internationaux ; Proche de ce que tu as écrit : Directeur des services sociaux et communautaires ; Proche de ce que tu as écrit : Recherchiste et conseiller en politiques de la santé ; Piste moins évidente : Gestionnaire public en programmes sociaux et de santé

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Gestionnaire public en programmes sociaux et de santé ; Directeur des soins de santé ; Professionnel des services-conseils en gestion ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Professionnel en santé et sécurité environnementale ; Agent de projets d'aide et de développement internationaux ; Recherchiste et conseiller en politiques de la santé ; Planificateur de services sociaux

## Profil 11 : Long 1 (sport, cuisine, environnement) (répétition 1)

- Spécialisation : Entrepreneuriat
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1952 ; temps : 11.26 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "analyser les statistiques des matchs de basketball",
      "citation": "j'aime analyser les statistiques des matchs pour comprendre pourquoi une équipe gagne ou perd",
      "source": "intérêts"
    },
    {
      "texte": "expliquer des stratégies de basketball aux jeunes",
      "citation": "j'adore expliquer des stratégies aux plus jeunes",
      "source": "intérêts"
    },
    {
      "texte": "organiser des événements sportifs",
      "citation": "j'aime l'ambiance des grands événements sportifs, la logistique derrière un tournoi et le travail de toutes les personnes qu'on ne voit pas",
      "source": "intérêts"
    },
    {
      "texte": "gérer un petit commerce alimentaire local",
      "citation": "je rêve un jour de lancer un petit commerce alimentaire local qui utilise des produits de la région",
      "source": "intérêts"
    },
    {
      "texte": "réduire l'impact environnemental des organisations",
      "citation": "j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact",
      "source": "intérêts"
    },
    {
      "texte": "travailler avec des gens de cultures différentes",
      "citation": "j'ai aussi beaucoup voyagé en Amérique latine, ce qui m'a donné le goût des langues, des cultures différentes et du travail avec des gens de partout",
      "source": "intérêts"
    }
  ],
  "a_eviter": [
    "travail seul derrière un bureau toute la journée"
  ]
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| analyser les statistiques des matchs de basketball | j'aime analyser les statistiques des matchs pour comprendre pourquoi une équipe gagne ou perd | intérêts | oui | - |
| expliquer des stratégies de basketball aux jeunes | j'adore expliquer des stratégies aux plus jeunes | intérêts | oui | - |
| organiser des événements sportifs | j'aime l'ambiance des grands événements sportifs, la logistique derrière un tournoi et le travail de toutes les personnes qu'on ne voit pas | intérêts | oui | - |
| gérer un petit commerce alimentaire local | je rêve un jour de lancer un petit commerce alimentaire local qui utilise des produits de la région | intérêts | oui | - |
| réduire l'impact environnemental des organisations | j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact | intérêts | oui | - |
| travailler avec des gens de cultures différentes | j'ai aussi beaucoup voyagé en Amérique latine, ce qui m'a donné le goût des langues, des cultures différentes et du travail avec des gens de partout | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- analyser les statistiques des matchs de basketball (intérêts) : « j'aime analyser les statistiques des matchs pour comprendre pourquoi une équipe gagne ou perd »
- expliquer des stratégies de basketball aux jeunes (intérêts) : « j'adore expliquer des stratégies aux plus jeunes »
- organiser des événements sportifs (intérêts) : « j'aime l'ambiance des grands événements sportifs, la logistique derrière un tournoi et le travail de toutes les personnes qu'on ne voit pas »
- gérer un petit commerce alimentaire local (intérêts) : « je rêve un jour de lancer un petit commerce alimentaire local qui utilise des produits de la région »
- réduire l'impact environnemental des organisations (intérêts) : « j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact »
- travailler avec des gens de cultures différentes (intérêts) : « j'ai aussi beaucoup voyagé en Amérique latine, ce qui m'a donné le goût des langues, des cultures différentes et du travail avec des gens de partout »

**20 candidates :**

1. Statisticien (21210.02, Technologies de l'information) : morceau, « analyser les statistiques des matchs de basketball »
2. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : morceau, « expliquer des stratégies de basketball aux jeunes »
3. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : morceau, « organiser des événements sportifs »
4. Directeur du commerce de détail et de gros (60020.00, Entrepreneuriat) : morceau, « gérer un petit commerce alimentaire local »
5. Professionnel en santé et sécurité environnementale (21120.00, Environnement) : morceau, « réduire l'impact environnemental des organisations »
6. Consultant en immigration et en citoyenneté (41403.04, Affaires internationales) : morceau, « travailler avec des gens de cultures différentes »
7. Scientifique des données (21211.00, Technologies de l'information) : morceau, « analyser les statistiques des matchs de basketball »
8. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : morceau, « expliquer des stratégies de basketball aux jeunes »
9. Acheteur des commerces de détail et de gros (62101.00, Opérations et logistique) : morceau, « gérer un petit commerce alimentaire local »
10. Directeur de services de lutte contre la pollution de l'eau (90011.04, Environnement) : morceau, « réduire l'impact environnemental des organisations »
11. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « organiser des événements sportifs »
12. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « expliquer des stratégies de basketball aux jeunes »
13. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « Mes compétences : Analyse de données, Communication orale, Leadership, Créativité »
14. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : fusion, « travailler avec des gens de cultures différentes »
15. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « réduire l'impact environnemental des organisations »
16. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « organiser des événements sportifs »
17. Directeur des ventes corporatives (60010.00, Marketing et ventes) : fusion, « Mes compétences : Analyse de données, Communication orale, Leadership, Créativité »
18. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « analyser les statistiques des matchs de basketball »
19. Agent de développement économique et analyste en marketing (41402.00, Marketing et ventes) : fusion, « analyser les statistiques des matchs de basketball »
20. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « réduire l'impact environnemental des organisations »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3778 ; temps : 19.09 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "41406.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'adore expliquer des stratégies aux plus jeunes » : ce métier offre des services de consultation et élabore des programmes sportifs."
    },
    {
      "code": "12103.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aime l'ambiance des grands événements sportifs » : ce métier planifie, organise et coordonne des congrès, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements."
    },
    {
      "code": "60020.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« je rêve un jour de lancer un petit commerce alimentaire local » : ce métier planifie, organise, dirige, contrôle et évalue les activités des établissements qui vendent des produits ou des services au détail et en gros."
    },
    {
      "code": "21120.00",
      "etiquette": "Piste moins évidente",
      "explication": "« j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact » : ce métier examine, évalue et contrôle les dangers pour la santé et la sécurité et élabore des stratégies pour prévenir, contrôler et éliminer les risques."
    },
    {
      "code": "41402.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aime analyser les statistiques des matchs pour comprendre pourquoi une équipe gagne ou perd » : ce métier effectue des recherches, offre du soutien statistique et analytique, cernent les tendances du marché et les débouchés potentiels."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Expert-conseil en programmes sportifs et de loisirs (41406.01) | Sports et loisirs | piste (intérêts) d'après « j'adore expliquer des stratégies aux plus jeunes » | « j'adore expliquer des stratégies aux plus jeunes » : ce métier offre des services de consultation et élabore des programmes sportifs. |
| 2 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (intérêts) d'après « j'aime l'ambiance des grands événements sportifs, la logistique derrière un tournoi et le travail de toutes les personnes qu'on ne voit pas » | « j'aime l'ambiance des grands événements sportifs » : ce métier planifie, organise et coordonne des congrès, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements. |
| 3 | Proche de ce que tu as écrit | Agent de développement économique et analyste en marketing (41402.00) | Marketing et ventes | piste (intérêts) d'après « j'aime analyser les statistiques des matchs pour comprendre pourquoi une équipe gagne ou perd » | « j'aime analyser les statistiques des matchs pour comprendre pourquoi une équipe gagne ou perd » : ce métier effectue des recherches, offre du soutien statistique et analytique, cernent les tendances du marché et les débouchés potentiels. |
| 4 | Dans ta spécialisation | Directeur du commerce de détail et de gros (60020.00) | Entrepreneuriat | piste (intérêts) d'après « je rêve un jour de lancer un petit commerce alimentaire local qui utilise des produits de la région » | « je rêve un jour de lancer un petit commerce alimentaire local » : ce métier planifie, organise, dirige, contrôle et évalue les activités des établissements qui vendent des produits ou des services au détail et en gros. |
| 5 | Piste moins évidente | Professionnel en santé et sécurité environnementale (21120.00) | Environnement | piste (intérêts) d'après « j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact » | « j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact » : ce métier examine, évalue et contrôle les dangers pour la santé et la sécurité et élabore des stratégies pour prévenir, contrôler et éliminer les risques. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Statisticien ; Proche de ce que tu as écrit : Expert-conseil en programmes sportifs et de loisirs ; Dans ta spécialisation : Cadre supérieur, commerce et services à la clientèle ; Dans ta spécialisation : Directeur du commerce de détail et de gros ; Piste moins évidente : Directeur d'édition, de cinéma ou d'arts de la scène

## Profil 12 : Long 2 (technologie, musique, santé) (répétition 1)

- Spécialisation : Analyse d'affaires – technologies de l'information
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1978 ; temps : 18.68 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "programmer des outils en Python pour automatiser des tâches",
      "citation": "programmer de petits outils en Python pour automatiser des tâches ennuyeuses, comme trier des fichiers ou envoyer des rappels",
      "source": "intérêts"
    },
    {
      "texte": "expliquer des concepts techniques sans jargon",
      "citation": "Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien comment fonctionne un système, sans jargon et avec des exemples simples",
      "source": "intérêts"
    },
    {
      "texte": "organiser des événements musicaux et gérer des bénévoles",
      "citation": "négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles",
      "source": "intérêts"
    },
    {
      "texte": "gérer l'administration de centres de soins pour aînés",
      "citation": "la gestion du personnel, des horaires et des budgets influence la qualité de vie des résidents",
      "source": "intérêts"
    },
    {
      "texte": "assurer le soutien informatique dans une PME",
      "citation": "Stagiaire en soutien informatique dans une PME pendant quatre mois",
      "source": "expériences"
    },
    {
      "texte": "utiliser la technologie pour simplifier la gestion des services aux aînés",
      "citation": "la manière dont la technologie pourrait simplifier la vie des familles et des employés",
      "source": "intérêts"
    }
  ],
  "a_eviter": ["vente à froid"]
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| programmer des outils en Python pour automatiser des tâches | programmer de petits outils en Python pour automatiser des tâches ennuyeuses, comme trier des fichiers ou envoyer des rappels | intérêts | oui | - |
| expliquer des concepts techniques sans jargon | Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien comment fonctionne un système, sans jargon et avec des exemples simples | intérêts | oui | - |
| organiser des événements musicaux et gérer des bénévoles | négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles | intérêts | oui | - |
| gérer l'administration de centres de soins pour aînés | la gestion du personnel, des horaires et des budgets influence la qualité de vie des résidents | intérêts | oui | - |
| assurer le soutien informatique dans une PME | Stagiaire en soutien informatique dans une PME pendant quatre mois | expériences | oui | - |
| utiliser la technologie pour simplifier la gestion des services aux aînés | la manière dont la technologie pourrait simplifier la vie des familles et des employés | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- programmer des outils en Python pour automatiser des tâches (intérêts) : « programmer de petits outils en Python pour automatiser des tâches ennuyeuses, comme trier des fichiers ou envoyer des rappels »
- expliquer des concepts techniques sans jargon (intérêts) : « Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien comment fonctionne un système, sans jargon et avec des exemples simples »
- organiser des événements musicaux et gérer des bénévoles (intérêts) : « négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles »
- gérer l'administration de centres de soins pour aînés (intérêts) : « la gestion du personnel, des horaires et des budgets influence la qualité de vie des résidents »
- assurer le soutien informatique dans une PME (expériences) : « Stagiaire en soutien informatique dans une PME pendant quatre mois »
- utiliser la technologie pour simplifier la gestion des services aux aînés (intérêts) : « la manière dont la technologie pourrait simplifier la vie des familles et des employés »

**20 candidates :**

1. Développeur et programmeur de systèmes informatiques (21230.00, Technologies de l'information) : morceau, « programmer des outils en Python pour automatiser des tâches »
2. Rédacteur (non technique) (51111.02, Communications) : morceau, « expliquer des concepts techniques sans jargon »
3. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « organiser des événements musicaux et gérer des bénévoles »
4. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : morceau, « assurer le soutien informatique dans une PME »
5. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : morceau, « utiliser la technologie pour simplifier la gestion des services aux aînés »
6. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : morceau, « programmer des outils en Python pour automatiser des tâches »
7. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : morceau, « organiser des événements musicaux et gérer des bénévoles »
8. Spécialiste en informatique (21222.00, Technologies de l'information) : morceau, « assurer le soutien informatique dans une PME »
9. Scientifique des données (21211.00, Technologies de l'information) : morceau, « programmer des outils en Python pour automatiser des tâches »
10. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Programmation ou outils numériques, Résolution de problèmes, Organisation et gestion du temps, Gestion de projet »
11. Technicien en comptabilité et teneur de livres (12200.00, Comptabilité) : fusion, « utiliser la technologie pour simplifier la gestion des services aux aînés »
12. Directeur de systèmes de gestion des déchets (90011.05, Environnement) : fusion, « utiliser la technologie pour simplifier la gestion des services aux aînés »
13. Administrateur de données (21223.02, Technologies de l'information) : fusion, « programmer des outils en Python pour automatiser des tâches »
14. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « gérer l'administration de centres de soins pour aînés »
15. Spécialiste de la cybersécurité (21220.00, Technologies de l'information) : fusion, « assurer le soutien informatique dans une PME »
16. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « organiser des événements musicaux et gérer des bénévoles »
17. Agent d'administration (13100.00, Gestion et management) : fusion, « gérer l'administration de centres de soins pour aînés »
18. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « expliquer des concepts techniques sans jargon »
19. Directeur d'entreprises de télécommunications (10030.00, Technologies de l'information) : fusion, « assurer le soutien informatique dans une PME »
20. Planificateur de services sociaux (41403.07, Santé et services sociaux) : fusion, « organiser des événements musicaux et gérer des bénévoles »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3789 ; temps : 27.69 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 1

````
```json
{
  "choix": [
    {
      "code": "21230.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« programmer de petits outils en Python pour automatiser des tâches » : ce métier écrit, modifie, intègre et met à l'essai le code informatique."
    },
    {
      "code": "21221.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien » : ce métier produit des rapports et développe de nouvelles architectures de systèmes."
    },
    {
      "code": "12103.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles » : ce métier planifie, organise et coordonne des événements."
    },
    {
      "code": "22221.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« Stagiaire en soutien informatique dans une PME pendant quatre mois » : ce métier fournit une assistance technique de première ligne aux utilisateurs d'ordinateurs."
    },
    {
      "code": "40010.00",
      "etiquette": "Piste moins évidente",
      "explication": "« la gestion du personnel, des horaires et des budgets influence la qualité de vie des résidents » : ce métier planifie, organise, dirige, contrôle et évalue l'élaboration et l'administration des programmes sociaux."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Développeur et programmeur de systèmes informatiques (21230.00) | Technologies de l'information | piste (intérêts) d'après « programmer de petits outils en Python pour automatiser des tâches ennuyeuses, comme trier des fichiers ou envoyer des rappels » | « programmer de petits outils en Python pour automatiser des tâches » : ce métier écrit, modifie, intègre et met à l'essai le code informatique. |
| 2 | Proche de ce que tu as écrit | Spécialiste des systèmes commerciaux (21221.00) | Technologies de l'information | piste (intérêts) d'après « Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien comment fonctionne un système, sans jargon et avec des exemples simples » | « Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien » : ce métier produit des rapports et développe de nouvelles architectures de systèmes. |
| 3 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (intérêts) d'après « négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles » | « négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles » : ce métier planifie, organise et coordonne des événements. |
| 4 | Dans ta spécialisation | Agent de soutien aux utilisateurs (22221.00) | Technologies de l'information | piste (expériences) d'après « Stagiaire en soutien informatique dans une PME pendant quatre mois » | « Stagiaire en soutien informatique dans une PME pendant quatre mois » : ce métier fournit une assistance technique de première ligne aux utilisateurs d'ordinateurs. |
| 5 | Piste moins évidente | Gestionnaire public en programmes sociaux et de santé (40010.00) | Gestion et management | piste (intérêts) d'après « la gestion du personnel, des horaires et des budgets influence la qualité de vie des résidents » | « la gestion du personnel, des horaires et des budgets influence la qualité de vie des résidents » : ce métier planifie, organise, dirige, contrôle et évalue l'élaboration et l'administration des programmes sociaux. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Développeur et programmeur de systèmes informatiques ; Proche de ce que tu as écrit : Rédacteur (non technique) ; Dans ta spécialisation : Gestionnaire de systèmes informatiques ; Dans ta spécialisation : Agent de soutien aux utilisateurs ; Piste moins évidente : Technicien en comptabilité et teneur de livres
