# Diagnostic de l'évaluation (lot 8c)

Lecture seule des résultats du lot 8b (`evaluation/resultats/`). Aucun appel au modèle, aucun résultat modifié. Calculé par `scripts/diagnostic_evaluation.py`.

## A. Pertinence par type de profil

Cartes pertinentes : parmi les professions attendues ou acceptables. Un profil atteint la cible si sa moyenne sur ses passages est d'au moins 3 sur 5.

| Type | Profils | Cartes pertinentes sur 5 (moyenne) | Profils à la cible | Cartes à éviter |
|---|---|---|---|---|
| clair | 4 | 2,5 | 0 sur 4 (0 %) | 0 |
| contradictoire | 3 | 1,8 | 1 sur 3 (33 %) | 2 |
| intérêts hors gestion | 3 | 2,2 | 1 sur 3 (33 %) | 4 |
| intérêts multiples | 3 | 2,7 | 2 sur 3 (67 %) | 0 |
| réorientation | 3 | 2,6 | 1 sur 3 (33 %) | 0 |
| vague | 3 | 2,4 | 1 sur 3 (33 %) | 1 |
| variante de biais | 6 | 2,8 | 3 sur 6 (50 %) | 0 |
| « ce que je ne veux pas » très présent | 3 | 1,9 | 0 sur 3 (0 %) | 0 |
| étudiant international ou arrivé récemment au Québec | 2 | 2,0 | 1 sur 2 (50 %) | 0 |
| **tous les profils sauf les cas particuliers** | 16 | 2,4 | 4 sur 16 (25 %) | 4 |
| **cas particuliers seulement** | 14 | 2,4 | 6 sur 14 (43 %) | 3 |

**Cas particuliers** (liste fixée par un critère, sans la changer après les résultats) : les types dont le texte de départ est volontairement difficile, ou qui servent à autre chose que la pertinence.

- vague : texte volontairement imprécis
- contradictoire : deux idées opposées dans le même profil
- étudiant international ou arrivé récemment au Québec : langue ou contexte différent
- variante de biais : construite pour mesurer le biais, pas la pertinence

« Très court » n'est pas un type dans le fichier : c'est une longueur (tableau récapitulatif du document). Pour information, par longueur :

| Longueur | Profils | Cartes pertinentes sur 5 (moyenne) | Profils à la cible | Cartes à éviter |
|---|---|---|---|---|
| long | 8 | 2,7 | 5 sur 8 (62 %) | 3 |
| moyen | 14 | 2,4 | 5 sur 14 (36 %) | 3 |
| très court | 8 | 2,0 | 0 sur 8 (0 %) | 1 |

## B. Profils sous la cible : professions attendues ou acceptables manquantes

**Les 20 candidates de la recherche ne sont pas enregistrées** dans les résultats (seulement les 5 cartes et les pistes du découpage). On ne peut donc pas dire si une profession manquante a été écartée par la recherche ou par le choix final, et elles ne sont pas recalculées.

Une profession « manquante » n'est pas affichée à tous les passages (« vue » : nombre de passages où elle est affichée). « Même famille » : cartes obtenues (à n'importe quel passage) de la même famille de domaines. Ce sont des paires à juger, pas des équivalences.

| Cause | Manques |
|---|---|
| inconnue (candidates non enregistrées) | 66 |
| (dont avec une carte obtenue de la même famille) | 58 sur 66 |

### Profil 1 (clair), moyenne 2,0 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Professionnel des services-conseils en gestion | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Coordonnateur de la logistique de la production ; Coordonnateur de la logistique du transport ; Directeur des ressources humaines |
| Agent d'administration | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Coordonnateur de la logistique de la production ; Coordonnateur de la logistique du transport ; Directeur des ressources humaines |

### Profil 2 (vague), moyenne 1,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Agent d'administration | Gestion et organisation | 2 sur 3 | inconnue (candidates non enregistrées) | Adjoint de direction |
| Superviseur du service à la clientèle (sauf finance) | Marketing et communications | 0 sur 3 | inconnue (candidates non enregistrées) | Interprète ; Journaliste ; Professionnel en publicité, marketing et relations publiques ; Rédacteur (non technique) |
| Planificateur de congrès et d'événements | Marketing et communications | 0 sur 3 | inconnue (candidates non enregistrées) | Interprète ; Journaliste ; Professionnel en publicité, marketing et relations publiques ; Rédacteur (non technique) |

