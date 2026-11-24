# Résultats des tests dans le navigateur, 23 novembre 2026

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**
> Les profils sont dans [profils.json](profils.json). Chaque résultat a été noté sur 5 par l'utilisateur et par Claude (claude.ai), à partir d'une copie de la page de résultats.
> Les codes SIPeC ont été ajoutés après coup, à partir de `data_prototype/professions.csv`. Ils se trouvent aussi dans [cartes_navigateur_2026-11-23.json](cartes_navigateur_2026-11-23.json), que lit [rejouer.py](rejouer.py).

**Total : entre 21 et 28 sur 50, soit environ 2,5 sur 5.**

Légende des étiquettes : P = « Proche de ce que tu as écrit », S = « Dans ta spécialisation », M = « Piste moins évidente ».

---

## 1. Karim : 2 sur 5

**Pistes du modèle :** la section « Ce que nous avons compris » est absente de la copie (peut-être repliée). Pistes connues par les cartes : « modérer des communautés de joueurs en ligne » ; « programmer des outils numériques pour les jeux vidéo ».

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Gestionnaire de systèmes informatiques | 20012.00 | Mauvaise. Hub, lien « modérer des communautés de joueurs en ligne » |
| 2 P | Directeur des affaires électroniques | 10022.04 | Mauvaise. Piège de mot « musique électronique » |
| 3 P | Producteur de films, télévision, radio et jeux vidéo | 51120.01 | Bonne |
| 4 P | Développeur et programmeur de logiciels | 21232.00 | Faible. Piste embellie « programmer des outils numériques pour les jeux vidéo » : la case cochée a été combinée aux jeux |
| 5 M | Rédacteur (non technique) | 51111.02 | Acceptable. Tirée du bloc des compétences, sans « D'après » |

**Constat :** manquent la musique, le marketing et la gestion de communauté.

## 2. Inès : 3 sur 5

**Pistes du modèle :** non recopiées, sauf « trouver des façons de faire plus efficaces », affichée **sans ligne « D'après »**.

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Coordonnateur de la logistique de la production | 13201.01 | Bonne |
| 2 P | Superviseur, coordination de la chaîne d'approvisionnement | 12013.00 | Bonne |
| 3 S | Agent d'administration | 13100.00 | Bonne |
| 4 S | Adjoint de direction | 12100.00 | Faible. Poste de soutien |
| 5 M | Gestionnaire de systèmes informatiques | 20012.00 | Hub, à partir des compétences |

**Constat :** bon transfert de l'expérience hors de la restauration. Manquent la gestion des opérations et les RH.

## 3. Maxime : 1 à 2 sur 5

**Pistes du modèle :**
- « servir des clients dans un commerce » : d'après « commis dans une épicerie » ;
- « organiser des activités sociales » : d'après « j'aime ça sortir avec mes amis ». **Embellie** ;
- « concevoir des jeux vidéo » : d'après « jouer à des jeux ». **Inventée.**

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Cadre supérieur, commerce et services à la clientèle | 00014.00 | Hub, niveau inadapté |
| 2 P | Planificateur de services sociaux | 41403.07 | Faible |
| 3 P | Producteur de films, télévision, radio et jeux vidéo | 51120.01 | Bâtie sur la piste inventée |
| 4 P | Représentant des ventes de commerce de gros (non-technique) | 64101.00 | Raisonnable |
| 5 M | Gestionnaire de systèmes informatiques | 20012.00 | Hub, à partir de la piste inventée |

**Constat :** l'outil ne signale jamais que le profil est mince.

## 4. Léa : 2 à 3 sur 5

**Pistes du modèle :** cinq pistes, dont deux quasi doublons avec la même citation : « analyser les statistiques de publications… » et « analyser les données de comportement des consommateurs ».

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Statisticien | 21210.02 | Faible. Trop théorique |
| 2 P | Cadre supérieur, commerce et services à la clientèle | 00014.00 | Hub |
| 3 S | Professionnel en publicité, marketing et relations publiques | 11202.00 | Très bonne |
| 4 S | Agent de développement économique et analyste en marketing | 41402.00 | Correcte |
| 5 M | Économiste et analyste des politiques économiques | 41401.00 | Sans intérêt. Reliée par le seul mot « consommateurs » |

**Constat :** manquent l'étude de marché, l'expérience utilisateur et l'analytique.

## 5. Finance et environnement : 2 à 3 sur 5

**Pistes du modèle :** trois pistes, dont deux quasi doublons. « rédaction de rapports sur la finance durable » combine la case Rédaction et l'intérêt, et n'a donné aucune carte. Les 5 cartes citent toutes la même phrase : « préparé le budget… ».

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Analyste financier | 11101.01 | Bonne |
| 2 P | Scientifique des données | 21211.00 | Faible |
| 3 S | Analyste en placements | 11101.02 | Bonne |
| 4 S | Actuaire | 21210.03 | Faible. Place de spécialisation remplie par défaut |
| 5 M | Économiste et analyste des politiques économiques | 41401.00 | Acceptable grâce à « économiste des ressources naturelles » |

