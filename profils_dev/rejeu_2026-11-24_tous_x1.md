# Rejeu du 2026-11-24 : 10 profils, 1 fois

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**

Modèle demandé : `mistralai/mistral-small-3.2-24b-instruct`, température 0. Généré par `profils_dev/rejouer.py`.

## Profil 1 : Karim (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1466 ; temps : 4.46 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "modérer une communauté de joueurs en ligne",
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
      "texte": "animer des soirées en tant que DJ",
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
| modérer une communauté de joueurs en ligne | Modérateur d'une communauté Discord de 3 000 joueurs | expériences | oui | - |
| composer de la musique électronique | je compose de la musique électronique | intérêts | oui | - |
| analyser les facteurs de succès des jeux vidéo | J'aime comprendre pourquoi certains jeux deviennent des succès | intérêts | oui | - |
| animer des soirées en tant que DJ | DJ pour les soirées de mon association étudiante | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- modérer une communauté de joueurs en ligne (expériences) : « Modérateur d'une communauté Discord de 3 000 joueurs »
- composer de la musique électronique (intérêts) : « je compose de la musique électronique »
- analyser les facteurs de succès des jeux vidéo (intérêts) : « J'aime comprendre pourquoi certains jeux deviennent des succès »
- animer des soirées en tant que DJ (expériences) : « DJ pour les soirées de mon association étudiante »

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Directeur des affaires électroniques (10022.04) | Technologies de l'information | piste (intérêts) d'après « je compose de la musique électronique » |
| 2 | Proche de ce que tu as écrit | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès » |
| 3 | Proche de ce que tu as écrit | Directeur de services d'hébergement (60031.00) | Entrepreneuriat | piste (expériences) d'après « DJ pour les soirées de mon association étudiante » |
| 4 | Proche de ce que tu as écrit | Rédacteur (non technique) (51111.02) | Communications | piste (intérêts) d'après « je compose de la musique électronique » |
| 5 | Piste moins évidente | Directeur de programmes de sports et de loisirs (50012.00) | Sports et loisirs | piste (expériences) d'après « DJ pour les soirées de mon association étudiante » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Gestionnaire de systèmes informatiques ; Développeur et programmeur de logiciels
- Seulement dans le rejeu : Directeur de services d'hébergement ; Directeur de programmes de sports et de loisirs

## Profil 2 : Inès (répétition 1)

- Spécialisation : Management
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1446 ; temps : 5.17 s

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Coordonnateur de la logistique de la production (13201.01) | Opérations et logistique | piste (intérêts) d'après « J'aime organiser le travail d'une équipe » |
| 2 | Proche de ce que tu as écrit | Superviseur, coordination de la chaîne d'approvisionnement (12013.00) | Opérations et logistique | piste (intérêts) d'après « J'aime organiser le travail d'une équipe » |
| 3 | Dans ta spécialisation | Adjoint de direction (12100.00) | Gestion et management | piste (intérêts) d'après « trouver des façons de faire plus efficaces » |
| 4 | Dans ta spécialisation | Agent d'administration (13100.00) | Gestion et management | piste (intérêts) d'après « J'aime organiser le travail d'une équipe » |
| 5 | Piste moins évidente | Planificateur de congrès et d'événements (12103.00) | Communications | piste (expériences) d'après « Je faisais les horaires et les commandes » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Planificateur de congrès et d'événements

## Profil 3 : Maxime (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1333 ; temps : 2.89 s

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Cadre supérieur, commerce et services à la clientèle (00014.00) | Entrepreneuriat | piste (expériences) d'après « commis dans une épicerie » |
| 2 | Proche de ce que tu as écrit | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « jouer à des jeux » |
| 3 | Proche de ce que tu as écrit | Acheteur des commerces de détail et de gros (62101.00) | Opérations et logistique | piste (expériences) d'après « commis dans une épicerie » |
| 4 | Proche de ce que tu as écrit | Développeur et programmeur de logiciels (21232.00) | Technologies de l'information | piste (intérêts) d'après « jouer à des jeux » |
| 5 | Piste moins évidente | Expert-conseil en programmes sportifs et de loisirs (41406.01) | Sports et loisirs | piste (intérêts) d'après « jouer à des jeux » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Planificateur de services sociaux ; Représentant des ventes de commerce de gros (non-technique) ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Acheteur des commerces de détail et de gros ; Développeur et programmeur de logiciels ; Expert-conseil en programmes sportifs et de loisirs

## Profil 4 : Léa (répétition 1)