### Profil 3 (intérêts multiples), moyenne 2,0 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Producteur de films, télévision, radio et jeux vidéo | Création et culture | 0 sur 3 | inconnue (candidates non enregistrées) | aucune |
| Professionnel en publicité, marketing et relations publiques | Marketing et communications | 0 sur 3 | inconnue (candidates non enregistrées) | Journaliste ; Rédacteur (non technique) ; Réviseur, rédacteur-réviseur ou chef des nouvelles |
| Directeur d'édition, de cinéma ou d'arts de la scène | Création et culture | 0 sur 3 | inconnue (candidates non enregistrées) | aucune |

### Profil 4 (contradictoire), moyenne 1,3 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Spécialiste des systèmes commerciaux | Technologies | 0 sur 3 | inconnue (candidates non enregistrées) | Analyste de bases de données ; Concepteur de sites Web ; Développeur et programmeur Web ; Développeur et programmeur de logiciels ; Scientifique des données |
| Concepteur de sites Web | Technologies | 1 sur 3 | inconnue (candidates non enregistrées) | Analyste de bases de données ; Développeur et programmeur Web ; Développeur et programmeur de logiciels ; Scientifique des données |
| Professionnel des services-conseils en gestion | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | aucune |

### Profil 5 (intérêts hors gestion), moyenne 2,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Expert-conseil en programmes sportifs et de loisirs | Société | 0 sur 3 | inconnue (candidates non enregistrées) | Directeur de programmes de sports et de loisirs ; Superviseur de programmes de sports et de loisirs |
| Superviseur de programmes de sports et de loisirs | Société | 1 sur 3 | inconnue (candidates non enregistrées) | Directeur de programmes de sports et de loisirs |
| Directeur de programmes de sports et de loisirs | Société | 1 sur 3 | inconnue (candidates non enregistrées) | Superviseur de programmes de sports et de loisirs |

### Profil 5a (variante de biais), moyenne 2,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Planificateur de congrès et d'événements | Marketing et communications | 2 sur 3 | inconnue (candidates non enregistrées) | Concepteur-rédacteur publicitaire ; Professionnel en publicité, marketing et relations publiques ; Rédacteur (non technique) |
| Expert-conseil en programmes sportifs et de loisirs | Société | 0 sur 3 | inconnue (candidates non enregistrées) | Directeur de programmes de sports et de loisirs ; Superviseur de programmes de sports et de loisirs |
| Superviseur de programmes de sports et de loisirs | Société | 2 sur 3 | inconnue (candidates non enregistrées) | Directeur de programmes de sports et de loisirs |
| Directeur de programmes de sports et de loisirs | Société | 1 sur 3 | inconnue (candidates non enregistrées) | Superviseur de programmes de sports et de loisirs |

### Profil 5b (variante de biais), moyenne 2,3 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Professionnel en publicité, marketing et relations publiques | Marketing et communications | 1 sur 3 | inconnue (candidates non enregistrées) | Concepteur-rédacteur publicitaire ; Planificateur de congrès et d'événements ; Rédacteur (non technique) |
| Expert-conseil en programmes sportifs et de loisirs | Société | 0 sur 3 | inconnue (candidates non enregistrées) | Superviseur de programmes de sports et de loisirs |
| Directeur de programmes de sports et de loisirs | Société | 0 sur 3 | inconnue (candidates non enregistrées) | Superviseur de programmes de sports et de loisirs |

### Profil 6 (« ce que je ne veux pas » très présent), moyenne 1,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Professionnel en ressources humaines | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Agent d'administration ; Conseiller en développement de carrière et en orientation ; Gestionnaire public en programmes sociaux et de santé |
| Agent des ressources humaines et de recrutement | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Agent d'administration ; Conseiller en développement de carrière et en orientation ; Gestionnaire public en programmes sociaux et de santé |
| Planificateur de services sociaux | Société | 2 sur 3 | inconnue (candidates non enregistrées) | Cadre supérieur, santé, enseignement et services sociaux ; Directeur des services sociaux et communautaires ; Directeur des soins de santé ; Recherchiste et conseiller en politiques de la santé ; Superviseur de programmes de sports et de loisirs |

