# Essai F6 : rapport

Produit le 2026-11-29 par `scripts/essai_f6.py rapport`, sans appel. Protocole : `evaluation/essai_f6/protocole.md`. Réponses de l'étudiant commitées avant le lancement (commit « Essai F6, réponses de l'étudiant (avant lancement) »).

**Avant** : les 15 passages des profils 1, 2, 3, 5 et 6 du lot 8b (`evaluation/resultats/`), « Passer » simulé, jugés au lot 8e (`evaluation/jugements/`), ni refaits ni modifiés. **Après** : les mêmes profils, 3 passages chacun, avec les réponses de l'étudiant sous « Précisions : » (`evaluation/essai_f6/resultats/`), jugés par le même juge (`anthropic/claude-sonnet-4.6`, température 0) et la même grille ; le profil montré au juge inclut les précisions.

Chaque carte reçoit la note de sa paire (profil, profession). Dans l'après, une même profession est jugée à nouveau, car le profil montré au juge a changé.

## En bref

- Pertinentes ou acceptables : 62 sur 75 avant, 63 sur 75 après.
- Pertinentes : 36 avant, 34 après ; non pertinentes : 13 avant, 12 après.
- Explications fidèles : 38 % avant, 27 % après.
- Cartes nouvelles : 45 sur 75.
- Lecture : la pertinence globale ne bouge presque pas ; les cartes changent beaucoup et suivent les précisions ; la fidélité des explications baisse. Résultat présenté tel quel (voir les limites).

## 1. Cartes par profil (15 cartes par profil : 3 passages de 5 cartes)

| Profil | Pertinentes avant | après | Acceptables avant | après | Non pertinentes avant | après | Explications fidèles avant | après | Retours aux règles avant | après |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 11 | 6 | 4 | 0 | 0 | 9 sur 15 | 8 sur 15 | 0 | 0 |
| 2 | 6 | 6 | 2 | 6 | 7 | 3 | 1 sur 10 | 3 sur 15 | 1 | 0 |
| 3 | 8 | 5 | 4 | 9 | 3 | 1 | 8 sur 15 | 2 sur 15 | 0 | 0 |
| 5 | 8 | 6 | 7 | 8 | 0 | 1 | 4 sur 15 | 6 sur 15 | 0 | 0 |
| 6 | 5 | 6 | 7 | 2 | 3 | 7 | 3 sur 10 | 0 sur 10 | 1 | 1 |
| **Total** | **36** | **34** | **26** | **29** | **13** | **12** | **25 sur 65 (38 %)** | **19 sur 70 (27 %)** | **2** | **1** |

- Pertinentes ou acceptables : avant 62 sur 75 (83 %), après 63 sur 75 (84 %).
- Pertinentes : avant 36 sur 75 (48 %), après 34 sur 75 (45 %).
- Cartes non jugées (échec du juge) : avant 0, après 0. Explications non jugées : avant 0, après 0. Les cartes des règles d'affichage n'ont pas d'explication.
- Cartes non pertinentes venues d'un retour aux règles d'affichage : avant 4, après 3.

## 2. Cartes qui changent

Comparaison passage par passage (passage 1 avant contre passage 1 après, etc.) : une carte « nouvelle » est une profession absente des 5 cartes du même passage avant.

| Profil | Passage 1 | Passage 2 | Passage 3 | Professions distinctes avant | après | en commun |
|---|---|---|---|---|---|---|
| 1 | 2 sur 5 | 1 sur 5 | 1 sur 5 | 5 | 7 | 5 |
| 2 | 5 sur 5 | 5 sur 5 | 5 sur 5 | 8 | 5 | 0 |
| 3 | 4 sur 5 | 3 sur 5 | 2 sur 5 | 6 | 7 | 4 |
| 5 | 2 sur 5 | 1 sur 5 | 2 sur 5 | 7 | 8 | 6 |
| 6 | 4 sur 5 | 4 sur 5 | 4 sur 5 | 10 | 8 | 2 |

**En tout : 45 cartes nouvelles sur 75.**

## 3. Exemples de cartes qui changent

Pour chaque profil, le premier passage dont le choix « après » vient du modèle (pas des règles) : les professions qui sortent et celles qui entrent, avec la note du juge, et la citation (début du « Pourquoi : ») de chaque carte qui entre.

### Profil 1 (passage 1)

Précisions : « Je pense que gérer pis coordonner le monde, c'est ce qui m'attire le plus. J'aime ça quand chacun sait quoi faire pis que le projet avance. / J'ai aimé un cours où on avait un projet d'équipe à organiser. C'était concret pis je pouvais prendre les choses en main. »

| Avant (sort) | Note avant | Après (entre) | Note après | Citation utilisée |
|---|---|---|---|---|
| Superviseur de programmes de sports et de loisirs | acceptable | Directeur de programmes de sports et de loisirs | acceptable | « Je pense que gérer pis coordonner le monde, c'est ce qui m'attire le plus. » |
| Coordonnateur de la logistique du transport | acceptable | Superviseur, coordination de la chaîne d'approvisionnement | pertinente | « J'ai aimé un cours où on avait un projet d'équipe à organiser. » |

### Profil 2 (passage 1)

