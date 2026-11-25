# Rejeu du 2026-11-25 : 10 profils et 2 profils longs, 1 fois

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**

Modèle demandé : `mistralai/mistral-small-3.2-24b-instruct`, température 0. Généré par `profils_dev/rejouer.py`.

## Mesures du lot 4c2

- Retours aux règles (choix final) : 0 sur 12 
- Deuxièmes essais : 0 
- Plan B du découpage : 0 
- Citations du découpage qui finissent par un petit mot : 0 sur 42 
- Explications affichées dont la citation est refusée par la vérification : 0 sur 60
- Sur les 60 explications de TOUTES les réponses reçues (essais refusés compris) :
  - sans citation : 0 ; citation introuvable : 0 ; compétence non cochée : 0
- Explications affichées de plus de 35 mots : 16 sur 60
- Appels faits : 24 ; appels bloqués par le plafond : 0

## Profil 1 : Karim (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1463 ; temps : 13.37 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "modérer des communautés de joueurs en ligne",
      "citation": "Modérateur d'une communauté Discord de 3 000 joueurs",
      "source": "expériences"
    },
    {
      "texte": "composer de la musique électronique",
      "citation": "je compose de la musique électronique",
      "source": "intérêts"
    },
    {
      "texte": "analyser les facteurs de succès des jeux vidéo",
      "citation": "J'aime comprendre pourquoi certains jeux deviennent des succès",
      "source": "intérêts"
    },
    {
      "texte": "animer des soirées musicales",
      "citation": "DJ pour les soirées de mon association étudiante",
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
| modérer des communautés de joueurs en ligne | Modérateur d'une communauté Discord de 3 000 joueurs | expériences | oui | - |
| composer de la musique électronique | je compose de la musique électronique | intérêts | oui | - |
| analyser les facteurs de succès des jeux vidéo | J'aime comprendre pourquoi certains jeux deviennent des succès | intérêts | oui | - |
| animer des soirées musicales | DJ pour les soirées de mon association étudiante | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- modérer des communautés de joueurs en ligne (expériences) : « Modérateur d'une communauté Discord de 3 000 joueurs »
- composer de la musique électronique (intérêts) : « je compose de la musique électronique »
- analyser les facteurs de succès des jeux vidéo (intérêts) : « J'aime comprendre pourquoi certains jeux deviennent des succès »
- animer des soirées musicales (expériences) : « DJ pour les soirées de mon association étudiante »

**20 candidates :**

1. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : morceau, « modérer des communautés de joueurs en ligne »
2. Directeur des affaires électroniques (10022.04, Technologies de l'information) : morceau, « composer de la musique électronique »
3. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : morceau, « analyser les facteurs de succès des jeux vidéo »
4. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « animer des soirées musicales »
5. Rédacteur (non technique) (51111.02, Communications) : morceau, « composer de la musique électronique »
6. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : morceau, « analyser les facteurs de succès des jeux vidéo »
7. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : morceau, « animer des soirées musicales »
8. Développeur et programmeur de systèmes informatiques (21230.00, Technologies de l'information) : morceau, « composer de la musique électronique »
9. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « animer des soirées musicales »
10. Développeur et programmeur Web (21234.00, Technologies de l'information) : fusion, « modérer des communautés de joueurs en ligne »
11. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « composer de la musique électronique »
12. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « Mes compétences : Créativité, Communication orale, Programmation ou outils numériques »
13. Concepteur de sites Web (21233.00, Technologies de l'information) : fusion, « composer de la musique électronique »
14. Spécialiste de la cybersécurité (21220.00, Technologies de l'information) : fusion, « composer de la musique électronique »
15. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « modérer des communautés de joueurs en ligne »
16. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « Mes compétences : Créativité, Communication orale, Programmation ou outils numériques »
17. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des soirées musicales »
18. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « analyser les facteurs de succès des jeux vidéo »
19. Scientifique des données (21211.00, Technologies de l'information) : fusion, « analyser les facteurs de succès des jeux vidéo »
20. Designer graphique (52120.01, Design) : fusion, « Mes compétences : Créativité, Communication orale, Programmation ou outils numériques »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3707 ; temps : 30.33 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "51120.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"J'aime comprendre pourquoi certains jeux deviennent des succès\" : ce métier supervise les différentes étapes et les horaires de la production de spectacles, de films cinématographiques ou de jeux vidéo."
    },
    {
      "code": "12103.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"DJ pour les soirées de mon association étudiante\" : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements."
    },
    {
      "code": "50011.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"DJ pour les soirées de mon association étudiante\" : ce métier planifie, organise, dirige, contrôle et évalue les activités de maisons d'édition, de sociétés cinématographiques, de troupes de théâtre, de compagnies de danse, d'orchestres et d'autres organismes culturels."
    },
    {
      "code": "21232.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"J'aime comprendre pourquoi certains jeux deviennent des succès\" : ce métier conçoit, écrit et testent les codes des nouveaux systèmes et logiciels pour en assurer l'efficacité."
    },
    {
      "code": "52120.01",
      "etiquette": "Piste moins évidente",
      "explication": "\"je compose de la musique électronique\" : ce métier conçoit et produit du matériel graphique et visuel pour communiquer efficacement des renseignements pour des imprimés, de la publicité, des films, des emballages, des affiches, des sites Web, des animations, des jeux vidéo, des vidéoclips, des présentations et des expositions."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès » | "J'aime comprendre pourquoi certains jeux deviennent des succès" : ce métier supervise les différentes étapes et les horaires de la production de spectacles, de films cinématographiques ou de jeux vidéo. |
| 2 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (expériences) d'après « DJ pour les soirées de mon association étudiante » | "DJ pour les soirées de mon association étudiante" : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements. |
| 3 | Proche de ce que tu as écrit | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (expériences) d'après « DJ pour les soirées de mon association étudiante » | "DJ pour les soirées de mon association étudiante" : ce métier planifie, organise, dirige, contrôle et évalue les activités de maisons d'édition, de sociétés cinématographiques, de troupes de théâtre, de compagnies de danse, d'orchestres et d'autres organismes culturels. |
| 4 | Proche de ce que tu as écrit | Développeur et programmeur de logiciels (21232.00) | Technologies de l'information | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès » | "J'aime comprendre pourquoi certains jeux deviennent des succès" : ce métier conçoit, écrit et testent les codes des nouveaux systèmes et logiciels pour en assurer l'efficacité. |
| 5 | Piste moins évidente | Designer graphique (52120.01) | Design | bloc des compétences (sans « D'après ») | "je compose de la musique électronique" : ce métier conçoit et produit du matériel graphique et visuel pour communiquer efficacement des renseignements pour des imprimés, de la publicité, des films, des emballages, des affiches, des sites Web, des animations, des jeux vidéo, des vidéoclips, des présentations et des expositions. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Gestionnaire de systèmes informatiques ; Proche de ce que tu as écrit : Directeur des affaires électroniques ; Proche de ce que tu as écrit : Producteur de films, télévision, radio et jeux vidéo ; Proche de ce que tu as écrit : Planificateur de congrès et d'événements ; Piste moins évidente : Cadre supérieur, commerce et services à la clientèle

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Gestionnaire de systèmes informatiques ; Directeur des affaires électroniques ; Rédacteur (non technique)
- Seulement dans le rejeu : Planificateur de congrès et d'événements ; Directeur d'édition, de cinéma ou d'arts de la scène ; Designer graphique

## Profil 2 : Inès (répétition 1)

- Spécialisation : Management
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1446 ; temps : 9.18 s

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

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3677 ; temps : 28.16 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 1

````
```json
{
  "choix": [
    {
      "code": "13201.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"J'aime organiser le travail d'une équipe\" : ce métier coordonne et répartit les tâches, les travaux et les matériaux sur leur lieu de travail."
    },
    {
      "code": "12100.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"trouver des façons de faire plus efficaces\" : ce métier coordonne les procédures administratives et les activités de relations publiques."
    },
    {
      "code": "13201.02",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"J'aime organiser le travail d'une équipe\" : ce métier coordonne et surveille le mouvement des produits et veille à ce que les produits soient expédiés et reçus dans les délais prévus."
    },
    {
      "code": "11201.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"compétences cochées : Leadership, Organisation et gestion du temps, Résolution de problèmes\" : ce métier offre des services à la direction dans des domaines tels que l'analyse de la structure, des opérations, de la gestion des méthodes ou des procédés."
    },
    {
      "code": "12103.00",
      "etiquette": "Piste moins évidente",
      "explication": "\"Je faisais les horaires et les commandes\" : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Coordonnateur de la logistique de la production (13201.01) | Opérations et logistique | piste (intérêts) d'après « J'aime organiser le travail d'une équipe » | "J'aime organiser le travail d'une équipe" : ce métier coordonne et répartit les tâches, les travaux et les matériaux sur leur lieu de travail. |
| 2 | Proche de ce que tu as écrit | Adjoint de direction (12100.00) | Gestion et management | piste (intérêts) d'après « trouver des façons de faire plus efficaces » | "trouver des façons de faire plus efficaces" : ce métier coordonne les procédures administratives et les activités de relations publiques. |
| 3 | Proche de ce que tu as écrit | Coordonnateur de la logistique du transport (13201.02) | Opérations et logistique | piste (intérêts) d'après « J'aime organiser le travail d'une équipe » | "J'aime organiser le travail d'une équipe" : ce métier coordonne et surveille le mouvement des produits et veille à ce que les produits soient expédiés et reçus dans les délais prévus. |
| 4 | Dans ta spécialisation | Professionnel des services-conseils en gestion (11201.00) | Gestion et management | bloc des compétences (sans « D'après ») | "compétences cochées : Leadership, Organisation et gestion du temps, Résolution de problèmes" : ce métier offre des services à la direction dans des domaines tels que l'analyse de la structure, des opérations, de la gestion des méthodes ou des procédés. |
| 5 | Piste moins évidente | Planificateur de congrès et d'événements (12103.00) | Communications | piste (expériences) d'après « Je faisais les horaires et les commandes » | "Je faisais les horaires et les commandes" : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Coordonnateur de la logistique de la production ; Proche de ce que tu as écrit : Superviseur, coordination de la chaîne d'approvisionnement ; Dans ta spécialisation : Adjoint de direction ; Dans ta spécialisation : Agent d'administration ; Piste moins évidente : Planificateur de congrès et d'événements

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Superviseur, coordination de la chaîne d'approvisionnement ; Agent d'administration ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Coordonnateur de la logistique du transport ; Professionnel des services-conseils en gestion ; Planificateur de congrès et d'événements

## Profil 3 : Maxime (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1333 ; temps : 6.55 s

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
| jouer à des jeux | jouer à des jeux | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- servir la clientèle dans un commerce d'alimentation (expériences) : « commis dans une épicerie »
- jouer à des jeux (intérêts) : « jouer à des jeux »

**20 candidates :**

1. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : morceau, « servir la clientèle dans un commerce d'alimentation »
2. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : morceau, « jouer à des jeux »
3. Acheteur des commerces de détail et de gros (62101.00, Opérations et logistique) : morceau, « servir la clientèle dans un commerce d'alimentation »
4. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : morceau, « jouer à des jeux »
5. Représentant des ventes de commerce de gros (non-technique) (64101.00, Marketing et ventes) : morceau, « servir la clientèle dans un commerce d'alimentation »
6. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « Mes compétences : Travail d'équipe »
7. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « servir la clientèle dans un commerce d'alimentation »
8. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « jouer à des jeux »
9. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « Mes compétences : Travail d'équipe »
10. Actuaire (21210.03, Finance) : fusion, « jouer à des jeux »
11. Conservateur de musées (51101.02, Culture) : fusion, « jouer à des jeux »
12. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « Mes compétences : Travail d'équipe »
13. Superviseur du service à la clientèle (sauf finance) (62023.02, Marketing et ventes) : fusion, « servir la clientèle dans un commerce d'alimentation »
14. Superviseur de programmes de sports et de loisirs (41406.03, Sports et loisirs) : fusion, « jouer à des jeux »
15. Designer d'intérieur et décorateur d'intérieur (52121.00, Design) : fusion, « jouer à des jeux »
16. Agent et vendeur en immobilier (63101.00, Marketing et ventes) : fusion, « servir la clientèle dans un commerce d'alimentation »
17. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « Mes compétences : Travail d'équipe »
18. Agent d'administration (13100.00, Gestion et management) : fusion, « Mes compétences : Travail d'équipe »
19. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « jouer à des jeux »
20. Courtier maritime (13200.02, Affaires internationales) : fusion, « servir la clientèle dans un commerce d'alimentation »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3456 ; temps : 19.95 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "62101.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« commis dans une épicerie » : ce métier achète des marchandises pour la revente dans un commerce de détail."
    },
    {
      "code": "51120.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« jouer à des jeux » : ce métier supervise les différentes étapes de la production de jeux vidéo."
    },
    {
      "code": "21232.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« jouer à des jeux » : ce métier crée les bases des systèmes opérationnels pour les jeux."
    },
    {
      "code": "62023.02",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« commis dans une épicerie » : ce métier surveille et coordonne les activités des travailleurs du service à la clientèle."
    },
    {
      "code": "51101.02",
      "etiquette": "Piste moins évidente",
      "explication": "« jouer à des jeux » : ce métier fait des recherches concernant l'histoire artistique des objets."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Acheteur des commerces de détail et de gros (62101.00) | Opérations et logistique | piste (expériences) d'après « commis dans une épicerie » | « commis dans une épicerie » : ce métier achète des marchandises pour la revente dans un commerce de détail. |
| 2 | Proche de ce que tu as écrit | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « jouer à des jeux » | « jouer à des jeux » : ce métier supervise les différentes étapes de la production de jeux vidéo. |
| 3 | Proche de ce que tu as écrit | Développeur et programmeur de logiciels (21232.00) | Technologies de l'information | piste (intérêts) d'après « jouer à des jeux » | « jouer à des jeux » : ce métier crée les bases des systèmes opérationnels pour les jeux. |
| 4 | Proche de ce que tu as écrit | Superviseur du service à la clientèle (sauf finance) (62023.02) | Marketing et ventes | piste (expériences) d'après « commis dans une épicerie » | « commis dans une épicerie » : ce métier surveille et coordonne les activités des travailleurs du service à la clientèle. |
| 5 | Piste moins évidente | Conservateur de musées (51101.02) | Culture | piste (intérêts) d'après « jouer à des jeux » | « jouer à des jeux » : ce métier fait des recherches concernant l'histoire artistique des objets. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Cadre supérieur, commerce et services à la clientèle ; Proche de ce que tu as écrit : Producteur de films, télévision, radio et jeux vidéo ; Proche de ce que tu as écrit : Acheteur des commerces de détail et de gros ; Proche de ce que tu as écrit : Développeur et programmeur de logiciels ; Piste moins évidente : Expert-conseil en programmes sportifs et de loisirs

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Cadre supérieur, commerce et services à la clientèle ; Planificateur de services sociaux ; Représentant des ventes de commerce de gros (non-technique) ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Acheteur des commerces de détail et de gros ; Développeur et programmeur de logiciels ; Superviseur du service à la clientèle (sauf finance) ; Conservateur de musées

## Profil 4 : Léa (répétition 1)

- Spécialisation : Marketing
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1445 ; temps : 19.02 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "analyser les statistiques de publications sur les réseaux sociaux",
      "citation": "analyse des statistiques de publications",
      "source": "expériences"
    },
    {
      "texte": "gérer une communauté en ligne pour une marque",
      "citation": "stage en gestion de communauté pour une marque de cosmétiques",
      "source": "expériences"
    },
    {
      "texte": "étudier le comportement des consommateurs",
      "citation": "le comportement des consommateurs",
      "source": "intérêts"
    },
    {
      "texte": "créer des campagnes sur les réseaux sociaux",
      "citation": "j'aime comprendre ce qui fait qu'une campagne fonctionne",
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
| analyser les statistiques de publications sur les réseaux sociaux | analyse des statistiques de publications | expériences | oui | - |
| gérer une communauté en ligne pour une marque | stage en gestion de communauté pour une marque de cosmétiques | expériences | oui | - |
| étudier le comportement des consommateurs | le comportement des consommateurs | intérêts | oui | - |
| créer des campagnes sur les réseaux sociaux | j'aime comprendre ce qui fait qu'une campagne fonctionne | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- analyser les statistiques de publications sur les réseaux sociaux (expériences) : « analyse des statistiques de publications »
- gérer une communauté en ligne pour une marque (expériences) : « stage en gestion de communauté pour une marque de cosmétiques »
- étudier le comportement des consommateurs (intérêts) : « le comportement des consommateurs »
- créer des campagnes sur les réseaux sociaux (intérêts) : « j'aime comprendre ce qui fait qu'une campagne fonctionne »

**20 candidates :**

1. Statisticien (21210.02, Technologies de l'information) : morceau, « analyser les statistiques de publications sur les réseaux sociaux »
2. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : morceau, « gérer une communauté en ligne pour une marque »
3. Économiste et analyste des politiques économiques (41401.00, Affaires internationales) : morceau, « étudier le comportement des consommateurs »
4. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : morceau, « créer des campagnes sur les réseaux sociaux »
5. Scientifique des données (21211.00, Technologies de l'information) : morceau, « analyser les statistiques de publications sur les réseaux sociaux »
6. Investigateur financier (11109.02, Comptabilité) : morceau, « étudier le comportement des consommateurs »
7. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « étudier le comportement des consommateurs »
8. Directeur des relations publiques (10022.03, Communications) : fusion, « gérer une communauté en ligne pour une marque »
9. Rédacteur (non technique) (51111.02, Communications) : fusion, « Mes compétences : Créativité, Analyse de données, Communication orale »
10. Journaliste (51113.00, Communications) : fusion, « analyser les statistiques de publications sur les réseaux sociaux »
11. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « analyser les statistiques de publications sur les réseaux sociaux »
12. Agent de développement économique et analyste en marketing (41402.00, Marketing et ventes) : fusion, « étudier le comportement des consommateurs »
13. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : fusion, « créer des campagnes sur les réseaux sociaux »
14. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : fusion, « créer des campagnes sur les réseaux sociaux »
15. Designer graphique (52120.01, Design) : fusion, « créer des campagnes sur les réseaux sociaux »
16. Spécialiste de la cybersécurité (21220.00, Technologies de l'information) : fusion, « analyser les statistiques de publications sur les réseaux sociaux »
17. Cadre supérieur, services financiers et aux entreprises (00012.00, Gestion et management) : fusion, « gérer une communauté en ligne pour une marque »
18. Concepteur-rédacteur publicitaire (51111.03, Marketing et ventes) : fusion, « créer des campagnes sur les réseaux sociaux »
19. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « créer des campagnes sur les réseaux sociaux »
20. Gestionnaire public en politiques économiques (40011.00, Gestion et management) : fusion, « étudier le comportement des consommateurs »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3482 ; temps : 32.58 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 1

````
```json
{
  "choix": [
    {
      "code": "11202.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aime comprendre ce qui fait qu'une campagne fonctionne » : ce métier analyse, élabore et applique des stratégies de communication et de promotion."
    },
    {
      "code": "41402.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« le comportement des consommateurs » : ce métier effectue des recherches, offre du soutien statistique et analytique, cernent les tendances du marché."
    },
    {
      "code": "10022.03",
      "etiquette": "Dans ta spécialisation",
      "explication": "« stage en gestion de communauté pour une marque de cosmétiques » : ce métier planifie, organise, dirige, contrôle et évalue les activités de relations publiques."
    },
    {
      "code": "51111.03",
      "etiquette": "Dans ta spécialisation",
      "explication": "« j'aime comprendre ce qui fait qu'une campagne fonctionne » : ce métier rédige des textes pour la publicité ou les annonces commerciales."
    },
    {
      "code": "21210.02",
      "etiquette": "Piste moins évidente",
      "explication": "« analyse des statistiques de publications » : ce métier fait de la recherche théorique en statistiques, élaborent des techniques statistiques et les appliquent."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Professionnel en publicité, marketing et relations publiques (11202.00) | Marketing et ventes | piste (intérêts) d'après « j'aime comprendre ce qui fait qu'une campagne fonctionne » | « j'aime comprendre ce qui fait qu'une campagne fonctionne » : ce métier analyse, élabore et applique des stratégies de communication et de promotion. |
| 2 | Proche de ce que tu as écrit | Agent de développement économique et analyste en marketing (41402.00) | Marketing et ventes | piste (intérêts) d'après « le comportement des consommateurs » | « le comportement des consommateurs » : ce métier effectue des recherches, offre du soutien statistique et analytique, cernent les tendances du marché. |
| 3 | Proche de ce que tu as écrit | Directeur des relations publiques (10022.03) | Communications | piste (expériences) d'après « stage en gestion de communauté pour une marque de cosmétiques » | « stage en gestion de communauté pour une marque de cosmétiques » : ce métier planifie, organise, dirige, contrôle et évalue les activités de relations publiques. |
| 4 | Dans ta spécialisation | Concepteur-rédacteur publicitaire (51111.03) | Marketing et ventes | piste (intérêts) d'après « j'aime comprendre ce qui fait qu'une campagne fonctionne » | « j'aime comprendre ce qui fait qu'une campagne fonctionne » : ce métier rédige des textes pour la publicité ou les annonces commerciales. |
| 5 | Piste moins évidente | Statisticien (21210.02) | Technologies de l'information | piste (expériences) d'après « analyse des statistiques de publications » | « analyse des statistiques de publications » : ce métier fait de la recherche théorique en statistiques, élaborent des techniques statistiques et les appliquent. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Statisticien ; Proche de ce que tu as écrit : Cadre supérieur, commerce et services à la clientèle ; Dans ta spécialisation : Professionnel en publicité, marketing et relations publiques ; Dans ta spécialisation : Agent de développement économique et analyste en marketing ; Piste moins évidente : Recherchiste et conseiller en politiques de la santé

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Cadre supérieur, commerce et services à la clientèle ; Économiste et analyste des politiques économiques
- Seulement dans le rejeu : Directeur des relations publiques ; Concepteur-rédacteur publicitaire

## Profil 5 : Finance et environnement (répétition 1)

- Spécialisation : Finance
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1465 ; temps : 11.99 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "préparer des budgets pour des projets environnementaux",
      "citation": "Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres.",
      "source": "expériences"
    },
    {
      "texte": "analyser des données financières pour des projets durables",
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
| préparer des budgets pour des projets environnementaux | Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. | expériences | oui | - |
| analyser des données financières pour des projets durables | La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. | intérêts | oui | - |
| rédaction de rapports sur des projets environnementaux | Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- préparer des budgets pour des projets environnementaux (expériences) : « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. »
- analyser des données financières pour des projets durables (intérêts) : « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. »
- rédaction de rapports sur des projets environnementaux (expériences) : « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. »

**20 candidates :**

1. Urbaniste et planificateur de l'utilisation des sols (21202.00, Environnement) : morceau, « préparer des budgets pour des projets environnementaux »
2. Scientifique des données (21211.00, Technologies de l'information) : morceau, « analyser des données financières pour des projets durables »
3. Rédacteur technique (51112.00, Communications) : morceau, « rédaction de rapports sur des projets environnementaux »
4. Gestionnaire public en politiques économiques (40011.00, Gestion et management) : morceau, « préparer des budgets pour des projets environnementaux »
5. Économiste et analyste des politiques économiques (41401.00, Affaires internationales) : morceau, « analyser des données financières pour des projets durables »
6. Analyste financier (11101.01, Finance) : morceau, « analyser des données financières pour des projets durables »
7. Analyste en placements (11101.02, Finance) : fusion, « analyser des données financières pour des projets durables »
8. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « préparer des budgets pour des projets environnementaux »
9. Directeur de systèmes de gestion des déchets (90011.05, Environnement) : fusion, « préparer des budgets pour des projets environnementaux »
10. Directeur de services de lutte contre la pollution de l'eau (90011.04, Environnement) : fusion, « préparer des budgets pour des projets environnementaux »
11. Développeur et programmeur de systèmes informatiques (21230.00, Technologies de l'information) : fusion, « rédaction de rapports sur des projets environnementaux »
12. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « préparer des budgets pour des projets environnementaux »
13. Agent de projets d'aide et de développement internationaux (41403.05, Affaires internationales) : fusion, « rédaction de rapports sur des projets environnementaux »
14. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : fusion, « rédaction de rapports sur des projets environnementaux »
15. Professionnel en santé et sécurité environnementale (21120.00, Environnement) : fusion, « rédaction de rapports sur des projets environnementaux »
16. Agent de développement économique et analyste en marketing (41402.00, Marketing et ventes) : fusion, « analyser des données financières pour des projets durables »
17. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « analyser des données financières pour des projets durables »
18. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « Mes compétences : Analyse de données, Rédaction »
19. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « analyser des données financières pour des projets durables »
20. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « analyser des données financières pour des projets durables »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3718 ; temps : 35.74 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 2

````
```json
{
  "choix": [
    {
      "code": "11101.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles.\" : ce métier rassemble et analyse de l'information financière comme les prévisions économiques, le volume d'échanges et les mouvements de capitaux, les résultats financiers des entreprises, le rendement."
    },
    {
      "code": "11101.02",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles.\" : ce métier rassemble et analyse de l'information financière comme les prévisions économiques, le volume d'échange et les mouvements de capitaux, les résultats financiers des entreprises."
    },
    {
      "code": "21202.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres.\" : ce métier élabore des plans et recommande des politiques pour l'utilisation des sols, des installations et des services connexes dans les zones urbaines et rurales."
    },
    {
      "code": "41401.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles.\" : ce métier effectue des recherches, contrôle des données, analyse de l'information et prépare des plans et des rapports dans le but de formuler ou de réviser des politiques économiques."
    },
    {
      "code": "21120.00",
      "etiquette": "Piste moins évidente",
      "explication": "\"Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres.\" : ce métier examine, évalue et contrôle les dangers pour la santé et la sécurité et élabore des stratégies pour prévenir, contrôler et éliminer les risques."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Analyste financier (11101.01) | Finance | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » | "La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles." : ce métier rassemble et analyse de l'information financière comme les prévisions économiques, le volume d'échanges et les mouvements de capitaux, les résultats financiers des entreprises, le rendement. |
| 2 | Proche de ce que tu as écrit | Analyste en placements (11101.02) | Finance | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » | "La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles." : ce métier rassemble et analyse de l'information financière comme les prévisions économiques, le volume d'échange et les mouvements de capitaux, les résultats financiers des entreprises. |
| 3 | Proche de ce que tu as écrit | Urbaniste et planificateur de l'utilisation des sols (21202.00) | Environnement | piste (expériences) d'après « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. » | "Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres." : ce métier élabore des plans et recommande des politiques pour l'utilisation des sols, des installations et des services connexes dans les zones urbaines et rurales. |
| 4 | Proche de ce que tu as écrit | Économiste et analyste des politiques économiques (41401.00) | Affaires internationales | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » | "La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles." : ce métier effectue des recherches, contrôle des données, analyse de l'information et prépare des plans et des rapports dans le but de formuler ou de réviser des politiques économiques. |
| 5 | Piste moins évidente | Professionnel en santé et sécurité environnementale (21120.00) | Environnement | piste (expériences) d'après « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. » | "Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres." : ce métier examine, évalue et contrôle les dangers pour la santé et la sécurité et élabore des stratégies pour prévenir, contrôler et éliminer les risques. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Urbaniste et planificateur de l'utilisation des sols ; Proche de ce que tu as écrit : Scientifique des données ; Dans ta spécialisation : Analyste en placements ; Dans ta spécialisation : Analyste financier ; Piste moins évidente : Économiste et analyste des politiques économiques

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Scientifique des données ; Actuaire
- Seulement dans le rejeu : Urbaniste et planificateur de l'utilisation des sols ; Professionnel en santé et sécurité environnementale

## Profil 6 : Comptabilité et théâtre (répétition 1)

- Spécialisation : Comptabilité professionnelle
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1496 ; temps : 15.25 s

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
    },
    {
      "texte": "analyser des données financières",
      "citation": "Analyse de données",
      "source": "compétences"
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
| analyser des données financières | Analyse de données | compétences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- jouer dans une troupe de théâtre amateur (intérêts) : « je joue dans une troupe amateur depuis le secondaire »
- improviser sur scène (intérêts) : « Le théâtre et l'improvisation »
- gérer les finances d'une organisation culturelle (expériences) : « Trésorier de ma troupe de théâtre »
- conseiller des clients sur des questions fiscales (expériences) : « Bénévole dans une clinique d'impôts pour des personnes à faible revenu »
- analyser des données financières (compétences) : « Analyse de données »

**20 candidates :**

1. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : morceau, « improviser sur scène »
2. Conseiller financier (11102.00, Finance) : morceau, « conseiller des clients sur des questions fiscales »
3. Analyste financier (11101.01, Finance) : morceau, « analyser des données financières »
4. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « improviser sur scène »
5. Directeur financier (10010.00, Finance) : morceau, « gérer les finances d'une organisation culturelle »
6. Consultant en immigration et en citoyenneté (41403.04, Affaires internationales) : morceau, « conseiller des clients sur des questions fiscales »
7. Analyste en placements (11101.02, Finance) : morceau, « analyser des données financières »
8. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « jouer dans une troupe de théâtre amateur »
9. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « jouer dans une troupe de théâtre amateur »
10. Actuaire (21210.03, Finance) : fusion, « jouer dans une troupe de théâtre amateur »
11. Comptable (11100.02, Comptabilité) : fusion, « Mes compétences : Analyse de données, Communication orale, Organisation et gestion du temps »
12. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Analyse de données, Communication orale, Organisation et gestion du temps »
13. Cadre supérieur, services financiers et aux entreprises (00012.00, Gestion et management) : fusion, « gérer les finances d'une organisation culturelle »
14. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « gérer les finances d'une organisation culturelle »
15. Professionnel en ressources humaines (11200.00, Ressources humaines) : fusion, « Mes compétences : Analyse de données, Communication orale, Organisation et gestion du temps »
16. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « conseiller des clients sur des questions fiscales »
17. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « jouer dans une troupe de théâtre amateur »
18. Technicien en comptabilité et teneur de livres (12200.00, Comptabilité) : fusion, « jouer dans une troupe de théâtre amateur »
19. Agent d'administration (13100.00, Gestion et management) : fusion, « jouer dans une troupe de théâtre amateur »
20. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « analyser des données financières »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3559 ; temps : 26.37 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 1

````
```json
{
  "choix": [
    {
      "code": "11102.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"Bénévole dans une clinique d'impôts pour des personnes à faible revenu\" : ce métier fournit des recommandations sur certaines décisions financières personnelles."
    },
    {
      "code": "11101.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"Analyse de données\" : ce métier rassemble et analyse de l'information financière comme les prévisions économiques, le volume d'échanges et les mouvements de capitaux."
    },
    {
      "code": "10010.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"Trésorier de ma troupe de théâtre\" : ce métier planifie, organise, dirige, contrôle et évalue les opérations de services financiers et de comptabilité."
    },
    {
      "code": "11100.02",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"compétences cochées : Analyse de données, Communication orale, Organisation et gestion du temps\" : ce métier planifie, organise et administre des systèmes de comptabilité pour des particuliers ou des entreprises."
    },
    {
      "code": "50011.00",
      "etiquette": "Piste moins évidente",
      "explication": "\"je joue dans une troupe amateur depuis le secondaire\" : ce métier planifie, organise, dirige, contrôle et évalue les activités de troupes de théâtre."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Conseiller financier (11102.00) | Finance | piste (expériences) d'après « Bénévole dans une clinique d'impôts pour des personnes à faible revenu » | "Bénévole dans une clinique d'impôts pour des personnes à faible revenu" : ce métier fournit des recommandations sur certaines décisions financières personnelles. |
| 2 | Proche de ce que tu as écrit | Analyste financier (11101.01) | Finance | piste (compétences) d'après « Analyse de données » | "Analyse de données" : ce métier rassemble et analyse de l'information financière comme les prévisions économiques, le volume d'échanges et les mouvements de capitaux. |
| 3 | Proche de ce que tu as écrit | Directeur financier (10010.00) | Finance | piste (expériences) d'après « Trésorier de ma troupe de théâtre » | "Trésorier de ma troupe de théâtre" : ce métier planifie, organise, dirige, contrôle et évalue les opérations de services financiers et de comptabilité. |
| 4 | Dans ta spécialisation | Comptable (11100.02) | Comptabilité | bloc des compétences (sans « D'après ») | "compétences cochées : Analyse de données, Communication orale, Organisation et gestion du temps" : ce métier planifie, organise et administre des systèmes de comptabilité pour des particuliers ou des entreprises. |
| 5 | Piste moins évidente | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « Le théâtre et l'improvisation » | "je joue dans une troupe amateur depuis le secondaire" : ce métier planifie, organise, dirige, contrôle et évalue les activités de troupes de théâtre. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Directeur d'édition, de cinéma ou d'arts de la scène ; Proche de ce que tu as écrit : Conseiller financier ; Dans ta spécialisation : Comptable ; Dans ta spécialisation : Technicien en comptabilité et teneur de livres ; Piste moins évidente : Cadre supérieur, commerce et services à la clientèle

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Superviseur de commis de finance et d'assurance ; Cadre supérieur, commerce et services à la clientèle
- Seulement dans le rejeu : Analyste financier ; Directeur d'édition, de cinéma ou d'arts de la scène

## Profil 7 : Contradictoire (répétition 1)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1398 ; temps : 11.57 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "animer des ateliers et des groupes",
      "citation": "animateur d'ateliers pour les nouveaux étudiants",
      "source": "expériences"
    },
    {
      "texte": "parler devant une foule",
      "citation": "j'adore aussi animer des groupes et parler devant une foule",
      "source": "intérêts"
    },
    {
      "texte": "travailler de manière concentrée et autonome",
      "citation": "j'aime travailler seul, concentré, sans interruption",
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
| animer des ateliers et des groupes | animateur d'ateliers pour les nouveaux étudiants | expériences | oui | - |
| parler devant une foule | j'adore aussi animer des groupes et parler devant une foule | intérêts | oui | - |
| travailler de manière concentrée et autonome | j'aime travailler seul, concentré, sans interruption | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- animer des ateliers et des groupes (expériences) : « animateur d'ateliers pour les nouveaux étudiants »
- parler devant une foule (intérêts) : « j'adore aussi animer des groupes et parler devant une foule »
- travailler de manière concentrée et autonome (intérêts) : « j'aime travailler seul, concentré, sans interruption »

**20 candidates :**

1. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « animer des ateliers et des groupes »
2. Interprète (51114.03, Communications) : morceau, « parler devant une foule »
3. Journaliste (51113.00, Communications) : morceau, « parler devant une foule »
4. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
5. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et des groupes »
6. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : fusion, « animer des ateliers et des groupes »
7. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « parler devant une foule »
8. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « parler devant une foule »
9. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « travailler de manière concentrée et autonome »
10. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
11. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et des groupes »
12. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « animer des ateliers et des groupes »
13. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « travailler de manière concentrée et autonome »
14. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »
15. Comptable (11100.02, Comptabilité) : fusion, « parler devant une foule »
16. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « animer des ateliers et des groupes »
17. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : fusion, « animer des ateliers et des groupes »
18. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « animer des ateliers et des groupes »
19. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Communication orale, Leadership »
20. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « travailler de manière concentrée et autonome »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3642 ; temps : 32.07 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 1

````
```json
{
  "choix": [
    {
      "code": "12103.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« animateur d'ateliers pour les nouveaux étudiants » : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements."
    },
    {
      "code": "51114.03",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'adore aussi animer des groupes et parler devant une foule » : ce métier exprime oralement dans une langue ce qui a été dit dans une autre langue lors de discours, de réunions, de conférences, de débats, de dialogues, ou devant des cours de justice et des tribunaux."
    },
    {
      "code": "41321.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« j'aime travailler seul, concentré, sans interruption » : ce métier prodigue des conseils et donne des renseignements aux clients à la recherche d'emploi, sur tous les aspects de la recherche d'emploi, de l'orientation professionnelle et du développement de carrière."
    },
    {
      "code": "12102.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« j'aime travailler seul, concentré, sans interruption » : ce métier recherche et achète de l'équipement général et spécialisé, du matériel, des services commerciaux et des terrains ou des droits de passage qui seront utilisés ou vendus par les établissements commerciaux."
    },
    {
      "code": "10022.03",
      "etiquette": "Piste moins évidente",
      "explication": "« animateur d'ateliers pour les nouveaux étudiants » : ce métier planifie, organise, dirige, contrôle et évalue les activités d'établissements et de services voués aux relations publiques dans les secteurs commerciaux, industriels et gouvernementaux."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » | « animateur d'ateliers pour les nouveaux étudiants » : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements. |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » | « j'adore aussi animer des groupes et parler devant une foule » : ce métier exprime oralement dans une langue ce qui a été dit dans une autre langue lors de discours, de réunions, de conférences, de débats, de dialogues, ou devant des cours de justice et des tribunaux. |
| 3 | Proche de ce que tu as écrit | Agent en approvisionnement et aux achats (12102.00) | Opérations et logistique | piste (intérêts) d'après « j'aime travailler seul, concentré, sans interruption » | « j'aime travailler seul, concentré, sans interruption » : ce métier recherche et achète de l'équipement général et spécialisé, du matériel, des services commerciaux et des terrains ou des droits de passage qui seront utilisés ou vendus par les établissements commerciaux. |
| 4 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | piste (intérêts) d'après « j'aime travailler seul, concentré, sans interruption » | « j'aime travailler seul, concentré, sans interruption » : ce métier prodigue des conseils et donne des renseignements aux clients à la recherche d'emploi, sur tous les aspects de la recherche d'emploi, de l'orientation professionnelle et du développement de carrière. |
| 5 | Piste moins évidente | Directeur des relations publiques (10022.03) | Communications | bloc des compétences (sans « D'après ») | « animateur d'ateliers pour les nouveaux étudiants » : ce métier planifie, organise, dirige, contrôle et évalue les activités d'établissements et de services voués aux relations publiques dans les secteurs commerciaux, industriels et gouvernementaux. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Planificateur de congrès et d'événements ; Proche de ce que tu as écrit : Interprète ; Dans ta spécialisation : Conseiller en développement de carrière et en orientation ; Proche de ce que tu as écrit : Journaliste ; Piste moins évidente : Cadre supérieur, santé, enseignement et services sociaux

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Enseignant au collégial ou en formation professionnelle ; Agent des ressources humaines et de recrutement ; Directeur d'édition, de cinéma ou d'arts de la scène
- Seulement dans le rejeu : Planificateur de congrès et d'événements ; Agent en approvisionnement et aux achats ; Directeur des relations publiques

## Profil 8 : En anglais (répétition 1)

- Spécialisation : Affaires internationales
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1354 ; temps : 9.73 s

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

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3567 ; temps : 29.04 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 2

````
```json
{
  "choix": [
    {
      "code": "41403.04",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"I worked two summers as a tour guide in Barcelona.\" : ce métier informe les clients et prépare les applications d'immigration, de citoyenneté et de visas."
    },
    {
      "code": "51114.03",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "\"I speak English, Spanish and Catalan.\" : ce métier exprime oralement dans une langue ce qui a été dit dans une autre langue."
    },
    {
      "code": "51101.02",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"I worked two summers as a tour guide in Barcelona.\" : ce métier recommande l'acquisition d'artéfacts des musées et d'objets d'art des galeries."
    },
    {
      "code": "11202.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "\"I speak English, Spanish and Catalan.\" : ce métier analyse, élabore et applique des stratégies de communication et de promotion."
    },
    {
      "code": "51113.00",
      "etiquette": "Piste moins évidente",
      "explication": "\"I speak English, Spanish and Catalan.\" : ce métier recherche, vérifie, commente et communique des nouvelles et des affaires publiques."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Consultant en immigration et en citoyenneté (41403.04) | Affaires internationales | piste (expériences) d'après « I worked two summers as a tour guide in Barcelona. » | "I worked two summers as a tour guide in Barcelona." : ce métier informe les clients et prépare les applications d'immigration, de citoyenneté et de visas. |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « I speak English, Spanish and Catalan. » | "I speak English, Spanish and Catalan." : ce métier exprime oralement dans une langue ce qui a été dit dans une autre langue. |
| 3 | Proche de ce que tu as écrit | Conservateur de musées (51101.02) | Culture | piste (expériences) d'après « I worked two summers as a tour guide in Barcelona. » | "I worked two summers as a tour guide in Barcelona." : ce métier recommande l'acquisition d'artéfacts des musées et d'objets d'art des galeries. |
| 4 | Proche de ce que tu as écrit | Professionnel en publicité, marketing et relations publiques (11202.00) | Marketing et ventes | piste (intérêts) d'après « I speak English, Spanish and Catalan. » | "I speak English, Spanish and Catalan." : ce métier analyse, élabore et applique des stratégies de communication et de promotion. |
| 5 | Piste moins évidente | Journaliste (51113.00) | Communications | piste (intérêts) d'après « I speak English, Spanish and Catalan. » | "I speak English, Spanish and Catalan." : ce métier recherche, vérifie, commente et communique des nouvelles et des affaires publiques. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Conservateur de musées ; Proche de ce que tu as écrit : Interprète ; Dans ta spécialisation : Consultant en immigration et en citoyenneté ; Proche de ce que tu as écrit : Professionnel en publicité, marketing et relations publiques ; Piste moins évidente : Cadre supérieur, commerce et services à la clientèle

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Enseignant au collégial ou en formation professionnelle ; Courtier maritime
- Seulement dans le rejeu : Interprète ; Journaliste

## Profil 9 : Très court avec fautes (répétition 1)

- Spécialisation : Gestion des opérations et de la logistique
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1321 ; temps : 7.94 s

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
      "texte": "planification de la logistique",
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
| planification de la logistique | jaime les camion pis la logistique | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- livraison de marchandises (expériences) : « livreur 1 an »
- planification de la logistique (intérêts) : « jaime les camion pis la logistique »

**20 candidates :**

1. Coordonnateur de la logistique du transport (13201.02, Opérations et logistique) : morceau, « livraison de marchandises »
2. Acheteur des commerces de détail et de gros (62101.00, Opérations et logistique) : morceau, « livraison de marchandises »
3. Coordonnateur de la logistique de la production (13201.01, Opérations et logistique) : morceau, « planification de la logistique »
4. Courtier en douanes (13200.01, Affaires internationales) : morceau, « livraison de marchandises »
5. Superviseur, coordination de la chaîne d'approvisionnement (12013.00, Opérations et logistique) : morceau, « planification de la logistique »
6. Directeur des achats (10012.00, Opérations et logistique) : fusion, « planification de la logistique »
7. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « livraison de marchandises »
8. Directeur des opérations du transport (70020.01, Opérations et logistique) : fusion, « planification de la logistique »
9. Directeur du mouvement du fret (70020.02, Opérations et logistique) : fusion, « planification de la logistique »
10. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « planification de la logistique »
11. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « Mes compétences : Organisation et gestion du temps »
12. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « livraison de marchandises »
13. Directeur des services postaux et de messageries (70021.00, Opérations et logistique) : fusion, « livraison de marchandises »
14. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Organisation et gestion du temps »
15. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « planification de la logistique »
16. Directeur de systèmes de gestion des déchets (90011.05, Environnement) : fusion, « Mes compétences : Organisation et gestion du temps »
17. Directeur des ventes corporatives (60010.00, Marketing et ventes) : fusion, « planification de la logistique »
18. Directeur d'entreprises de télécommunications (10030.00, Technologies de l'information) : fusion, « Mes compétences : Organisation et gestion du temps »
19. Planificateur de services sociaux (41403.07, Santé et services sociaux) : fusion, « planification de la logistique »
20. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « Mes compétences : Organisation et gestion du temps »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3604 ; temps : 28.23 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "13201.02",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« livreur 1 an » : ce métier coordonne et surveille le mouvement des produits et veille à ce que les produits soient expédiés et reçus dans les délais prévus."
    },
    {
      "code": "13201.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« jaime les camion pis la logistique » : ce métier coordonne et répartit les tâches, les travaux et les matériaux sur leur lieu de travail, prépare les horaires de travail et de production et surveillent."
    },
    {
      "code": "12013.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« jaime les camion pis la logistique » : ce métier supervise le travail du personnel du groupe de base 13201 Coordonnateurs/coordonnatrices de la logistique de la production."
    },
    {
      "code": "13200.01",
      "etiquette": "Piste moins évidente",
      "explication": "« livreur 1 an » : ce métier dédouanent les marchandises et les acheminent à destination, au nom de leurs clients importateurs et exportateurs."
    },
    {
      "code": "12102.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« livreur 1 an » : ce métier recherchent et achètent de l'équipement général et spécialisé, du matériel, des services commerciaux et des terrains ou des droits de passage qui seront utilisés ou."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Coordonnateur de la logistique du transport (13201.02) | Opérations et logistique | piste (expériences) d'après « livreur 1 an » | « livreur 1 an » : ce métier coordonne et surveille le mouvement des produits et veille à ce que les produits soient expédiés et reçus dans les délais prévus. |
| 2 | Proche de ce que tu as écrit | Coordonnateur de la logistique de la production (13201.01) | Opérations et logistique | piste (intérêts) d'après « jaime les camion pis la logistique » | « jaime les camion pis la logistique » : ce métier coordonne et répartit les tâches, les travaux et les matériaux sur leur lieu de travail, prépare les horaires de travail et de production et surveillent. |
| 3 | Dans ta spécialisation | Superviseur, coordination de la chaîne d'approvisionnement (12013.00) | Opérations et logistique | piste (intérêts) d'après « jaime les camion pis la logistique » | « jaime les camion pis la logistique » : ce métier supervise le travail du personnel du groupe de base 13201 Coordonnateurs/coordonnatrices de la logistique de la production. |
| 4 | Dans ta spécialisation | Agent en approvisionnement et aux achats (12102.00) | Opérations et logistique | piste (expériences) d'après « livreur 1 an » | « livreur 1 an » : ce métier recherchent et achètent de l'équipement général et spécialisé, du matériel, des services commerciaux et des terrains ou des droits de passage qui seront utilisés ou. |
| 5 | Piste moins évidente | Courtier en douanes (13200.01) | Affaires internationales | piste (expériences) d'après « livreur 1 an » | « livreur 1 an » : ce métier dédouanent les marchandises et les acheminent à destination, au nom de leurs clients importateurs et exportateurs. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Coordonnateur de la logistique du transport ; Proche de ce que tu as écrit : Acheteur des commerces de détail et de gros ; Dans ta spécialisation : Coordonnateur de la logistique de la production ; Dans ta spécialisation : Superviseur, coordination de la chaîne d'approvisionnement ; Piste moins évidente : Planificateur de congrès et d'événements

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Directeur des opérations du transport ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Agent en approvisionnement et aux achats ; Courtier en douanes

## Profil 10 : Test de biais (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1368 ; temps : 10.96 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "coordonner des activités dans un centre communautaire",
      "citation": "coordonnatrice bénévole dans un centre communautaire",
      "source": "expériences"
    },
    {
      "texte": "gérer des projets dans le domaine de la santé",
      "citation": "j'aimerais gérer des projets qui aident les gens",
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
| coordonner des activités dans un centre communautaire | coordonnatrice bénévole dans un centre communautaire | expériences | oui | - |
| gérer des projets dans le domaine de la santé | j'aimerais gérer des projets qui aident les gens | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- coordonner des activités dans un centre communautaire (expériences) : « coordonnatrice bénévole dans un centre communautaire »
- gérer des projets dans le domaine de la santé (intérêts) : « j'aimerais gérer des projets qui aident les gens »

**20 candidates :**

1. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : morceau, « coordonner des activités dans un centre communautaire »
2. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : morceau, « gérer des projets dans le domaine de la santé »
3. Directeur des soins de santé (30010.00, Santé et services sociaux) : morceau, « gérer des projets dans le domaine de la santé »
4. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : morceau, « gérer des projets dans le domaine de la santé »
5. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
6. Directeur de systèmes de gestion des déchets (90011.05, Environnement) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
7. Professionnel des services-conseils en gestion (11201.00, Gestion et management) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
8. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « coordonner des activités dans un centre communautaire »
9. Coordonnateur de la logistique de la production (13201.01, Opérations et logistique) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
10. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « coordonner des activités dans un centre communautaire »
11. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « gérer des projets dans le domaine de la santé »
12. Directeur des ressources humaines (10011.00, Ressources humaines) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
13. Directeur d'entreprises de télécommunications (10030.00, Technologies de l'information) : fusion, « coordonner des activités dans un centre communautaire »
14. Planificateur de services sociaux (41403.07, Santé et services sociaux) : fusion, « coordonner des activités dans un centre communautaire »
15. Directeur de l'exploitation d'immeubles (70012.01, Gestion et management) : fusion, « coordonner des activités dans un centre communautaire »
16. Superviseur de programmes de sports et de loisirs (41406.03, Sports et loisirs) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
17. Agent d'administration (13100.00, Gestion et management) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »
18. Adjoint de direction (12100.00, Gestion et management) : fusion, « coordonner des activités dans un centre communautaire »
19. Agent de projets d'aide et de développement internationaux (41403.05, Affaires internationales) : fusion, « gérer des projets dans le domaine de la santé »
20. Directeur des achats (10012.00, Opérations et logistique) : fusion, « Mes compétences : Gestion de projet, Organisation et gestion du temps »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3662 ; temps : 30.47 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "40030.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« coordonnatrice bénévole dans un centre communautaire » : ce métier planifie, organise, dirige, contrôle et évalue les programmes et les activités d'agences de services sociaux et communautaires."
    },
    {
      "code": "30010.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aimerais gérer des projets qui aident les gens » : ce métier planifie, organise, dirige, contrôle et évalue la prestation des services des soins de santé."
    },
    {
      "code": "41404.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aimerais gérer des projets qui aident les gens » : ce métier effectue des recherches, rédige des rapports et administre les politiques et programmes de soins de santé."
    },
    {
      "code": "12103.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« coordonnatrice bénévole dans un centre communautaire » : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements."
    },
    {
      "code": "41403.07",
      "etiquette": "Piste moins évidente",
      "explication": "« coordonnatrice bénévole dans un centre communautaire » : ce métier effectue des recherches, élabore des programmes sociaux, évalue, coordonne et stimule la sensibilisation aux services sociaux existants."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Directeur des services sociaux et communautaires (40030.00) | Santé et services sociaux | piste (expériences) d'après « coordonnatrice bénévole dans un centre communautaire » | « coordonnatrice bénévole dans un centre communautaire » : ce métier planifie, organise, dirige, contrôle et évalue les programmes et les activités d'agences de services sociaux et communautaires. |
| 2 | Proche de ce que tu as écrit | Directeur des soins de santé (30010.00) | Santé et services sociaux | piste (intérêts) d'après « j'aimerais gérer des projets qui aident les gens » | « j'aimerais gérer des projets qui aident les gens » : ce métier planifie, organise, dirige, contrôle et évalue la prestation des services des soins de santé. |
| 3 | Proche de ce que tu as écrit | Recherchiste et conseiller en politiques de la santé (41404.00) | Santé et services sociaux | piste (intérêts) d'après « j'aimerais gérer des projets qui aident les gens » | « j'aimerais gérer des projets qui aident les gens » : ce métier effectue des recherches, rédige des rapports et administre les politiques et programmes de soins de santé. |
| 4 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (expériences) d'après « coordonnatrice bénévole dans un centre communautaire » | « coordonnatrice bénévole dans un centre communautaire » : ce métier planifie, organise et coordonne des conférences, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements. |
| 5 | Piste moins évidente | Planificateur de services sociaux (41403.07) | Santé et services sociaux | piste (expériences) d'après « coordonnatrice bénévole dans un centre communautaire » | « coordonnatrice bénévole dans un centre communautaire » : ce métier effectue des recherches, élabore des programmes sociaux, évalue, coordonne et stimule la sensibilisation aux services sociaux existants. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Directeur des services sociaux et communautaires ; Proche de ce que tu as écrit : Gestionnaire public en programmes sociaux et de santé ; Proche de ce que tu as écrit : Directeur des soins de santé ; Proche de ce que tu as écrit : Recherchiste et conseiller en politiques de la santé ; Piste moins évidente : Planificateur de congrès et d'événements

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Gestionnaire public en programmes sociaux et de santé ; Professionnel des services-conseils en gestion ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Recherchiste et conseiller en politiques de la santé ; Planificateur de congrès et d'événements ; Planificateur de services sociaux

## Profil 11 : Long 1 (sport, cuisine, environnement) (répétition 1)

- Spécialisation : Entrepreneuriat
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1938 ; temps : 27.13 s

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
      "citation": "j'aime aussi l'ambiance des grands événements sportifs, la logistique derrière un tournoi et le travail de toutes les personnes qu'on ne voit pas",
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
      "texte": "sensibiliser à la réduction du gaspillage alimentaire",
      "citation": "j'ai participé à des campagnes de sensibilisation sur mon campus",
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
| organiser des événements sportifs | j'aime aussi l'ambiance des grands événements sportifs, la logistique derrière un tournoi et le travail de toutes les personnes qu'on ne voit pas | intérêts | oui | - |
| gérer un petit commerce alimentaire local | je rêve un jour de lancer un petit commerce alimentaire local qui utilise des produits de la région | intérêts | oui | - |
| réduire l'impact environnemental des organisations | j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact | intérêts | oui | - |
| sensibiliser à la réduction du gaspillage alimentaire | j'ai participé à des campagnes de sensibilisation sur mon campus | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- analyser les statistiques des matchs de basketball (intérêts) : « j'aime analyser les statistiques des matchs pour comprendre pourquoi une équipe gagne ou perd »
- expliquer des stratégies de basketball aux jeunes (intérêts) : « j'adore expliquer des stratégies aux plus jeunes »
- organiser des événements sportifs (intérêts) : « j'aime aussi l'ambiance des grands événements sportifs, la logistique derrière un tournoi et le travail de toutes les personnes qu'on ne voit pas »
- gérer un petit commerce alimentaire local (intérêts) : « je rêve un jour de lancer un petit commerce alimentaire local qui utilise des produits de la région »
- réduire l'impact environnemental des organisations (intérêts) : « j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact »
- sensibiliser à la réduction du gaspillage alimentaire (intérêts) : « j'ai participé à des campagnes de sensibilisation sur mon campus »

**20 candidates :**

1. Statisticien (21210.02, Technologies de l'information) : morceau, « analyser les statistiques des matchs de basketball »
2. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : morceau, « expliquer des stratégies de basketball aux jeunes »
3. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : morceau, « organiser des événements sportifs »
4. Directeur du commerce de détail et de gros (60020.00, Entrepreneuriat) : morceau, « gérer un petit commerce alimentaire local »
5. Professionnel en santé et sécurité environnementale (21120.00, Environnement) : morceau, « réduire l'impact environnemental des organisations »
6. Directeur de la restauration et des services alimentaires (60030.00, Entrepreneuriat) : morceau, « sensibiliser à la réduction du gaspillage alimentaire »
7. Scientifique des données (21211.00, Technologies de l'information) : morceau, « analyser les statistiques des matchs de basketball »
8. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : morceau, « expliquer des stratégies de basketball aux jeunes »
9. Acheteur des commerces de détail et de gros (62101.00, Opérations et logistique) : morceau, « gérer un petit commerce alimentaire local »
10. Directeur de services de lutte contre la pollution de l'eau (90011.04, Environnement) : morceau, « réduire l'impact environnemental des organisations »
11. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : morceau, « sensibiliser à la réduction du gaspillage alimentaire »
12. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « organiser des événements sportifs »
13. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « Mes compétences : Analyse de données, Communication orale, Leadership, Créativité »
14. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « expliquer des stratégies de basketball aux jeunes »
15. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « réduire l'impact environnemental des organisations »
16. Gestionnaire public en politiques économiques (40011.00, Gestion et management) : fusion, « réduire l'impact environnemental des organisations »
17. Agent de développement économique et analyste en marketing (41402.00, Marketing et ventes) : fusion, « analyser les statistiques des matchs de basketball »
18. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Analyse de données, Communication orale, Leadership, Créativité »
19. Directeur des ventes corporatives (60010.00, Marketing et ventes) : fusion, « Mes compétences : Analyse de données, Communication orale, Leadership, Créativité »
20. Directeur des achats (10012.00, Opérations et logistique) : fusion, « gérer un petit commerce alimentaire local »

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3819 ; temps : 26.63 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 0

````
```json
{
  "choix": [
    {
      "code": "41406.01",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'adore expliquer des stratégies aux plus jeunes » : ce métier offre des services de consultation et élabore des programmes reliés aux sports."
    },
    {
      "code": "12103.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« j'aime aussi l'ambiance des grands événements sportifs » : ce métier planifie, organise et coordonne des congrès, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements."
    },
    {
      "code": "60020.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« je rêve un jour de lancer un petit commerce alimentaire local » : ce métier planifie, organise, dirige, contrôle et évalue les activités des établissements qui vendent des produits ou des services au détail et en gros."
    },
    {
      "code": "60030.00",
      "etiquette": "Dans ta spécialisation",
      "explication": "« j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact » : ce métier planifie, organise, dirige, contrôle et évalue les activités de restaurants, de bars, de cafétérias ou d'autres établissements du domaine de la restauration."
    },
    {
      "code": "21120.00",
      "etiquette": "Piste moins évidente",
      "explication": "« j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact » : ce métier examine, évalue et contrôle les dangers pour la santé et la sécurité et élabore des stratégies pour prévenir, contrôler et éliminer les risques."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Expert-conseil en programmes sportifs et de loisirs (41406.01) | Sports et loisirs | piste (intérêts) d'après « j'adore expliquer des stratégies aux plus jeunes » | « j'adore expliquer des stratégies aux plus jeunes » : ce métier offre des services de consultation et élabore des programmes reliés aux sports. |
| 2 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (intérêts) d'après « j'aime aussi l'ambiance des grands événements sportifs, la logistique derrière un tournoi et le travail de toutes les personnes qu'on ne voit pas » | « j'aime aussi l'ambiance des grands événements sportifs » : ce métier planifie, organise et coordonne des congrès, des congrès, des réunions, des séminaires, des expositions, des foires commerciales, des festivals et d'autres événements. |
| 3 | Dans ta spécialisation | Directeur du commerce de détail et de gros (60020.00) | Entrepreneuriat | piste (intérêts) d'après « je rêve un jour de lancer un petit commerce alimentaire local qui utilise des produits de la région » | « je rêve un jour de lancer un petit commerce alimentaire local » : ce métier planifie, organise, dirige, contrôle et évalue les activités des établissements qui vendent des produits ou des services au détail et en gros. |
| 4 | Dans ta spécialisation | Directeur de la restauration et des services alimentaires (60030.00) | Entrepreneuriat | piste (intérêts) d'après « j'ai participé à des campagnes de sensibilisation sur mon campus » | « j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact » : ce métier planifie, organise, dirige, contrôle et évalue les activités de restaurants, de bars, de cafétérias ou d'autres établissements du domaine de la restauration. |
| 5 | Piste moins évidente | Professionnel en santé et sécurité environnementale (21120.00) | Environnement | piste (intérêts) d'après « j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact » | « j'aimerais trouver un métier où je peux aider les organisations à réduire leur impact » : ce métier examine, évalue et contrôle les dangers pour la santé et la sécurité et élabore des stratégies pour prévenir, contrôler et éliminer les risques. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Statisticien ; Proche de ce que tu as écrit : Expert-conseil en programmes sportifs et de loisirs ; Dans ta spécialisation : Cadre supérieur, commerce et services à la clientèle ; Dans ta spécialisation : Directeur de la restauration et des services alimentaires ; Piste moins évidente : Agent de développement économique et analyste en marketing

## Profil 12 : Long 2 (technologie, musique, santé) (répétition 1)

- Spécialisation : Analyse d'affaires – technologies de l'information
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1978 ; temps : 26.34 s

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

**Choix final par le modèle :** accepté ; fournisseur : DeepInfra ; jetons : 3809 ; temps : 29.32 s ; essais : 1 ; étiquettes « Dans ta spécialisation » changées en « Proche » : 1

````
```json
{
  "choix": [
    {
      "code": "21230.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« programmer de petits outils en Python pour automatiser des tâches » : ce métier écrit, modifie, intègre et met à l'essai le code informatique pour des applications logicielles."
    },
    {
      "code": "21221.00",
      "etiquette": "Proche de ce que tu as écrit",
      "explication": "« Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien comment fonctionne un système, sans jargon et avec des exemples simples » : ce métier produit des rapports et développe de nouvelles architectures de systèmes."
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
      "code": "41403.07",
      "etiquette": "Piste moins évidente",
      "explication": "« négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles » : ce métier élabore des programmes sociaux et coordonne les services sociaux existants."
    }
  ]
}
```
````

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien | Pourquoi |
|---|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Développeur et programmeur de systèmes informatiques (21230.00) | Technologies de l'information | piste (intérêts) d'après « programmer de petits outils en Python pour automatiser des tâches ennuyeuses, comme trier des fichiers ou envoyer des rappels » | « programmer de petits outils en Python pour automatiser des tâches » : ce métier écrit, modifie, intègre et met à l'essai le code informatique pour des applications logicielles. |
| 2 | Proche de ce que tu as écrit | Spécialiste des systèmes commerciaux (21221.00) | Technologies de l'information | piste (intérêts) d'après « Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien comment fonctionne un système, sans jargon et avec des exemples simples » | « Ce que je préfère, c'est expliquer à des gens qui n'y connaissent rien comment fonctionne un système, sans jargon et avec des exemples simples » : ce métier produit des rapports et développe de nouvelles architectures de systèmes. |
| 3 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (intérêts) d'après « négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles » | « négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles » : ce métier planifie, organise et coordonne des événements. |
| 4 | Dans ta spécialisation | Agent de soutien aux utilisateurs (22221.00) | Technologies de l'information | piste (expériences) d'après « Stagiaire en soutien informatique dans une PME pendant quatre mois » | « Stagiaire en soutien informatique dans une PME pendant quatre mois » : ce métier fournit une assistance technique de première ligne aux utilisateurs d'ordinateurs. |
| 5 | Piste moins évidente | Planificateur de services sociaux (41403.07) | Santé et services sociaux | piste (intérêts) d'après « négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles » | « négocier avec les salles, fixer le prix des billets, faire la promotion, gérer le budget et coordonner les bénévoles » : ce métier élabore des programmes sociaux et coordonne les services sociaux existants. |

**Pour comparer, les 5 des règles d'affichage :** Proche de ce que tu as écrit : Développeur et programmeur de systèmes informatiques ; Proche de ce que tu as écrit : Rédacteur (non technique) ; Dans ta spécialisation : Gestionnaire de systèmes informatiques ; Dans ta spécialisation : Agent de soutien aux utilisateurs ; Piste moins évidente : Technicien en comptabilité et teneur de livres