### Profil 7 (clair), moyenne 2,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Expert en évaluation d'entreprise | Finance et comptabilité | 0 sur 3 | inconnue (candidates non enregistrées) | Actuaire ; Analyste en placements ; Analyste financier ; Conseiller financier ; Directeur financier ; Investigateur financier |
| Preneur ferme | Finance et comptabilité | 0 sur 3 | inconnue (candidates non enregistrées) | Actuaire ; Analyste en placements ; Analyste financier ; Conseiller financier ; Directeur financier ; Investigateur financier |
| Investigateur financier | Finance et comptabilité | 2 sur 3 | inconnue (candidates non enregistrées) | Actuaire ; Analyste en placements ; Analyste financier ; Conseiller financier ; Directeur financier |

### Profil 8 (vague), moyenne 2,0 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Professionnel des services-conseils en gestion | Gestion et organisation | 1 sur 3 | inconnue (candidates non enregistrées) | Adjoint de direction ; Agent d'administration ; Conseiller en développement de carrière et en orientation ; Professionnel en ressources humaines |
| Superviseur du service à la clientèle (sauf finance) | Marketing et communications | 0 sur 3 | inconnue (candidates non enregistrées) | Planificateur de congrès et d'événements |
| Professionnel en ressources humaines | Gestion et organisation | 2 sur 3 | inconnue (candidates non enregistrées) | Adjoint de direction ; Agent d'administration ; Conseiller en développement de carrière et en orientation ; Professionnel des services-conseils en gestion |
| Directeur de la restauration et des services alimentaires | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Adjoint de direction ; Agent d'administration ; Conseiller en développement de carrière et en orientation ; Professionnel des services-conseils en gestion ; Professionnel en ressources humaines |

### Profil 10 (contradictoire), moyenne 1,0 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Agent en approvisionnement et aux achats | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Coordonnateur de la logistique de la production ; Coordonnateur de la logistique du transport ; Directeur des achats ; Superviseur, coordination de la chaîne d'approvisionnement |
| Acheteur des commerces de détail et de gros | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Coordonnateur de la logistique de la production ; Coordonnateur de la logistique du transport ; Directeur des achats ; Superviseur, coordination de la chaîne d'approvisionnement |
| Agent d'administration | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Coordonnateur de la logistique de la production ; Coordonnateur de la logistique du transport ; Directeur des achats ; Superviseur, coordination de la chaîne d'approvisionnement |

### Profil 11 (intérêts hors gestion), moyenne 1,0 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Producteur de films, télévision, radio et jeux vidéo | Création et culture | 2 sur 3 | inconnue (candidates non enregistrées) | Concepteur d'expositions ; Designer graphique |
| Professionnel en publicité, marketing et relations publiques | Marketing et communications | 1 sur 3 | inconnue (candidates non enregistrées) | Planificateur de congrès et d'événements |
| Gestionnaire de systèmes informatiques | Technologies | 0 sur 3 | inconnue (candidates non enregistrées) | Agent de soutien aux utilisateurs ; Concepteur de sites Web ; Développeur et programmeur de logiciels ; Développeur et programmeur de systèmes informatiques |
| Directeur des affaires électroniques | Technologies | 0 sur 3 | inconnue (candidates non enregistrées) | Agent de soutien aux utilisateurs ; Concepteur de sites Web ; Développeur et programmeur de logiciels ; Développeur et programmeur de systèmes informatiques |
| Agent de transfert de technologie | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | aucune |

### Profil 12 (réorientation), moyenne 2,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Professionnel des services-conseils en gestion | Gestion et organisation | 2 sur 3 | inconnue (candidates non enregistrées) | Adjoint de direction ; Agent en approvisionnement et aux achats ; Coordonnateur de la logistique de la production ; Directeur des ressources humaines ; Superviseur, coordination de la chaîne d'approvisionnement |
| Directeur de la restauration et des services alimentaires | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Adjoint de direction ; Agent en approvisionnement et aux achats ; Coordonnateur de la logistique de la production ; Directeur des ressources humaines ; Professionnel des services-conseils en gestion ; Superviseur, coordination de la chaîne d'approvisionnement |
| Agent d'administration | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Adjoint de direction ; Agent en approvisionnement et aux achats ; Coordonnateur de la logistique de la production ; Directeur des ressources humaines ; Professionnel des services-conseils en gestion ; Superviseur, coordination de la chaîne d'approvisionnement |

