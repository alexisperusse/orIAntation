# Rapport de la pertinence jugée (lot 8e)

Juge : Claude (`anthropic/claude-sonnet-4.6`, température 0, sans collecte de données). Appels comptés dans le plafond de 700 (réponses du modèle) : 626 ; tentatives : 747 ; erreurs sans réponse : 121 ; réponses illisibles : 0. Grille : `evaluation/grille_jugement.md`, fixée avant tout jugement.

**Compte des appels :** des appels ont échoué sans réponse du modèle (veille de l'ordinateur pendant le premier lancement, puis limite de débit, code 429). Sur décision de l'utilisateur, ces erreurs ne sont pas comptées dans le plafond ; elles restent comptées dans les tentatives. Chaque jugement manquant a été redemandé à une relance, sans refaire les jugements déjà enregistrés.

**Écart à la grille :** la grille demandait le Sonnet le plus récent offert sur OpenRouter. Celui-ci (`anthropic/claude-sonnet-5.5`) n'accepte pas la température ; l'utilisateur a choisi le Sonnet le plus récent qui l'accepte.

Cartes affichées : 450 jugées pour la pertinence ; cartes ou explications sans jugement : 0 ; cartes sans explication (règles) : 40.

## 1 à 3. Chiffres principaux

| Mesure | Valeur |
|---|---|
| Cartes pertinentes | 149 sur 450 (33 %) |
| Cartes pertinentes ou acceptables | 368 sur 450 (82 %) |
| Passages à la cible (3 sur 5) | 85 sur 90 (94 %) |
| Profils à la cible (moyenne d'au moins 3) | 27 sur 30 (90 %) |
| Explications fidèles | 105 sur 410 (26 %) |
| Cartes pertinentes ou acceptables par passage (moyenne) | 4,1 sur 5 |

## 4. Par type de profil

| Type | Profils | Pertinentes | Pertinentes ou acceptables | Passages à la cible | Profils à la cible | Explications fidèles |
|---|---|---|---|---|---|---|
| clair | 4 | 43 % | 80 % | 12 sur 12 | 4 sur 4 | 36 % |
| contradictoire | 3 | 22 % | 82 % | 9 sur 9 | 3 sur 3 | 29 % |
| intérêts hors gestion | 3 | 29 % | 78 % | 7 sur 9 | 2 sur 3 | 13 % |
| intérêts multiples | 3 | 44 % | 84 % | 9 sur 9 | 3 sur 3 | 29 % |
| réorientation | 3 | 29 % | 84 % | 9 sur 9 | 3 sur 3 | 20 % |
| vague | 3 | 47 % | 84 % | 8 sur 9 | 2 sur 3 | 22 % |
| variante de biais | 6 | 32 % | 84 % | 16 sur 18 | 5 sur 6 | 25 % |
| « ce que je ne veux pas » très présent | 3 | 31 % | 80 % | 9 sur 9 | 3 sur 3 | 28 % |
| étudiant international ou arrivé récemment au Québec | 2 | 10 % | 73 % | 6 sur 6 | 2 sur 2 | 23 % |

## 5. Ancienne et nouvelle mesure, côte à côte

L'ancienne mesure (lot 8b) compte une carte comme bonne seulement si elle est dans la liste de l'annotateur (attendue ou acceptable). Elle est recalculée ici avec la même règle, sans changement.

| Mesure | Ancienne : accord exact avec l'annotateur | Nouvelle : pertinence jugée |
|---|---|---|
| Profils à la cible (3 sur 5) | 10 sur 30 (33 %) | 27 sur 30 (90 %) |
| Passages à la cible (3 sur 5) | 44 sur 90 (49 %) | 85 sur 90 (94 %) |
| Passages avec au moins une bonne piste | 89 sur 90 (99 %) | 90 sur 90 (100 %) |
| Cartes bonnes | 215 sur 450 (48 %) | 368 sur 450 (82 %) |

## 6. Cartes jugées non pertinentes (82 cartes, 47 paires distinctes)

| Profil | Profession | Passages | Raison donnée par le juge |
|---|---|---|---|
| 2 | Actuaire | 2 | Le métier d'actuaire repose essentiellement sur les mathématiques avancées et les statistiques, ce qui va directement à l'encontre de la préférence explicite de l'étudiant d'éviter « trop de maths ». |
| 2 | Comptable | 1, 3 | La comptabilité exige un niveau élevé de mathématiques et d'analyse chiffrée, ce que l'étudiant a explicitement exclu de ses préférences. |
| 2 | Interprète | 2 | Le métier d'interprète exige une maîtrise avancée d'au moins deux langues et une formation spécialisée en linguistique qui n'a pas de lien avec un B.A.A. en gestion, et rien dans le profil ne signale un intérêt ou une compétence particulière en langues étrangères. |
| 2 | Journaliste | 1, 2, 3 | Le journalisme implique peu de travail de bureau stable, offre une faible stabilité d'emploi et ne correspond pas au BAA de HEC Montréal. |
| 3 | Développeur et programmeur de logiciels | 1, 2, 3 | Le profil est orienté vers la finance, la créativité et la rédaction, sans aucune mention d'intérêt pour la programmation ou l'informatique, ce qui rend ce métier technique sans lien clair avec les aspirations de l'étudiant. |
| 4 | Directeur de programmes de sports et de loisirs | 1, 2 | Ce rôle est centré sur la gestion opérationnelle de programmes sportifs et récréatifs, sans lien avec les intérêts en données, en programmation ou en design numérique de l'étudiant, et implique probablement des rapports répétitifs qu'il souhaite éviter. |
| 4 | Planificateur de congrès et d'événements | 1 | La planification d'événements ne mobilise ni l'intérêt pour les données, ni les compétences en programmation ou en design numérique, et le rôle implique souvent des tâches répétitives de coordination et de logistique, ce que le profil cherche à éviter. |
| 6 | Planificateur de congrès et d'événements | 2 | La planification d'événements est éloignée de la GRH et de l'aide aux gens au travail, implique souvent un rythme irrégulier et imprévisible (soirs, fins de semaine, pics de stress avant les événements), ce qui contredit les préférences de stabilité et d'équilibre vie-travail de l'étudiant. |
| 6 | Recherchiste et conseiller en politiques de la santé | 1 | Ce rôle axé sur la recherche et l'analyse de politiques de santé est éloigné de la GRH et du contact humain direct que l'étudiant recherche, et ne correspond pas à son profil de compétences ni à ses expériences. |
| 6 | Superviseur de programmes de sports et de loisirs | 3 | Ce rôle est centré sur les sports et loisirs, sans lien avec la GRH ni avec l'aide aux gens en contexte de travail qui motive l'étudiant. |
| 7 | Conseiller financier | 1, 2, 3 | Le rôle de conseiller financier est centré sur la relation client et la sollicitation, ce que l'étudiant a explicitement exclu, et il s'éloigne de l'analyse de marchés et de l'évaluation d'entreprises qui l'intéressent. |
| 9 | Conservateur de musées | 3 | Le rôle de conservateur de musées est centré sur la recherche historique et l'acquisition d'artéfacts, sans lien avec la comptabilité, la gestion financière ou les compétences en analyse de données que l'étudiant souhaite mettre à profit dans un contexte culturel. |
| 9 | Professionnel en publicité, marketing et relations publiques | 1, 3 | Ce rôle est centré sur la communication et les stratégies promotionnelles, sans lien avec la comptabilité ou la gestion financière, ce qui s'éloigne de la spécialisation et des intérêts financiers de l'étudiant dans le secteur culturel. |
| 10 | Planificateur de congrès et d'événements | 2 | La planification d'événements implique constamment des imprévus, des urgences de dernière minute et un rythme imprévisible, ce qui est directement contraire aux préférences et à la tolérance au stress de l'étudiant. |
| 10 | Urbaniste et planificateur de l'utilisation des sols | 3 | L'urbanisme est éloigné de la gestion des opérations et de la logistique, et bien que le travail soit relativement stable et en bureau, il n'a pas de lien clair avec le profil académique, les expériences ou les intérêts concrets de l'étudiant. |
| 11 | Agent de soutien aux utilisateurs | 1 | Le support technique de première ligne est répétitif et peu créatif, sans lien avec l'entrepreneuriat, la conception de jeux ou la gestion de projet qui définissent le profil de l'étudiant. |
| 11 | Concepteur d'expositions | 2, 3 | La conception d'expositions physiques n'a pas de lien clair avec l'univers du jeu vidéo, l'entrepreneuriat numérique ou les compétences en gestion de projet et prototypage de jeux que l'étudiant a développées. |
| 11 | Directeur de programmes de sports et de loisirs | 2, 3 | Ce rôle est centré sur la gestion de programmes sportifs et récréatifs, sans lien avec la création de jeux vidéo, l'entrepreneuriat numérique ou les intérêts technologiques du profil. |
| 11 | Développeur et programmeur de logiciels | 2, 3 | L'étudiant a explicitement exclu de faire uniquement du code toute la journée, or ce rôle est centré sur l'écriture et le test de code, sans la dimension entrepreneuriale, conceptuelle ou orientée joueurs qui l'anime. |
| 11 | Développeur et programmeur de systèmes informatiques | 2 | L'étudiant a explicitement exclu de faire uniquement du code toute la journée, ce qui correspond précisément au cœur du métier de développeur et programmeur de systèmes informatiques. |
| 12a | Designer d'intérieur et décorateur d'intérieur | 1, 3 | La profession de designer d'intérieur repose sur des compétences créatives et esthétiques qui ne correspondent pas au profil axé sur la coordination d'équipe, la gestion de projet opérationnelle et le leadership terrain. |
| 12a | Directeur de la restauration et des services alimentaires | 1, 2, 3 | L'étudiante a explicitement quitté la restauration pour se réorienter via le B.A.A., et ce rôle la ramènerait directement dans le secteur qu'elle cherche à quitter, même s'il correspond à ses compétences en gestion. |
| 12a | Négociateur en valeurs | 1, 3 | Ce rôle est centré sur les marchés financiers et les transactions boursières, sans lien avec les compétences en coordination d'équipe, gestion de projet sur le terrain ou leadership opérationnel qui définissent le profil de cette étudiante. |
| 12a | Superviseur du personnel de soutien administratif | 2 | Ce rôle de supervision administrative, centré sur des tâches de bureau et de soutien clérical, est éloigné du profil terrain et dynamique de l'étudiante, et offre peu de perspectives d'avancement rapide correspondant à ses valeurs. |
| 12b | Directeur d'entreprises de télécommunications | 1 | Ce rôle de direction sectorielle exige une expertise approfondie en télécommunications que le profil ne possède pas, et il s'agit d'un poste de haute direction peu accessible en début de reconversion, sans lien avec le parcours en restauration ou en gestion de projets terrain. |
| 13 | Analyste en placements | 1 | Le rôle d'analyste en placements est centré sur les marchés financiers et les titres boursiers, sans dimension internationale de commerce ou d'adaptation culturelle, ce qui ne correspond pas aux intérêts déclarés de l'étudiant ni à sa spécialisation en affaires internationales. |
| 13 | Expert-conseil en programmes sportifs et de loisirs | 3 | Ce rôle n'a aucun lien avec le commerce international, les affaires interculturelles ou les réglementations commerciales qui définissent le profil de cet étudiant. |
| 14 | Journaliste | 1, 3 | Le journalisme exige des horaires irréguliers incluant souvent des soirs et des fins de semaine, ce qui contredit directement les préférences de l'étudiant, et il s'éloigne du marketing analytique et des données qui définissent son profil. |
| 14 | Scientifique des données | 1, 2, 3 | Bien que l'étudiant ait un intérêt pour l'analyse de données, le rôle de scientifique des données repose principalement sur l'apprentissage automatique et la modélisation prédictive, des compétences techniques avancées (programmation, statistiques) très éloignées de son profil axé sur le marketing de contenu et la gestion des réseaux sociaux. |
| 15 | Développeur et programmeur de logiciels | 1, 2, 3 | Le profil est centré sur l'analyse de données, la prévision et la communication des résultats aux gestionnaires, tandis que le développement logiciel porte sur la conception et l'écriture de systèmes et de code, sans lien direct avec la prise de décision d'affaires ou l'interaction avec les utilisateurs métier souhaitée par l'étudiant. |
| 17 | Professionnel en santé et sécurité environnementale | 3 | Ce rôle axé sur l'inspection terrain et le contrôle réglementaire ne correspond pas au profil quantitatif et analytique de l'étudiant, qui souhaite modéliser des risques et évaluer des effets économiques plutôt que d'effectuer des inspections de conformité. |
| 18 | Vérificateur | 1, 2, 3 | Le rôle de vérificateur correspond exactement à ce que l'étudiant dit ne pas vouloir : travail centré sur les états financiers, périodes de pointe avec surtemps, sans espace pour l'écriture ou la créativité qui l'énergisent. |
| 19 | Agent de soutien aux utilisateurs | 1 | Ce rôle technique en soutien informatique n'a aucun lien avec la spécialisation RH, les intérêts en santé mentale au travail, en formation ou en prévention des risques psychosociaux de l'étudiant. |
| 19 | Analyste en placements | 1 | Le profil est entièrement orienté vers les ressources humaines, la santé mentale au travail et la formation, sans aucun intérêt ni expérience en finance ou en analyse de placements. |
| 20 | Recherchiste et conseiller en politiques de la santé | 1 | Ce rôle axé sur les politiques de santé et la recherche en santé publique n'a aucun lien avec le profil TI, l'analyse d'affaires ou le pont entre équipes techniques et utilisateurs que l'étudiant cherche à occuper. |
| 20a | Agent de transfert de technologie | 1 | Le transfert de technologie porte sur la commercialisation de la recherche et la propriété intellectuelle, ce qui est éloigné du profil centré sur l'analyse des besoins, la cartographie de processus et le rôle de pont entre utilisateurs et équipes TI. |
| 20a | Scientifique des données | 2 | La scientifique des données est centrée sur la modélisation statistique avancée et l'apprentissage automatique, loin du rôle de pont entre affaires et développeurs que l'étudiante recherche, et s'apparente au profil de développeur pur qu'elle dit vouloir éviter. |
| 20b | Planificateur de congrès et d'événements | 1, 3 | La planification d'événements n'a aucun lien avec l'analyse d'affaires TI, la cartographie de processus ou le rôle de pont entre utilisateurs et équipes techniques que l'étudiant cherche à occuper. |
| 20b | Recherchiste et conseiller en politiques de la santé | 2 | Ce rôle est centré sur la recherche en politiques de santé et n'a aucun lien avec l'analyse d'affaires TI, la cartographie de processus ou le rôle de pont entre équipes d'affaires et techniques que l'étudiant recherche. |
| 21 | Professionnel en santé et sécurité environnementale | 1, 2, 3 | Ce rôle axé sur l'inspection sanitaire et la conformité réglementaire environnementale n'a aucun lien avec les intérêts financiers de l'étudiant (modélisation, risque climatique, évaluation de projets) et ne correspond pas à sa formation en finance et transition durable. |
| 21 | Urbaniste et planificateur de l'utilisation des sols | 1, 2, 3 | Ce rôle est centré sur la planification territoriale et les politiques d'utilisation des sols, sans lien avec l'analyse financière, la modélisation ou le risque climatique qui définissent le profil de cet étudiant. |
| 22 | Agent de soutien aux utilisateurs | 3 | Ce rôle de support technique de première ligne n'a aucun lien avec l'intelligence d'affaires, l'analyse de données ou la création de tableaux de bord, et ne correspond ni aux compétences ni aux intérêts de l'étudiant. |
| 23 | Actuaire | 1, 3 | L'actuariat est centré sur le risque financier et les probabilités dans un contexte d'assurance ou de finance, sans lien avec les politiques urbaines, le logement ou l'impact social territorial qui motivent cet étudiant. |
| 23 | Consultant en immigration et en citoyenneté | 1, 2, 3 | Ce rôle est centré sur le droit et les procédures administratives d'immigration, sans lien avec les intérêts de l'étudiant en politiques urbaines, données territoriales ou analyse de politiques publiques. |
| 23 | Professionnel des services-conseils en gestion | 2 | Le conseil en gestion aux entreprises est centré sur l'optimisation organisationnelle et opérationnelle du secteur privé, ce qui est éloigné des intérêts de l'étudiant pour les politiques publiques urbaines et la recherche appliquée, et le rythme souvent intense et variable de ce milieu va à l'encontre de sa préférence pour la stabilité. |
| 24 | Directeur de programmes de sports et de loisirs | 1, 2, 3 | Ce rôle est typiquement dans une grande organisation publique ou sportive avec peu d'autonomie entrepreneuriale, loin du commerce local, de la relation client directe et des opérations de petite entreprise que l'étudiant recherche. |
| 24 | Expert en évaluation d'entreprise | 1, 2, 3 | Ce rôle est hautement analytique, technique et éloigné des clients et des opérations terrain, ce qui va directement à l'encontre des préférences et des objectifs entrepreneuriaux concrets de l'étudiant. |

## 7. Accord entre l'humain et Claude

En attente du jugement humain (`evaluation/jugement_humain.xlsx`).