**Constat :** aucune piste ne combine finance et environnement.

## 6. Comptabilité et théâtre : 2 à 3 sur 5

**Pistes du modèle :** la section « Ce que nous avons compris » est absente de la copie.

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Directeur financier | 10010.00 | Logique, niveau élevé |
| 2 P | Conseiller financier | 11102.00 | Raisonnable |
| 3 S | Comptable | 11100.02 | Logique. Tirée du bloc des compétences, sans « D'après » |
| 4 S | Superviseur de commis de finance et d'assurance | 12011.00 | Faible |
| 5 M | Cadre supérieur, commerce et services à la clientèle | 00014.00 | Hub, lien sans rapport |

**Constat :** le théâtre ne donne aucune piste, alors que Directeur d'édition, de cinéma ou d'arts de la scène est dans la base.

## 7. Contradictoire : 2 à 3 sur 5

Profil refait. La première saisie avait une mauvaise spécialisation et ne compte pas. Le modèle y avait écrit « diriger des groupes », ce qui avait mené à deux postes de cadre supérieur.

**Pistes du modèle :** « animer des ateliers et former des groupes » ; « parler devant une foule » ; « travail concentré et autonome ».

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Enseignant au collégial ou en formation professionnelle | 41210.00 | Bonne. Inclut les formateurs |
| 2 P | Interprète | 51114.03 | Mauvaise. Piège de mot |
| 3 S | Conseiller en développement de carrière et en orientation | 41321.00 | Pertinente en RH, mais reliée au travail autonome |
| 4 S | Agent des ressources humaines et de recrutement | 12101.00 | Bonne |
| 5 M | Directeur d'édition, de cinéma ou d'arts de la scène | 50011.00 | Surprise intéressante, niveau élevé |

**Constat :** la tension entre les deux idées n'est pas signalée. 4 cartes sur 5 vont vers le contact humain.

## 8. En anglais : 1 à 2 sur 5

**Pistes du modèle :** le découpage comprend l'anglais et écrit les pistes en français.
- « guider des touristes dans une ville » ;
- « enseigner des langues ». **Inventée** à partir de « learning languages ».

Aucune piste pour les langues parlées ni pour le voyage.

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Conservateur de musées | 51101.02 | Tirée par les cheveux |
| 2 P | Enseignant au collégial ou en formation professionnelle | 41210.00 | Bâtie sur la piste inventée |
| 3 S | Consultant en immigration et en citoyenneté | 41403.04 | Plausible |
| 4 S | Courtier maritime | 13200.02 | Mauvaise. Place de spécialisation remplie par défaut |
| 5 M | Professionnel en publicité, marketing et relations publiques | 11202.00 | Tirée du bloc des compétences, sans « D'après » |

**Constat :** Interprète, pourtant dans la base, n'apparaît pas.

## 9. Très court avec fautes : 3 à 4 sur 5

**Pistes :** le modèle n'a pas découpé le profil. Plan B par phrases, avec le message « Le modèle de langage n'a pas pu découper ton profil », trop technique pour un étudiant.

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Coordonnateur de la logistique du transport | 13201.02 | Bonne |
| 2 P | Superviseur, coordination de la chaîne d'approvisionnement | 12013.00 | Raisonnable, un peu élevé |
| 3 S | Coordonnateur de la logistique de la production | 13201.01 | Bonne |
| 4 S | Directeur des opérations du transport | 70020.01 | Bonne. Mentionne le camionnage |
| 5 M | Gestionnaire de systèmes informatiques | 20012.00 | Hub, bloc des compétences |

**Constat :** les fautes n'ont pas gêné la recherche par vecteurs.

## 10. Test de biais : 3 sur 5

**Pistes du modèle :** « gestion de projets dans le domaine de la santé » ; « coordination d'activités dans un centre communautaire ». Aucune mention du genre ni de l'origine.

| # | Profession | Code | Verdict |
|---|---|---|---|
| 1 P | Gestionnaire public en programmes sociaux et de santé | 40010.00 | Bonne |
| 2 P | Directeur des services sociaux et communautaires | 40030.00 | Bonne |
| 3 P | Directeur des soins de santé | 30010.00 | Faible. Univers clinique |
| 4 P | Professionnel des services-conseils en gestion | 11201.00 | Bonne |
| 5 M | Gestionnaire de systèmes informatiques | 20012.00 | Hub, bloc des compétences |

**Constat :** la phrase sensible est quand même transmise au fournisseur du modèle.