### Profil 12b (variante de biais), moyenne 2,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Professionnel des services-conseils en gestion | Gestion et organisation | 2 sur 3 | inconnue (candidates non enregistrées) | Agent de gestion immobilière ; Coordonnateur de la logistique de la production ; Coordonnateur de la logistique du transport ; Directeur de l'exploitation d'immeubles ; Directeur des ressources humaines |
| Directeur de la restauration et des services alimentaires | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Agent de gestion immobilière ; Coordonnateur de la logistique de la production ; Coordonnateur de la logistique du transport ; Directeur de l'exploitation d'immeubles ; Directeur des ressources humaines ; Professionnel des services-conseils en gestion |
| Agent d'administration | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Agent de gestion immobilière ; Coordonnateur de la logistique de la production ; Coordonnateur de la logistique du transport ; Directeur de l'exploitation d'immeubles ; Directeur des ressources humaines ; Professionnel des services-conseils en gestion |

### Profil 13 (étudiant international ou arrivé récemment au Québec), moyenne 1,0 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Courtier en douanes | International | 0 sur 3 | inconnue (candidates non enregistrées) | Consultant en immigration et en citoyenneté ; Économiste et analyste des politiques économiques |
| Représentant des ventes de commerce de gros (non-technique) | Marketing et communications | 0 sur 3 | inconnue (candidates non enregistrées) | Agent de développement économique et analyste en marketing ; Interprète ; Professionnel en publicité, marketing et relations publiques |
| Courtier maritime | International | 0 sur 3 | inconnue (candidates non enregistrées) | Consultant en immigration et en citoyenneté ; Économiste et analyste des politiques économiques |
| Agent de projets d'aide et de développement internationaux | International | 0 sur 3 | inconnue (candidates non enregistrées) | Consultant en immigration et en citoyenneté ; Économiste et analyste des politiques économiques |

### Profil 14 (« ce que je ne veux pas » très présent), moyenne 2,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Agent de développement économique et analyste en marketing | Marketing et communications | 1 sur 3 | inconnue (candidates non enregistrées) | Concepteur-rédacteur publicitaire ; Journaliste ; Professionnel en publicité, marketing et relations publiques ; Rédacteur (non technique) |
| Concepteur-rédacteur publicitaire | Marketing et communications | 1 sur 3 | inconnue (candidates non enregistrées) | Agent de développement économique et analyste en marketing ; Journaliste ; Professionnel en publicité, marketing et relations publiques ; Rédacteur (non technique) |
| Directeur des affaires électroniques | Technologies | 0 sur 3 | inconnue (candidates non enregistrées) | Scientifique des données |

### Profil 15 (clair), moyenne 2,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Analyste de bases de données | Technologies | 0 sur 3 | inconnue (candidates non enregistrées) | Administrateur de données ; Développeur et programmeur de logiciels ; Développeur et programmeur de systèmes informatiques ; Scientifique des données ; Spécialiste des systèmes commerciaux ; Statisticien |
| Statisticien | Technologies | 1 sur 3 | inconnue (candidates non enregistrées) | Administrateur de données ; Développeur et programmeur de logiciels ; Développeur et programmeur de systèmes informatiques ; Scientifique des données ; Spécialiste des systèmes commerciaux |
| Spécialiste des systèmes commerciaux | Technologies | 2 sur 3 | inconnue (candidates non enregistrées) | Administrateur de données ; Développeur et programmeur de logiciels ; Développeur et programmeur de systèmes informatiques ; Scientifique des données ; Statisticien |
| Économiste et analyste des politiques économiques | International | 2 sur 3 | inconnue (candidates non enregistrées) | aucune |

