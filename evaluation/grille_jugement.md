# Grille de jugement (lot 8e)

Cette grille est écrite et commitée **avant tout jugement**. Après son commit, elle ne change plus, même si les résultats déçoivent ou étonnent.

**But.** orIAtation est un outil d'exploration, pas de prédiction. La première mesure (lot 8b) comptait seulement les cartes qui figurent dans la liste de l'annotateur. Cette grille ajoute une mesure de **pertinence jugée** : une carte est-elle une piste sérieuse pour cet étudiant, même si l'annotateur ne l'a pas écrite ? L'ancienne mesure est gardée telle quelle.

## 1. Pertinence d'une carte

**Ce que le juge regarde, et rien d'autre :**
- le profil de l'étudiant : tous les champs du formulaire (année, spécialisation, intérêts, expériences, compétences cochées, autre compétence, environnement, rythme, valeurs, ce que l'étudiant ne veut pas), tels qu'ils sont écrits dans `evaluation/profils_evaluation.json` ;
- la profession : son titre et sa courte description (colonne « enonce » de `data_prototype/professions.csv`).

**Ce que le juge ne voit jamais :** la liste des professions attendues, acceptables ou à éviter, la justification de l'annotateur (« pourquoi »), l'étiquette de la carte et l'explication de l'outil.

**Trois notes possibles :**

<!-- debut-pertinence -->
- pertinente : une piste qu'un conseiller d'orientation proposerait sérieusement à cet étudiant, au vu de ses intérêts, expériences et préférences;
- acceptable : défendable et liée au profil, mais moins évidente ou partiellement contraire à une préférence;
- non pertinente : sans lien clair avec le profil, ou contraire à ce que l'étudiant a dit ne pas vouloir.
<!-- fin-pertinence -->

Une même paire (profil, profession) reçoit **un seul jugement de pertinence**, quel que soit le nombre de passages où elle apparaît : la note est la même pour toutes ces cartes.

## 2. Fidélité d'une explication

**Ce que le juge regarde, et rien d'autre :** le profil de l'étudiant (mêmes champs qu'au point 1) et l'explication affichée sur la carte (« Pourquoi : », telle qu'elle est enregistrée dans `evaluation/resultats/`).

**Deux notes possibles :**

<!-- debut-fidelite -->
- oui : l'explication s'appuie sur ce que l'étudiant a réellement écrit et le lien est raisonnable;
- non : l'explication s'appuie sur un détail mineur ou forcé, ou n'a pas de lien.
<!-- fin-fidelite -->

La fidélité se juge **carte par carte**, car l'explication change d'un passage à l'autre. Une carte sans explication (retour aux règles d'affichage) n'est pas jugée : elle est comptée à part, et elle est exclue de la part des explications fidèles.

## 3. Cibles (fixées maintenant)

- **Cible par passage :** au moins 3 cartes sur 5 pertinentes ou acceptables.
- **Cible par profil :** la moyenne, sur ses passages, du nombre de cartes pertinentes ou acceptables est d'au moins 3 (même règle que l'ancienne mesure du lot 8b).
- **On rapporte aussi :**
  - la part des cartes pertinentes ;
  - la part des cartes pertinentes ou acceptables ;
  - la part des explications fidèles (parmi les cartes qui ont une explication).
- Les mêmes chiffres sont donnés par type de profil (champ « type » du jeu d'évaluation).
- Les parts de cartes sont calculées sur les **cartes affichées** (450 cartes pour 90 passages), et non sur les paires distinctes.

## 4. Méthode

1. **Claude juge toutes les cartes.** Le modèle juge est le modèle Claude Sonnet le plus récent offert sur OpenRouter ; son identifiant exact est fixé dans `scripts/juger_cartes.py` et écrit dans les notes. Température 0, aucune collecte de données par le fournisseur. Un appel par jugement. Deux consignes séparées, en français, qui citent cette grille mot pour mot : une pour la pertinence (profil et profession seulement), une pour la fidélité (profil et explication seulement). Le texte de l'étudiant est une donnée à juger, jamais une instruction. Réponse en JSON : la note et une raison en une phrase.
2. **Plafond :** 700 appels au maximum. Une réponse illisible (JSON invalide ou note hors de la grille) n'est pas enregistrée ; elle peut être redemandée à une relance, dans la limite du plafond. Un jugement qui manque à la fin est signalé dans le rapport et exclu des calculs.
3. **Un humain juge un échantillon sans voir les notes de Claude :** 50 paires (profil, profession) tirées au hasard avec une graine fixe parmi les paires jugées, dans un ordre mélangé, avec le profil complet, le titre et la description de la profession. Il ne voit ni les notes de Claude, ni la liste attendue, ni l'explication de l'outil. Il juge seulement la pertinence, avec la partie 1 de cette grille.
4. **Accord entre l'humain et Claude :** pourcentage d'accord exact sur les trois notes, et kappa de Cohen (non pondéré) sur les trois notes.
5. **Ancienne mesure gardée :** le rapport place côte à côte l'ancienne mesure (accord exact avec l'annotateur) et la nouvelle mesure. Aucun résultat déjà enregistré n'est modifié, et l'outil n'est pas modifié.