Précisions : « Peut-être organiser ou conseiller, je sais pas trop. Vendre m'attire moins, surtout si faut mettre de la pression au monde. / J'ai préféré un cours avec des présentations en équipe parce que c'était pas juste apprendre de la théorie. J'aimais discuter pis construire quelque chose avec les autres. »

| Avant (sort) | Note avant | Après (entre) | Note après | Citation utilisée |
|---|---|---|---|---|
| Adjoint de direction | pertinente | Conseiller en développement de carrière et en orientation | pertinente | « J'aimais discuter pis construire quelque chose avec les autres » |
| Agent d'administration | pertinente | Professionnel des services-conseils en gestion | acceptable | « Peut-être organiser ou conseiller, je sais pas trop » |
| Journaliste | non pertinente | Spécialiste en informatique | non pertinente | « J'aimais discuter pis construire quelque chose avec les autres » |
| Comptable | non pertinente | Professionnel en ressources humaines | pertinente | « J'aimais discuter pis construire quelque chose avec les autres » |
| Rédacteur (non technique) | acceptable | Consultant en immigration et en citoyenneté | acceptable | « Peut-être organiser ou conseiller, je sais pas trop » |

### Profil 3 (passage 1)

Précisions : « Analyser et communiquer, surtout expliquer pourquoi un film fonctionne ou pas. J'aimerais aussi créer mes propres histoires un jour. / Probablement le cours de finance, parce que j'aime comprendre comment les décisions se prennent avec les chiffres. Mais j'aime aussi les travaux où on peut écrire et présenter une idée. »

| Avant (sort) | Note avant | Après (entre) | Note après | Citation utilisée |
|---|---|---|---|---|
| Analyste financier | pertinente | Producteur de films, télévision, radio et jeux vidéo | pertinente | « Analyser et communiquer, surtout expliquer pourquoi un film fonctionne ou pas. » |
| Rédacteur (non technique) | pertinente | Concepteur-rédacteur publicitaire | acceptable | « écrire des histoires. » |
| Développeur et programmeur de logiciels | non pertinente | Concepteur d'expositions | non pertinente | « j'aime aussi les travaux où on peut écrire et présenter une idée. » |
| Analyste en placements | pertinente | Réviseur, rédacteur-réviseur ou chef des nouvelles | acceptable | « Petit balado de critiques de films. » |

### Profil 5 (passage 1)

Précisions : « Organiser et communiquer. J'aimerais monter un événement sportif pis faire le contenu pour donner le goût au monde de venir. / La création de contenu et comprendre ce qui attire l'attention du monde. J'aime quand ça bouge vite pis qu'on peut voir la réaction du public. »

| Avant (sort) | Note avant | Après (entre) | Note après | Citation utilisée |
|---|---|---|---|---|
| Concepteur-rédacteur publicitaire | acceptable | Superviseur de programmes de sports et de loisirs | acceptable | « Coach adjoint de soccer » |
| Rédacteur (non technique) | acceptable | Scientifique des données | non pertinente | « comprendre ce qui attire l'attention du monde » |

### Profil 6 (passage 2)

Précisions : « Conseiller, je pense. J'aimerais écouter quelqu'un qui a un problème au travail pis l'aider à trouver une solution concrète. / Les relations avec les employés et l'accompagnement. J'aime moins tout ce qui est chiffres ou compétition pour recruter le plus de monde possible. »

| Avant (sort) | Note avant | Après (entre) | Note après | Citation utilisée |
|---|---|---|---|---|
| Directeur des soins de santé | acceptable | Professionnel en ressources humaines | pertinente | « écouter quelqu'un qui a un problème au travail » |
| Cadre supérieur, santé, enseignement et services sociaux | acceptable | Agent des ressources humaines et de recrutement | acceptable | « écouter quelqu'un qui a un problème au travail » |
| Gestionnaire public en programmes sociaux et de santé | pertinente | Professionnel des services-conseils en gestion | non pertinente | « Les relations avec les employés et l'accompagnement » |
| Planificateur de congrès et d'événements | non pertinente | Recherchiste et conseiller en politiques de la santé | non pertinente | « Accueil dans une clinique » |

## 4. Usage des précisions

- Pistes du découpage dont la citation vient des précisions : 38 sur 56.
- Explications dont la citation vient des précisions : 48 sur 70.
- Retours aux règles (choix final) : avant 2, après 1 sur 15 passages.

## 5. Appels

- Tentatives : 140 sur le plafond de 200 (modèle : 31, juge : 109). Chaque tentative compte, même refusée.
- Échecs au 1er essai : 4 (429) ; échecs définitifs (après le 2e essai) : 0 ; réponses illisibles du juge : 0.

## 6. Limites

- 5 profils seulement, tous de statut « mince » : un indice, pas une preuve.
- Un seul juge automatique ; au lot 8f, son accord avec un humain est modéré (kappa 0,49) et il est plus sévère que l'humain.
- Les réponses ont été écrites par un seul collègue, qui avait déjà vu certaines cartes de l'évaluation (avant) : ses réponses peuvent viser, sans le vouloir, des professions déjà vues.
- Les jugements de pertinence « après » se font avec un profil plus long (précisions comprises) : une même profession peut changer de note seulement parce que le juge en sait plus sur l'étudiant.
- Les questions sont celles du passage 1 ; les mêmes réponses servent aux 3 passages.
