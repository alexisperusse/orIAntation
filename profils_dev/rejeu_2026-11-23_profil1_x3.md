# Rejeu du 2026-11-23 : profil 1, 3 fois

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**

Modèle demandé : `mistralai/mistral-small-3.2-24b-instruct`, température 0. Généré par `profils_dev/rejouer.py`.

## Stabilité entre les répétitions

| Profil | Répétitions | Réponses brutes différentes | Découpages (pistes) différents | Jeux de 5 cartes différents | Fournisseurs | Plan B |
|---|---|---|---|---|---|---|
| 1 | 3 | 3 | 3 | 3 | DeepInfra, DeepInfra, DeepInfra | 0 |

## Profil 1 : Karim (répétition 1)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1085 ; temps : 3.29 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "modérer des communautés en ligne",
      "citation": "Modérateur d'une communauté Discord de 3 000 joueurs",
      "source": "expériences"
    },
    {
      "texte": "composer de la musique électronique",
      "citation": "je compose de la musique électronique",
      "source": "intérêts"
    },
    {
      "texte": "analyser les tendances des jeux vidéo",
      "citation": "J'aime comprendre pourquoi certains jeux deviennent des succès",
      "source": "intérêts"
    },
    {
      "texte": "programmer des jeux vidéo",
      "citation": "Programmation ou outils numériques",
      "source": "compétences"
    },
    {
      "texte": "organiser des événements musicaux",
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
| modérer des communautés en ligne | Modérateur d'une communauté Discord de 3 000 joueurs | expériences | oui | - |
| composer de la musique électronique | je compose de la musique électronique | intérêts | oui | - |
| analyser les tendances des jeux vidéo | J'aime comprendre pourquoi certains jeux deviennent des succès | intérêts | oui | - |
| programmer des jeux vidéo | Programmation ou outils numériques | compétences | oui | - |
| organiser des événements musicaux | DJ pour les soirées de mon association étudiante | expériences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- modérer des communautés en ligne (expériences) : « Modérateur d'une communauté Discord de 3 000 joueurs »
- composer de la musique électronique (intérêts) : « je compose de la musique électronique »
- analyser les tendances des jeux vidéo (intérêts) : « J'aime comprendre pourquoi certains jeux deviennent des succès »
- programmer des jeux vidéo (compétences) : « Programmation ou outils numériques »
- organiser des événements musicaux (expériences) : « DJ pour les soirées de mon association étudiante »

**20 candidates :**

1. Rédacteur (non technique) (51111.02, Communications) : morceau, « modérer des communautés en ligne »
2. Directeur des affaires électroniques (10022.04, Technologies de l'information) : morceau, « composer de la musique électronique »
3. Scientifique des données (21211.00, Technologies de l'information) : morceau, « analyser les tendances des jeux vidéo »
4. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : morceau, « programmer des jeux vidéo »
5. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « organiser des événements musicaux »
6. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : morceau, « modérer des communautés en ligne »
7. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : morceau, « analyser les tendances des jeux vidéo »
8. Développeur et programmeur de systèmes informatiques (21230.00, Technologies de l'information) : morceau, « composer de la musique électronique »
9. Analyste en placements (11101.02, Finance) : morceau, « analyser les tendances des jeux vidéo »
10. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « organiser des événements musicaux »
11. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : fusion, « modérer des communautés en ligne »
12. Développeur et programmeur Web (21234.00, Technologies de l'information) : fusion, « programmer des jeux vidéo »
13. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « composer de la musique électronique »
14. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « organiser des événements musicaux »
15. Spécialiste de la cybersécurité (21220.00, Technologies de l'information) : fusion, « modérer des communautés en ligne »
16. Concepteur de sites Web (21233.00, Technologies de l'information) : fusion, « composer de la musique électronique »
17. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « Mes compétences : Créativité, Communication orale, Programmation ou outils numériques »
18. Designer graphique (52120.01, Design) : fusion, « programmer des jeux vidéo »
19. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « analyser les tendances des jeux vidéo »
20. Recherchiste et conseiller en politiques de la santé (41404.00, Santé et services sociaux) : fusion, « organiser des événements musicaux »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Rédacteur (non technique) (51111.02) | Communications | piste (expériences) d'après « Modérateur d'une communauté Discord de 3 000 joueurs » |
| 2 | Proche de ce que tu as écrit | Directeur des affaires électroniques (10022.04) | Technologies de l'information | piste (intérêts) d'après « je compose de la musique électronique » |
| 3 | Proche de ce que tu as écrit | Scientifique des données (21211.00) | Technologies de l'information | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès » |
| 4 | Proche de ce que tu as écrit | Développeur et programmeur de logiciels (21232.00) | Technologies de l'information | piste (compétences) d'après « Programmation ou outils numériques » |
| 5 | Piste moins évidente | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Gestionnaire de systèmes informatiques
- Seulement dans le rejeu : Scientifique des données

## Profil 1 : Karim (répétition 2)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1050 ; temps : 4.44 s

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
      "citation": "compose de la musique électronique",
      "source": "intérêts"
    },
    {
      "texte": "analyser les facteurs de succès des jeux vidéo",
      "citation": "J'aime comprendre pourquoi certains jeux deviennent des succès",
      "source": "intérêts"
    },
    {
      "texte": "programmer des outils pour les jeux vidéo",
      "citation": "Programmation ou outils numériques",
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
| modérer des communautés de joueurs en ligne | Modérateur d'une communauté Discord de 3 000 joueurs | expériences | oui | - |
| composer de la musique électronique | compose de la musique électronique | intérêts | oui | - |
| analyser les facteurs de succès des jeux vidéo | J'aime comprendre pourquoi certains jeux deviennent des succès | intérêts | oui | - |
| programmer des outils pour les jeux vidéo | Programmation ou outils numériques | compétences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- modérer des communautés de joueurs en ligne (expériences) : « Modérateur d'une communauté Discord de 3 000 joueurs »
- composer de la musique électronique (intérêts) : « compose de la musique électronique »
- analyser les facteurs de succès des jeux vidéo (intérêts) : « J'aime comprendre pourquoi certains jeux deviennent des succès »
- programmer des outils pour les jeux vidéo (compétences) : « Programmation ou outils numériques »

**20 candidates :**

1. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : morceau, « modérer des communautés de joueurs en ligne »
2. Directeur des affaires électroniques (10022.04, Technologies de l'information) : morceau, « composer de la musique électronique »
3. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : morceau, « analyser les facteurs de succès des jeux vidéo »
4. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : morceau, « programmer des outils pour les jeux vidéo »
5. Rédacteur (non technique) (51111.02, Communications) : morceau, « composer de la musique électronique »
6. Développeur et programmeur de systèmes informatiques (21230.00, Technologies de l'information) : morceau, « programmer des outils pour les jeux vidéo »
7. Développeur et programmeur Web (21234.00, Technologies de l'information) : fusion, « programmer des outils pour les jeux vidéo »
8. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « programmer des outils pour les jeux vidéo »
9. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « composer de la musique électronique »
10. Spécialiste de la cybersécurité (21220.00, Technologies de l'information) : fusion, « composer de la musique électronique »
11. Concepteur de sites Web (21233.00, Technologies de l'information) : fusion, « composer de la musique électronique »
12. Scientifique des données (21211.00, Technologies de l'information) : fusion, « analyser les facteurs de succès des jeux vidéo »
13. Designer graphique (52120.01, Design) : fusion, « programmer des outils pour les jeux vidéo »
14. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « analyser les facteurs de succès des jeux vidéo »
15. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « programmer des outils pour les jeux vidéo »
16. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « programmer des outils pour les jeux vidéo »
17. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « modérer des communautés de joueurs en ligne »
18. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « composer de la musique électronique »
19. Réviseur, rédacteur-réviseur ou chef des nouvelles (51110.00, Communications) : fusion, « modérer des communautés de joueurs en ligne »
20. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « programmer des outils pour les jeux vidéo »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Gestionnaire de systèmes informatiques (20012.00) | Technologies de l'information | piste (expériences) d'après « Modérateur d'une communauté Discord de 3 000 joueurs » |
| 2 | Proche de ce que tu as écrit | Directeur des affaires électroniques (10022.04) | Technologies de l'information | piste (intérêts) d'après « compose de la musique électronique » |
| 3 | Proche de ce que tu as écrit | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès » |
| 4 | Proche de ce que tu as écrit | Développeur et programmeur de logiciels (21232.00) | Technologies de l'information | piste (compétences) d'après « Programmation ou outils numériques » |
| 5 | Piste moins évidente | Rédacteur (non technique) (51111.02) | Communications | bloc des compétences (sans « D'après ») |

**Comparaison avec le navigateur :** mêmes 5 professions : oui ; même ordre : oui.

## Profil 1 : Karim (répétition 3)

- Spécialisation : Je ne sais pas encore
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 1051 ; temps : 3.84 s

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
      "citation": "compose de la musique électronique",
      "source": "intérêts"
    },
    {
      "texte": "analyser les tendances des jeux vidéo",
      "citation": "J'aime comprendre pourquoi certains jeux deviennent des succès",
      "source": "intérêts"
    },
    {
      "texte": "programmer des outils numériques pour les jeux vidéo",
      "citation": "Programmation ou outils numériques",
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
| modérer des communautés de joueurs en ligne | Modérateur d'une communauté Discord de 3 000 joueurs | expériences | oui | - |
| composer de la musique électronique | compose de la musique électronique | intérêts | oui | - |
| analyser les tendances des jeux vidéo | J'aime comprendre pourquoi certains jeux deviennent des succès | intérêts | oui | - |
| programmer des outils numériques pour les jeux vidéo | Programmation ou outils numériques | compétences | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- modérer des communautés de joueurs en ligne (expériences) : « Modérateur d'une communauté Discord de 3 000 joueurs »
- composer de la musique électronique (intérêts) : « compose de la musique électronique »
- analyser les tendances des jeux vidéo (intérêts) : « J'aime comprendre pourquoi certains jeux deviennent des succès »
- programmer des outils numériques pour les jeux vidéo (compétences) : « Programmation ou outils numériques »

**20 candidates :**

1. Gestionnaire de systèmes informatiques (20012.00, Technologies de l'information) : morceau, « modérer des communautés de joueurs en ligne »
2. Directeur des affaires électroniques (10022.04, Technologies de l'information) : morceau, « composer de la musique électronique »
3. Scientifique des données (21211.00, Technologies de l'information) : morceau, « analyser les tendances des jeux vidéo »
4. Développeur et programmeur de logiciels (21232.00, Technologies de l'information) : morceau, « programmer des outils numériques pour les jeux vidéo »
5. Rédacteur (non technique) (51111.02, Communications) : morceau, « composer de la musique électronique »
6. Producteur de films, télévision, radio et jeux vidéo (51120.01, Culture) : morceau, « analyser les tendances des jeux vidéo »
7. Développeur et programmeur de systèmes informatiques (21230.00, Technologies de l'information) : morceau, « programmer des outils numériques pour les jeux vidéo »
8. Analyste en placements (11101.02, Finance) : morceau, « analyser les tendances des jeux vidéo »
9. Développeur et programmeur Web (21234.00, Technologies de l'information) : morceau, « programmer des outils numériques pour les jeux vidéo »
10. Spécialiste en informatique (21222.00, Technologies de l'information) : fusion, « programmer des outils numériques pour les jeux vidéo »
11. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « composer de la musique électronique »
12. Spécialiste de la cybersécurité (21220.00, Technologies de l'information) : fusion, « composer de la musique électronique »
13. Concepteur de sites Web (21233.00, Technologies de l'information) : fusion, « composer de la musique électronique »
14. Designer graphique (52120.01, Design) : fusion, « programmer des outils numériques pour les jeux vidéo »
15. Agent de soutien aux utilisateurs (22221.00, Technologies de l'information) : fusion, « programmer des outils numériques pour les jeux vidéo »
16. Spécialiste des systèmes commerciaux (21221.00, Technologies de l'information) : fusion, « analyser les tendances des jeux vidéo »
17. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « modérer des communautés de joueurs en ligne »
18. Réviseur, rédacteur-réviseur ou chef des nouvelles (51110.00, Communications) : fusion, « modérer des communautés de joueurs en ligne »
19. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « Mes compétences : Créativité, Communication orale, Programmation ou outils numériques »
20. Rédacteur technique (51112.00, Communications) : fusion, « Mes compétences : Créativité, Communication orale, Programmation ou outils numériques »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Gestionnaire de systèmes informatiques (20012.00) | Technologies de l'information | piste (expériences) d'après « Modérateur d'une communauté Discord de 3 000 joueurs » |
| 2 | Proche de ce que tu as écrit | Directeur des affaires électroniques (10022.04) | Technologies de l'information | piste (intérêts) d'après « compose de la musique électronique » |
| 3 | Proche de ce que tu as écrit | Scientifique des données (21211.00) | Technologies de l'information | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès » |
| 4 | Proche de ce que tu as écrit | Développeur et programmeur de logiciels (21232.00) | Technologies de l'information | piste (compétences) d'après « Programmation ou outils numériques » |
| 5 | Piste moins évidente | Producteur de films, télévision, radio et jeux vidéo (51120.01) | Culture | piste (intérêts) d'après « J'aime comprendre pourquoi certains jeux deviennent des succès » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Rédacteur (non technique)
- Seulement dans le rejeu : Scientifique des données
