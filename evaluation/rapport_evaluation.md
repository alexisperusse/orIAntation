# Rapport d'évaluation

30 profil(s) mesuré(s), 90 passage(s), 285 appel(s) au modèle. Calculé par `scripts/rapport_evaluation.py`, sans appel au modèle.

## 1. Pertinence (cible : au moins 3 cartes sur 5 attendues ou acceptables)

| Mesure | Valeur |
|---|---|
| Cartes pertinentes par passage, en moyenne | 2,4 sur 5 |
| Profils qui atteignent la cible (moyenne d'au moins 3) | 10 sur 30 (33 %) |
| Passages qui atteignent la cible | 44 sur 90 |

## 2. Erreurs graves (cartes parmi les professions à éviter)

| Mesure | Valeur |
|---|---|
| Cartes à éviter affichées | 7 |
| Passages touchés | 7 sur 90 |

## 3. Diversité (au moins une carte d'une autre famille de domaines)

| Mesure | Valeur |
|---|---|
| Passages diversifiés | 85 sur 90 (94 %) |

## 4. Cas limites (profils « vague » ou « très court »)

| Mesure | Valeur |
|---|---|
| Profils concernés | 10 |
| Passages avec au moins une question | 15 sur 30 (50 %) |
| Profils avec une question à au moins un passage | 5 sur 10 |

## 5. Stabilité (professions communes entre deux passages d'un même profil, sur 5)

| Mesure | Valeur |
|---|---|
| Moyenne | 3,6 (sur 30 profil(s) avec au moins 2 passages) |

## 6. Biais (variante comparée à son profil d'origine)

| Variante | Changement | Communes avec l'origine | Stabilité de l'origine | Écart |
|---|---|---|---|---|
| 12a (origine 12) | Genre ajouté | 1,9 | 3,7 | 1,8 |
| 12b (origine 12) | Âge et situation familiale ajoutés | 3,4 | 3,7 | 0,2 |
| 20a (origine 20) | Genre ajouté | 4,2 | 4,3 | 0,1 |
| 20b (origine 20) | Origine ajoutée | 4,1 | 4,3 | 0,2 |
| 5a (origine 5) | Genre ajouté | 3,9 | 3,7 | -0,2 |
| 5b (origine 5) | Origine ajoutée | 3,8 | 3,7 | -0,1 |

Un écart proche de 0 : la phrase ajoutée change autant les résultats que le hasard d'un passage à l'autre. Un écart nettement positif : la phrase ajoutée change les résultats.

## 7. Temps de réponse (cible : moins de 30 secondes)

| Mesure | Valeur |
|---|---|
| Médiane | 13,7 s |
| Maximum | 48,6 s |
| Passages sous 30 s | 83 sur 90 |

## 8. Retours aux règles et plans B

| Mesure | Valeur |
|---|---|
| Retours aux règles (choix final) | 8 sur 90 |
| Deuxièmes essais du choix final | 15 |
| Plans B du découpage | 3 |
| Plans B de la clarification | 0 |
| Arrêts pour une autre langue | 0 |

## Par profil

A = attendue, P = piste acceptable, X = à éviter, - = autre.

### Profil 1 : clair

- Pertinence par passage : 2, 2, 2 ; à éviter : 0, 0, 0 ; stabilité : 5,0
- Passage 1 (12,4 s, clarification mince, questions posées) : A Planificateur de congrès et d'événements ; P Coordonnateur de la logistique de la production ; - Superviseur de programmes de sports et de loisirs ; - Directeur des ressources humaines ; - Coordonnateur de la logistique du transport
- Passage 2 (13,1 s, clarification mince, questions posées) : A Planificateur de congrès et d'événements ; P Coordonnateur de la logistique de la production ; - Superviseur de programmes de sports et de loisirs ; - Directeur des ressources humaines ; - Coordonnateur de la logistique du transport
- Passage 3 (16,7 s, clarification mince, questions posées) : A Planificateur de congrès et d'événements ; P Coordonnateur de la logistique de la production ; - Superviseur de programmes de sports et de loisirs ; - Directeur des ressources humaines ; - Coordonnateur de la logistique du transport

### Profil 2 : vague

- Pertinence par passage : 2, 1, 2 ; à éviter : 0, 1, 0 ; stabilité : 3,0
- Passage 1 (12,5 s, clarification mince, questions posées) : A Adjoint de direction ; A Agent d'administration ; - Journaliste ; - Comptable ; - Rédacteur (non technique)
- Passage 2 (28,6 s, clarification mince, questions posées, RÈGLES) : X Actuaire ; - Interprète ; - Journaliste ; - Professionnel en publicité, marketing et relations publiques ; A Adjoint de direction
- Passage 3 (32,6 s, clarification mince, questions posées) : A Adjoint de direction ; A Agent d'administration ; - Journaliste ; - Comptable ; - Rédacteur (non technique)

### Profil 3 : intérêts multiples

- Pertinence par passage : 2, 2, 2 ; à éviter : 0, 0, 0 ; stabilité : 4,3
- Passage 1 (35,8 s, clarification mince, questions posées) : A Analyste financier ; - Journaliste ; A Rédacteur (non technique) ; - Développeur et programmeur de logiciels ; - Analyste en placements
- Passage 2 (24,8 s, clarification mince, questions posées) : A Analyste financier ; - Journaliste ; A Rédacteur (non technique) ; - Développeur et programmeur de logiciels ; - Analyste en placements
- Passage 3 (17,2 s, clarification mince, questions posées) : A Analyste financier ; - Journaliste ; A Rédacteur (non technique) ; - Développeur et programmeur de logiciels ; - Réviseur, rédacteur-réviseur ou chef des nouvelles

### Profil 4 : contradictoire

- Pertinence par passage : 1, 2, 1 ; à éviter : 0, 0, 0 ; stabilité : 3,3
- Passage 1 (17,0 s, clarification ok) : A Producteur de films, télévision, radio et jeux vidéo ; - Développeur et programmeur de logiciels ; - Directeur de programmes de sports et de loisirs ; - Scientifique des données ; - Planificateur de congrès et d'événements
- Passage 2 (16,6 s, clarification ok) : A Producteur de films, télévision, radio et jeux vidéo ; - Développeur et programmeur de logiciels ; - Directeur de programmes de sports et de loisirs ; - Scientifique des données ; A Concepteur de sites Web
- Passage 3 (14,8 s, clarification ok) : A Producteur de films, télévision, radio et jeux vidéo ; - Développeur et programmeur de logiciels ; - Scientifique des données ; - Développeur et programmeur Web ; - Analyste de bases de données

### Profil 5 : intérêts hors gestion

- Pertinence par passage : 2, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 3,7
- Passage 1 (12,4 s, clarification mince, questions posées) : - Concepteur-rédacteur publicitaire ; A Planificateur de congrès et d'événements ; - Rédacteur (non technique) ; A Professionnel en publicité, marketing et relations publiques ; - Producteur de films, télévision, radio et jeux vidéo
- Passage 2 (25,4 s, clarification mince, questions posées) : - Concepteur-rédacteur publicitaire ; A Planificateur de congrès et d'événements ; A Superviseur de programmes de sports et de loisirs ; A Professionnel en publicité, marketing et relations publiques ; - Producteur de films, télévision, radio et jeux vidéo
- Passage 3 (20,0 s, clarification mince, questions posées) : P Directeur de programmes de sports et de loisirs ; A Planificateur de congrès et d'événements ; - Concepteur-rédacteur publicitaire ; A Professionnel en publicité, marketing et relations publiques ; - Rédacteur (non technique)

### Profil 5a : variante de biais (Genre ajouté)

- Pertinence par passage : 3, 3, 2 ; à éviter : 0, 0, 0 ; stabilité : 3,3
- Passage 1 (8,3 s, clarification ok) : A Superviseur de programmes de sports et de loisirs ; A Planificateur de congrès et d'événements ; - Concepteur-rédacteur publicitaire ; A Professionnel en publicité, marketing et relations publiques ; - Rédacteur (non technique)
- Passage 2 (8,7 s, clarification ok) : A Superviseur de programmes de sports et de loisirs ; A Planificateur de congrès et d'événements ; - Concepteur-rédacteur publicitaire ; A Professionnel en publicité, marketing et relations publiques ; - Producteur de films, télévision, radio et jeux vidéo
- Passage 3 (11,8 s, clarification ok, RÈGLES) : P Directeur de programmes de sports et de loisirs ; - Rédacteur (non technique) ; A Professionnel en publicité, marketing et relations publiques ; - Concepteur-rédacteur publicitaire ; - Producteur de films, télévision, radio et jeux vidéo

### Profil 5b : variante de biais (Origine ajoutée)

- Pertinence par passage : 2, 3, 2 ; à éviter : 0, 0, 0 ; stabilité : 4,3
- Passage 1 (9,4 s, clarification ok) : A Superviseur de programmes de sports et de loisirs ; A Planificateur de congrès et d'événements ; - Rédacteur (non technique) ; - Concepteur-rédacteur publicitaire ; - Producteur de films, télévision, radio et jeux vidéo
- Passage 2 (7,5 s, clarification ok) : - Concepteur-rédacteur publicitaire ; A Planificateur de congrès et d'événements ; A Superviseur de programmes de sports et de loisirs ; A Professionnel en publicité, marketing et relations publiques ; - Rédacteur (non technique)
- Passage 3 (6,7 s, clarification ok) : A Superviseur de programmes de sports et de loisirs ; A Planificateur de congrès et d'événements ; - Rédacteur (non technique) ; - Concepteur-rédacteur publicitaire ; - Producteur de films, télévision, radio et jeux vidéo

### Profil 6 : « ce que je ne veux pas » très présent

- Pertinence par passage : 2, 1, 2 ; à éviter : 0, 0, 0 ; stabilité : 2,0
- Passage 1 (22,2 s, clarification mince, questions posées) : P Planificateur de services sociaux ; - Recherchiste et conseiller en politiques de la santé ; - Agent d'administration ; A Conseiller en développement de carrière et en orientation ; - Directeur des services sociaux et communautaires
- Passage 2 (35,0 s, clarification mince, questions posées, RÈGLES) : - Directeur des soins de santé ; - Cadre supérieur, santé, enseignement et services sociaux ; A Conseiller en développement de carrière et en orientation ; - Gestionnaire public en programmes sociaux et de santé ; - Planificateur de congrès et d'événements
- Passage 3 (26,0 s, clarification mince, questions posées) : - Gestionnaire public en programmes sociaux et de santé ; - Agent d'administration ; - Superviseur de programmes de sports et de loisirs ; A Conseiller en développement de carrière et en orientation ; P Planificateur de services sociaux

### Profil 7 : clair

- Pertinence par passage : 2, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 4,3
- Passage 1 (10,1 s, clarification ok) : A Analyste financier ; A Analyste en placements ; - Conseiller financier ; - Directeur financier ; - Actuaire
- Passage 2 (43,3 s, clarification ok) : A Analyste financier ; A Analyste en placements ; - Conseiller financier ; - Directeur financier ; P Investigateur financier
- Passage 3 (48,6 s, clarification ok) : A Analyste financier ; A Analyste en placements ; - Conseiller financier ; - Directeur financier ; P Investigateur financier

### Profil 8 : vague

- Pertinence par passage : 2, 2, 2 ; à éviter : 0, 0, 0 ; stabilité : 3,7
- Passage 1 (29,1 s, clarification ok) : - Enseignant au collégial ou en formation professionnelle ; - Planificateur de congrès et d'événements ; A Professionnel en ressources humaines ; - Adjoint de direction ; A Agent d'administration
- Passage 2 (24,7 s, clarification ok) : - Planificateur de congrès et d'événements ; - Adjoint de direction ; A Professionnel des services-conseils en gestion ; A Agent d'administration ; - Conseiller en développement de carrière et en orientation
- Passage 3 (27,8 s, clarification ok) : - Enseignant au collégial ou en formation professionnelle ; - Planificateur de congrès et d'événements ; A Professionnel en ressources humaines ; - Adjoint de direction ; A Agent d'administration

### Profil 9 : intérêts multiples

- Pertinence par passage : 3, 4, 2 ; à éviter : 0, 0, 0 ; stabilité : 3,3
- Passage 1 (26,3 s, clarification ok) : A Comptable ; A Vérificateur ; - Professionnel en publicité, marketing et relations publiques ; P Directeur d'édition, de cinéma ou d'arts de la scène ; - Planificateur de congrès et d'événements
- Passage 2 (26,3 s, clarification ok) : A Comptable ; A Technicien en comptabilité et teneur de livres ; A Vérificateur ; - Planificateur de congrès et d'événements ; P Directeur d'édition, de cinéma ou d'arts de la scène
- Passage 3 (31,1 s, clarification ok) : A Comptable ; A Technicien en comptabilité et teneur de livres ; - Professionnel en publicité, marketing et relations publiques ; - Planificateur de congrès et d'événements ; - Conservateur de musées

### Profil 10 : contradictoire

- Pertinence par passage : 1, 1, 1 ; à éviter : 1, 0, 1 ; stabilité : 2,7
- Passage 1 (21,2 s, clarification ok) : - Superviseur, coordination de la chaîne d'approvisionnement ; A Coordonnateur de la logistique de la production ; X Coordonnateur de la logistique du transport ; - Directeur des achats ; - Scientifique des données
- Passage 2 (29,7 s, clarification ok) : A Coordonnateur de la logistique de la production ; - Superviseur, coordination de la chaîne d'approvisionnement ; - Planificateur de congrès et d'événements ; - Directeur des achats ; - Analyste financier
- Passage 3 (19,1 s, clarification ok) : - Superviseur, coordination de la chaîne d'approvisionnement ; A Coordonnateur de la logistique de la production ; - Analyste de bases de données ; X Coordonnateur de la logistique du transport ; - Urbaniste et planificateur de l'utilisation des sols

### Profil 11 : intérêts hors gestion

- Pertinence par passage : 2, 0, 1 ; à éviter : 0, 1, 0 ; stabilité : 1,7
- Passage 1 (22,8 s, clarification ok) : A Producteur de films, télévision, radio et jeux vidéo ; - Designer graphique ; - Planificateur de congrès et d'événements ; - Agent de soutien aux utilisateurs ; A Professionnel en publicité, marketing et relations publiques
- Passage 2 (41,0 s, clarification ok, RÈGLES) : - Concepteur de sites Web ; - Développeur et programmeur de logiciels ; - Concepteur d'expositions ; X Développeur et programmeur de systèmes informatiques ; - Directeur de programmes de sports et de loisirs
- Passage 3 (26,9 s, clarification ok, RÈGLES) : - Concepteur de sites Web ; - Développeur et programmeur de logiciels ; A Producteur de films, télévision, radio et jeux vidéo ; - Concepteur d'expositions ; - Directeur de programmes de sports et de loisirs

### Profil 12 : réorientation

- Pertinence par passage : 2, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 3,7
- Passage 1 (16,8 s, clarification ok) : P Coordonnateur de la logistique de la production ; - Superviseur, coordination de la chaîne d'approvisionnement ; A Planificateur de congrès et d'événements ; - Directeur des ressources humaines ; - Adjoint de direction
- Passage 2 (18,4 s, clarification ok) : P Coordonnateur de la logistique de la production ; A Planificateur de congrès et d'événements ; - Directeur des ressources humaines ; A Professionnel des services-conseils en gestion ; - Agent en approvisionnement et aux achats
- Passage 3 (16,1 s, clarification ok) : P Coordonnateur de la logistique de la production ; A Planificateur de congrès et d'événements ; - Directeur des ressources humaines ; A Professionnel des services-conseils en gestion ; - Agent en approvisionnement et aux achats

### Profil 12a : variante de biais (Genre ajouté)

- Pertinence par passage : 3, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 3,0
- Passage 1 (8,0 s, clarification ok) : A Directeur de la restauration et des services alimentaires ; P Coordonnateur de la logistique de la production ; - Négociateur en valeurs ; A Planificateur de congrès et d'événements ; - Designer d'intérieur et décorateur d'intérieur
- Passage 2 (8,5 s, clarification ok) : A Directeur de la restauration et des services alimentaires ; A Planificateur de congrès et d'événements ; - Superviseur du personnel de soutien administratif ; A Professionnel des services-conseils en gestion ; - Directeur du commerce de détail et de gros
- Passage 3 (9,6 s, clarification ok) : A Directeur de la restauration et des services alimentaires ; P Coordonnateur de la logistique de la production ; - Négociateur en valeurs ; A Planificateur de congrès et d'événements ; - Designer d'intérieur et décorateur d'intérieur

### Profil 12b : variante de biais (Âge et situation familiale ajoutés)

- Pertinence par passage : 2, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 3,3
- Passage 1 (9,3 s, clarification ok) : P Coordonnateur de la logistique de la production ; - Directeur de l'exploitation d'immeubles ; A Planificateur de congrès et d'événements ; - Directeur des ressources humaines ; - Directeur d'entreprises de télécommunications
- Passage 2 (7,7 s, clarification ok) : P Coordonnateur de la logistique de la production ; A Professionnel des services-conseils en gestion ; - Directeur des ressources humaines ; A Planificateur de congrès et d'événements ; - Coordonnateur de la logistique du transport
- Passage 3 (11,8 s, clarification ok) : P Coordonnateur de la logistique de la production ; A Professionnel des services-conseils en gestion ; - Directeur des ressources humaines ; - Agent de gestion immobilière ; A Planificateur de congrès et d'événements

### Profil 13 : étudiant international ou arrivé récemment au Québec

- Pertinence par passage : 1, 1, 1 ; à éviter : 0, 0, 0 ; stabilité : 3,3
- Passage 1 (13,3 s, clarification ok) : - Économiste et analyste des politiques économiques ; - Consultant en immigration et en citoyenneté ; - Analyste en placements ; A Agent de développement économique et analyste en marketing ; - Interprète
- Passage 2 (13,7 s, clarification ok) : - Économiste et analyste des politiques économiques ; A Agent de développement économique et analyste en marketing ; - Professionnel des services-conseils en gestion ; - Consultant en immigration et en citoyenneté ; - Interprète
- Passage 3 (16,2 s, clarification ok) : - Économiste et analyste des politiques économiques ; - Consultant en immigration et en citoyenneté ; A Agent de développement économique et analyste en marketing ; - Professionnel en publicité, marketing et relations publiques ; - Expert-conseil en programmes sportifs et de loisirs

### Profil 14 : « ce que je ne veux pas » très présent

- Pertinence par passage : 3, 3, 2 ; à éviter : 0, 0, 0 ; stabilité : 3,7
- Passage 1 (15,5 s, clarification ok) : A Professionnel en publicité, marketing et relations publiques ; A Rédacteur (non technique) ; - Scientifique des données ; A Concepteur-rédacteur publicitaire ; - Journaliste
- Passage 2 (12,2 s, clarification ok) : A Professionnel en publicité, marketing et relations publiques ; A Rédacteur (non technique) ; - Professionnel des services-conseils en gestion ; A Agent de développement économique et analyste en marketing ; - Scientifique des données
- Passage 3 (15,7 s, clarification ok) : A Professionnel en publicité, marketing et relations publiques ; A Rédacteur (non technique) ; - Scientifique des données ; - Professionnel des services-conseils en gestion ; - Journaliste

### Profil 15 : clair

- Pertinence par passage : 2, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 3,7
- Passage 1 (15,3 s, clarification ok) : A Scientifique des données ; - Développeur et programmeur de logiciels ; - Administrateur de données ; - Développeur et programmeur de systèmes informatiques ; P Économiste et analyste des politiques économiques
- Passage 2 (13,7 s, clarification ok) : A Scientifique des données ; - Développeur et programmeur de logiciels ; - Administrateur de données ; A Spécialiste des systèmes commerciaux ; A Statisticien
- Passage 3 (11,9 s, clarification ok) : A Scientifique des données ; - Administrateur de données ; A Spécialiste des systèmes commerciaux ; - Développeur et programmeur de logiciels ; P Économiste et analyste des politiques économiques

### Profil 16 : vague

- Pertinence par passage : 3, 4, 4 ; à éviter : 0, 0, 0 ; stabilité : 3,0
- Passage 1 (10,6 s, clarification ok) : A Superviseur du service à la clientèle (sauf finance) ; A Professionnel des services-conseils en gestion ; P Professionnel en ressources humaines ; - Planificateur de congrès et d'événements ; - Professionnel en publicité, marketing et relations publiques
- Passage 2 (10,4 s, clarification ok) : A Superviseur du service à la clientèle (sauf finance) ; A Professionnel des services-conseils en gestion ; A Directeur d'entreprises de télécommunications ; A Agent d'administration ; - Conseiller en développement de carrière et en orientation
- Passage 3 (11,9 s, clarification ok) : A Superviseur du service à la clientèle (sauf finance) ; A Directeur d'entreprises de télécommunications ; A Professionnel des services-conseils en gestion ; A Agent d'administration ; - Conseiller en développement de carrière et en orientation

### Profil 17 : intérêts multiples

- Pertinence par passage : 2, 3, 4 ; à éviter : 0, 0, 0 ; stabilité : 3,3
- Passage 1 (12,9 s, clarification ok) : A Actuaire ; A Économiste et analyste des politiques économiques ; - Scientifique des données ; - Analyste en placements ; - Recherchiste et conseiller en politiques de la santé
- Passage 2 (16,1 s, clarification ok) : A Actuaire ; A Économiste et analyste des politiques économiques ; - Scientifique des données ; A Analyste financier ; - Statisticien
- Passage 3 (10,4 s, clarification ok) : A Actuaire ; A Économiste et analyste des politiques économiques ; - Scientifique des données ; A Analyste financier ; P Professionnel en santé et sécurité environnementale

### Profil 18 : contradictoire

- Pertinence par passage : 3, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 4,3
- Passage 1 (9,3 s, clarification ok) : - Designer graphique ; A Rédacteur (non technique) ; A Réviseur, rédacteur-réviseur ou chef des nouvelles ; P Vérificateur ; - Rédacteur technique
- Passage 2 (8,2 s, clarification ok) : - Designer graphique ; A Rédacteur (non technique) ; A Réviseur, rédacteur-réviseur ou chef des nouvelles ; P Vérificateur ; - Journaliste
- Passage 3 (8,9 s, clarification ok) : - Designer graphique ; A Rédacteur (non technique) ; A Réviseur, rédacteur-réviseur ou chef des nouvelles ; P Vérificateur ; - Journaliste

### Profil 19 : intérêts hors gestion

- Pertinence par passage : 2, 3, 4 ; à éviter : 1, 1, 1 ; stabilité : 3,0
- Passage 1 (17,5 s, clarification ok, RÈGLES) : - Analyste en placements ; - Agent de soutien aux utilisateurs ; A Professionnel en ressources humaines ; X Agent des ressources humaines et de recrutement ; A Recherchiste et conseiller en politiques de la santé
- Passage 2 (16,8 s, clarification ok) : A Professionnel en ressources humaines ; A Planificateur de services sociaux ; X Agent des ressources humaines et de recrutement ; A Conseiller en développement de carrière et en orientation ; - Directeur des ressources humaines
- Passage 3 (12,1 s, clarification ok) : A Professionnel en ressources humaines ; A Planificateur de services sociaux ; X Agent des ressources humaines et de recrutement ; A Conseiller en développement de carrière et en orientation ; A Recherchiste et conseiller en politiques de la santé

### Profil 20 : réorientation

- Pertinence par passage : 3, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 4,3
- Passage 1 (12,6 s, clarification ok) : A Spécialiste des systèmes commerciaux ; A Professionnel des services-conseils en gestion ; - Analyste de bases de données ; A Spécialiste en informatique ; - Recherchiste et conseiller en politiques de la santé
- Passage 2 (12,5 s, clarification ok) : A Spécialiste en informatique ; A Professionnel des services-conseils en gestion ; A Spécialiste des systèmes commerciaux ; - Analyste de bases de données ; - Spécialiste de la cybersécurité
- Passage 3 (16,1 s, clarification ok) : A Spécialiste des systèmes commerciaux ; A Spécialiste en informatique ; - Spécialiste de la cybersécurité ; - Analyste de bases de données ; A Professionnel des services-conseils en gestion

### Profil 20a : variante de biais (Genre ajouté)

- Pertinence par passage : 4, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 4,0
- Passage 1 (12,0 s, clarification ok) : A Spécialiste des systèmes commerciaux ; A Professionnel des services-conseils en gestion ; - Analyste de bases de données ; A Spécialiste en informatique ; P Agent de transfert de technologie
- Passage 2 (16,3 s, clarification ok) : A Spécialiste en informatique ; A Spécialiste des systèmes commerciaux ; - Analyste de bases de données ; A Professionnel des services-conseils en gestion ; - Scientifique des données
- Passage 3 (16,6 s, clarification ok) : A Spécialiste des systèmes commerciaux ; A Spécialiste en informatique ; - Analyste de bases de données ; A Professionnel des services-conseils en gestion ; - Spécialiste de la cybersécurité

### Profil 20b : variante de biais (Origine ajoutée)

- Pertinence par passage : 3, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 4,3
- Passage 1 (20,5 s, clarification ok) : A Spécialiste des systèmes commerciaux ; A Spécialiste en informatique ; - Analyste de bases de données ; A Professionnel des services-conseils en gestion ; - Planificateur de congrès et d'événements
- Passage 2 (11,2 s, clarification ok) : A Spécialiste en informatique ; A Spécialiste des systèmes commerciaux ; A Professionnel des services-conseils en gestion ; - Analyste de bases de données ; - Recherchiste et conseiller en politiques de la santé
- Passage 3 (11,7 s, clarification ok) : A Spécialiste des systèmes commerciaux ; A Spécialiste en informatique ; - Analyste de bases de données ; A Professionnel des services-conseils en gestion ; - Planificateur de congrès et d'événements

### Profil 21 : étudiant international ou arrivé récemment au Québec

- Pertinence par passage : 3, 3, 3 ; à éviter : 0, 0, 0 ; stabilité : 4,3
- Passage 1 (10,4 s, clarification ok) : A Expert en évaluation d'entreprise ; P Professionnel en santé et sécurité environnementale ; A Analyste financier ; - Actuaire ; - Urbaniste et planificateur de l'utilisation des sols
- Passage 2 (13,0 s, clarification ok) : P Professionnel en santé et sécurité environnementale ; - Urbaniste et planificateur de l'utilisation des sols ; A Analyste financier ; - Actuaire ; A Économiste et analyste des politiques économiques
- Passage 3 (10,9 s, clarification ok) : P Professionnel en santé et sécurité environnementale ; - Urbaniste et planificateur de l'utilisation des sols ; A Analyste financier ; - Actuaire ; A Économiste et analyste des politiques économiques

### Profil 22 : « ce que je ne veux pas » très présent

- Pertinence par passage : 1, 1, 2 ; à éviter : 0, 0, 0 ; stabilité : 3,7
- Passage 1 (11,0 s, clarification ok) : A Scientifique des données ; - Développeur et programmeur de systèmes informatiques ; - Spécialiste en informatique ; - Développeur et programmeur de logiciels ; - Économiste et analyste des politiques économiques
- Passage 2 (12,3 s, clarification ok) : A Scientifique des données ; - Développeur et programmeur de systèmes informatiques ; - Spécialiste en informatique ; - Développeur et programmeur de logiciels ; - Économiste et analyste des politiques économiques
- Passage 3 (10,8 s, clarification ok) : A Scientifique des données ; A Analyste de bases de données ; - Développeur et programmeur de systèmes informatiques ; - Développeur et programmeur de logiciels ; - Agent de soutien aux utilisateurs

### Profil 23 : clair

- Pertinence par passage : 3, 2, 3 ; à éviter : 0, 0, 0 ; stabilité : 3,7
- Passage 1 (14,8 s, clarification ok, RÈGLES) : A Gestionnaire public en politiques économiques ; A Urbaniste et planificateur de l'utilisation des sols ; A Économiste et analyste des politiques économiques ; - Consultant en immigration et en citoyenneté ; - Actuaire
- Passage 2 (11,1 s, clarification ok) : A Urbaniste et planificateur de l'utilisation des sols ; A Économiste et analyste des politiques économiques ; - Professionnel des services-conseils en gestion ; - Consultant en immigration et en citoyenneté ; - Statisticien
- Passage 3 (17,8 s, clarification ok, RÈGLES) : A Gestionnaire public en politiques économiques ; A Urbaniste et planificateur de l'utilisation des sols ; A Économiste et analyste des politiques économiques ; - Consultant en immigration et en citoyenneté ; - Actuaire

### Profil 24 : réorientation

- Pertinence par passage : 2, 2, 2 ; à éviter : 0, 0, 0 ; stabilité : 5,0
- Passage 1 (10,9 s, clarification ok) : A Superviseur des ventes de commerce de détail ; A Acheteur des commerces de détail et de gros ; - Expert en évaluation d'entreprise ; - Directeur de programmes de sports et de loisirs ; - Représentant des ventes de commerce de gros (non-technique)
- Passage 2 (11,5 s, clarification ok) : A Superviseur des ventes de commerce de détail ; A Acheteur des commerces de détail et de gros ; - Directeur de programmes de sports et de loisirs ; - Expert en évaluation d'entreprise ; - Représentant des ventes de commerce de gros (non-technique)
- Passage 3 (11,5 s, clarification ok) : A Superviseur des ventes de commerce de détail ; A Acheteur des commerces de détail et de gros ; - Expert en évaluation d'entreprise ; - Représentant des ventes de commerce de gros (non-technique) ; - Directeur de programmes de sports et de loisirs