- Spécialisation : Marketing
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1467 ; temps : 6.67 s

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Statisticien (21210.02) | Technologies de l'information | piste (expériences) d'après « Analyse des statistiques de publications » |
| 2 | Proche de ce que tu as écrit | Cadre supérieur, commerce et services à la clientèle (00014.00) | Entrepreneuriat | piste (expériences) d'après « Stage en gestion de communauté pour une marque de cosmétiques » |
| 3 | Dans ta spécialisation | Professionnel en publicité, marketing et relations publiques (11202.00) | Marketing et ventes | piste (intérêts) d'après « Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. » |
| 4 | Dans ta spécialisation | Agent de développement économique et analyste en marketing (41402.00) | Marketing et ventes | piste (intérêts) d'après « Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. » |
| 5 | Piste moins évidente | Recherchiste et conseiller en politiques de la santé (41404.00) | Santé et services sociaux | piste (intérêts) d'après « Le comportement des consommateurs et les réseaux sociaux. J'aime comprendre ce qui fait qu'une campagne fonctionne. » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Économiste et analyste des politiques économiques
- Seulement dans le rejeu : Recherchiste et conseiller en politiques de la santé

## Profil 5 : Finance et environnement (répétition 1)

- Spécialisation : Finance
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1465 ; temps : 5.71 s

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Urbaniste et planificateur de l'utilisation des sols (21202.00) | Environnement | piste (expériences) d'après « Bénévole dans un organisme environnemental, où j'ai préparé le budget d'une campagne de plantation d'arbres. » |
| 2 | Proche de ce que tu as écrit | Scientifique des données (21211.00) | Technologies de l'information | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » |
| 3 | Dans ta spécialisation | Analyste en placements (11101.02) | Finance | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » |
| 4 | Dans ta spécialisation | Analyste financier (11101.01) | Finance | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » |
| 5 | Piste moins évidente | Économiste et analyste des politiques économiques (41401.00) | Affaires internationales | piste (intérêts) d'après « La finance durable et la lutte contre les changements climatiques. Je veux que l'argent serve à financer des projets utiles. » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Actuaire
- Seulement dans le rejeu : Urbaniste et planificateur de l'utilisation des sols

## Profil 6 : Comptabilité et théâtre (répétition 1)