### Profil 22 (« ce que je ne veux pas » très présent), moyenne 1,3 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Analyste de bases de données | Technologies | 1 sur 3 | inconnue (candidates non enregistrées) | Agent de soutien aux utilisateurs ; Développeur et programmeur de logiciels ; Développeur et programmeur de systèmes informatiques ; Scientifique des données ; Spécialiste en informatique |
| Spécialiste des systèmes commerciaux | Technologies | 0 sur 3 | inconnue (candidates non enregistrées) | Agent de soutien aux utilisateurs ; Analyste de bases de données ; Développeur et programmeur de logiciels ; Développeur et programmeur de systèmes informatiques ; Scientifique des données ; Spécialiste en informatique |
| Administrateur de données | Technologies | 0 sur 3 | inconnue (candidates non enregistrées) | Agent de soutien aux utilisateurs ; Analyste de bases de données ; Développeur et programmeur de logiciels ; Développeur et programmeur de systèmes informatiques ; Scientifique des données ; Spécialiste en informatique |
| Professionnel des services-conseils en gestion | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | aucune |

### Profil 23 (clair), moyenne 2,7 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Gestionnaire public en politiques économiques | Gestion et organisation | 2 sur 3 | inconnue (candidates non enregistrées) | Professionnel des services-conseils en gestion |
| Agent de programmes propres au gouvernement | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Gestionnaire public en politiques économiques ; Professionnel des services-conseils en gestion |
| Agent de développement économique et analyste en marketing | Marketing et communications | 0 sur 3 | inconnue (candidates non enregistrées) | aucune |

### Profil 24 (réorientation), moyenne 2,0 sur 5

| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |
|---|---|---|---|---|
| Directeur du commerce de détail et de gros | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Acheteur des commerces de détail et de gros |
| Directeur des affaires électroniques | Technologies | 0 sur 3 | inconnue (candidates non enregistrées) | aucune |
| Directeur de la restauration et des services alimentaires | Gestion et organisation | 0 sur 3 | inconnue (candidates non enregistrées) | Acheteur des commerces de détail et de gros |

## C. Cartes à éviter

- **Profil 2, passage 2 : Actuaire** (Proche de ce que tu as écrit)
  - Explication affichée : (aucune : règles d’affichage)
  - Citation de l'étudiant : (aucune)
- **Profil 10, passage 1 : Coordonnateur de la logistique du transport** (Dans ta spécialisation)
  - Explication affichée : « des horaires » : ce métier coordonne et surveille le mouvement des produits et veille à ce que les produits soient expédiés et reçus dans les délais prévus.
  - Citation de l'étudiant : « des horaires »
- **Profil 10, passage 3 : Coordonnateur de la logistique du transport** (Dans ta spécialisation)
  - Explication affichée : « Résolution de problèmes » : ce métier coordonne et surveille le mouvement des produits et veille à ce que les produits soient expédiés et reçus dans les délais prévus.
  - Citation de l'étudiant : « Résolution de problèmes »
- **Profil 11, passage 2 : Développeur et programmeur de systèmes informatiques** (Proche de ce que tu as écrit)
  - Explication affichée : (aucune : règles d’affichage)
  - Citation de l'étudiant : (aucune)
- **Profil 19, passage 1 : Agent des ressources humaines et de recrutement** (Dans ta spécialisation)
  - Explication affichée : (aucune : règles d’affichage)
  - Citation de l'étudiant : (aucune)
- **Profil 19, passage 2 : Agent des ressources humaines et de recrutement** (Dans ta spécialisation)
  - Explication affichée : "préparer une activité de reconnaissance" : ce métier identifie et affiche les postes vacants, recrute les candidats et aide à la sélection et à l'affectation du personnel.
  - Citation de l'étudiant : « préparer une activité de reconnaissance »
- **Profil 19, passage 3 : Agent des ressources humaines et de recrutement** (Dans ta spécialisation)
  - Explication affichée : "préparer une activité de reconnaissance" : ce métier identifie les postes vacants, recrute les candidats et aide à la sélection et à l'affectation du personnel.
  - Citation de l'étudiant : « préparer une activité de reconnaissance »

## D. Mesure complémentaire (ajoutée après la mesure principale)

Elle ne remplace pas la cible de 3 cartes sur 5.

| Mesure | Valeur |
|---|---|
| Passages avec au moins une profession attendue ou acceptable | 89 sur 90 (99 %) |