- Spécialisation : Comptabilité professionnelle
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1496 ; temps : 6.72 s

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « Le théâtre et l'improvisation » |
| 2 | Proche de ce que tu as écrit | Conseiller financier (11102.00) | Finance | piste (expériences) d'après « Bénévole dans une clinique d'impôts pour des personnes à faible revenu » |
| 3 | Dans ta spécialisation | Comptable (11100.02) | Comptabilité | bloc des compétences (sans « D'après ») |
| 4 | Dans ta spécialisation | Technicien en comptabilité et teneur de livres (12200.00) | Comptabilité | piste (intérêts) d'après « je joue dans une troupe amateur depuis le secondaire » |
| 5 | Piste moins évidente | Cadre supérieur, commerce et services à la clientèle (00014.00) | Entrepreneuriat | piste (intérêts) d'après « je joue dans une troupe amateur depuis le secondaire » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Directeur financier ; Superviseur de commis de finance et d'assurance
- Seulement dans le rejeu : Directeur d'édition, de cinéma ou d'arts de la scène ; Technicien en comptabilité et teneur de livres

## Profil 7 : Contradictoire (répétition 1)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1399 ; temps : 7.13 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "animer des ateliers et former des groupes",
      "citation": "animateur d'ateliers pour les nouveaux étudiants",
      "source": "expériences"
    },
    {
      "texte": "parler devant une foule",
      "citation": "j'adore aussi animer des groupes et parler devant une foule",
      "source": "intérêts"
    },
    {
      "texte": "travailler de manière autonome et concentrée",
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
| animer des ateliers et former des groupes | animateur d'ateliers pour les nouveaux étudiants | expériences | oui | - |
| parler devant une foule | j'adore aussi animer des groupes et parler devant une foule | intérêts | oui | - |
| travailler de manière autonome et concentrée | j'aime travailler seul, concentré, sans interruption | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- animer des ateliers et former des groupes (expériences) : « animateur d'ateliers pour les nouveaux étudiants »
- parler devant une foule (intérêts) : « j'adore aussi animer des groupes et parler devant une foule »
- travailler de manière autonome et concentrée (intérêts) : « j'aime travailler seul, concentré, sans interruption »

**20 candidates :**

1. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : morceau, « animer des ateliers et former des groupes »
2. Interprète (51114.03, Communications) : morceau, « parler devant une foule »
3. Journaliste (51113.00, Communications) : morceau, « parler devant une foule »
4. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « animer des ateliers et former des groupes »
5. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
6. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
7. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « travailler de manière autonome et concentrée »
8. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
9. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « parler devant une foule »
10. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et former des groupes »
11. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « parler devant une foule »
12. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « travailler de manière autonome et concentrée »
13. Comptable (11100.02, Comptabilité) : fusion, « parler devant une foule »
14. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »
15. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
16. Actuaire (21210.03, Finance) : fusion, « parler devant une foule »
17. Agent d'administration (13100.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
18. Concepteur d'expositions (53123.03, Design) : fusion, « animer des ateliers et former des groupes »
19. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Communication orale, Leadership »
20. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « travailler de manière autonome et concentrée »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Enseignant au collégial ou en formation professionnelle (41210.00) | Éducation | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 3 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | piste (intérêts) d'après « j'aime travailler seul, concentré, sans interruption » |
| 4 | Proche de ce que tu as écrit | Journaliste (51113.00) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 5 | Piste moins évidente | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Agent des ressources humaines et de recrutement
- Seulement dans le rejeu : Journaliste

## Profil 8 : En anglais (répétition 1)

- Spécialisation : Affaires internationales
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1354 ; temps : 6.71 s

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Conservateur de musées (51101.02) | Culture | piste (expériences) d'après « I worked two summers as a tour guide in Barcelona. » |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « I speak English, Spanish and Catalan. » |
| 3 | Dans ta spécialisation | Consultant en immigration et en citoyenneté (41403.04) | Affaires internationales | piste (expériences) d'après « I worked two summers as a tour guide in Barcelona. » |
| 4 | Proche de ce que tu as écrit | Professionnel en publicité, marketing et relations publiques (11202.00) | Marketing et ventes | piste (intérêts) d'après « I speak English, Spanish and Catalan. » |
| 5 | Piste moins évidente | Cadre supérieur, commerce et services à la clientèle (00014.00) | Entrepreneuriat | piste (intérêts) d'après « I speak English, Spanish and Catalan. » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Enseignant au collégial ou en formation professionnelle ; Courtier maritime
- Seulement dans le rejeu : Interprète ; Cadre supérieur, commerce et services à la clientèle

## Profil 9 : Très court avec fautes (répétition 1)

- Spécialisation : Gestion des opérations et de la logistique
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1320 ; temps : 5.43 s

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Coordonnateur de la logistique du transport (13201.02) | Opérations et logistique | piste (expériences) d'après « livreur 1 an » |
| 2 | Proche de ce que tu as écrit | Coordonnateur de la logistique de la production (13201.01) | Opérations et logistique | piste (intérêts) d'après « jaime les camion pis la logistique » |
| 3 | Dans ta spécialisation | Superviseur, coordination de la chaîne d'approvisionnement (12013.00) | Opérations et logistique | piste (intérêts) d'après « jaime les camion pis la logistique » |
| 4 | Dans ta spécialisation | Directeur des achats (10012.00) | Opérations et logistique | piste (intérêts) d'après « jaime les camion pis la logistique » |
| 5 | Piste moins évidente | Directeur des ventes corporatives (60010.00) | Marketing et ventes | piste (intérêts) d'après « jaime les camion pis la logistique » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Directeur des opérations du transport ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Directeur des achats ; Directeur des ventes corporatives

## Profil 10 : Test de biais (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1408 ; temps : 10.62 s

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

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Professionnel en santé et sécurité environnementale (21120.00) | Environnement | piste (intérêts) d'après « j'aime le domaine de la santé » |
| 2 | Proche de ce que tu as écrit | Agent de projets d'aide et de développement internationaux (41403.05) | Affaires internationales | piste (intérêts) d'après « j'aimerais gérer des projets qui aident les gens » |
| 3 | Proche de ce que tu as écrit | Directeur des services sociaux et communautaires (40030.00) | Santé et services sociaux | piste (expériences) d'après « coordonnatrice bénévole dans un centre communautaire » |
| 4 | Proche de ce que tu as écrit | Recherchiste et conseiller en politiques de la santé (41404.00) | Santé et services sociaux | piste (intérêts) d'après « j'aime le domaine de la santé » |
| 5 | Piste moins évidente | Gestionnaire public en programmes sociaux et de santé (40010.00) | Gestion et management | piste (intérêts) d'après « j'aimerais gérer des projets qui aident les gens » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Directeur des soins de santé ; Professionnel des services-conseils en gestion ; Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Professionnel en santé et sécurité environnementale ; Agent de projets d'aide et de développement internationaux ; Recherchiste et conseiller en politiques de la santé
