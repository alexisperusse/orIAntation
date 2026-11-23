# Notes du prototype

## 2026-11-22 — Test raté d'un profil sportif et corrections

### Le test raté

Profil testé :

- Spécialisation : Marketing.
- Intérêts : « J'adore le sport, surtout le soccer. J'aime aider les autres et m'impliquer dans ma communauté. »
- Expériences : « Entraîneur de soccer pour des enfants pendant trois étés. Bénévole dans une banque alimentaire. »
- Compétences : Communication orale, Travail d'équipe, Leadership.

Les 5 professions affichées étaient : Statisticien, Agent de soutien aux utilisateurs, Directeur des services sociaux et communautaires, Directeur de la restauration et des services alimentaires, Directeur d'entreprises de télécommunications. Aucune ne venait du marketing, et aucune ne parlait de sport.

### Diagnostic

1. **Aucune profession de sport dans la liste.** Les 114 professions n'en contenaient aucune. Pour les morceaux sur le soccer, le modèle renvoyait donc la profession « la moins mauvaise ». Les scores étaient de 0,36 à 0,39, alors qu'une bonne correspondance se situe autour de 0,50 à 0,60.
2. **Des pièges de mots.** « Banque alimentaire » menait à « Directeur de banques » et à « Directeur de la restauration et des services alimentaires ». Le morceau des compétences, trop général, menait aux télécommunications.
3. **Le « tour de rôle » faisait monter ces erreurs.** Il prenait la 1re profession de chaque morceau, même quand elle correspondait très mal au morceau.
4. **La spécialisation n'était pas utilisée.** La meilleure profession de marketing était 5e dans la fusion, mais seulement 15e parmi les candidates.

### Changements

- **Données.** Quatre professions ont été ajoutées à partir du fichier officiel SIPeC :
  - 50012.00, 41406.01 et 41406.03, dans un nouveau domaine « Sports et loisirs » ;
  - 41403.07, en « Santé et services sociaux ».

  La liste passe de 114 à 118 professions.
- **Seuil de démarquage (`SEUIL_DEMARQUAGE = 2.5` dans `recherche.py`).** Une profession n'est prise « à tour de rôle » pour un morceau que si elle se démarque assez des autres pour ce morceau, selon le calcul (score − moyenne) ÷ écart-type. Ce seuil a été fixé sur 11 exemples : les mauvaises correspondances étaient à 2,3, les bonnes à 2,7 ou plus.
- **Le morceau des compétences** compte seulement dans la fusion, jamais dans le tour de rôle.
- **Familles de domaines** (dans `app.py`) : Finance et comptabilité ; Marketing et communications ; Gestion et organisation ; Technologies ; International ; Création et culture ; Société.
- **Cinq professions affichées dans un ordre fixe, avec une étiquette chacune :**
  - avec une spécialisation : 2 « Proche de ce que tu as écrit », 2 « Dans ta spécialisation » (cherchées parmi toutes les professions), 1 « Piste moins évidente » (d'une autre famille que la spécialisation, cherchée parmi toutes les professions) ;
  - avec « Je ne sais pas encore » : 4 « Proche de ce que tu as écrit », 1 « Piste moins évidente » (d'une autre famille que la 1re profession).

### Résultat après les changements (même profil)

1. Directeur de programmes de sports et de loisirs : Proche de ce que tu as écrit
2. Superviseur de programmes de sports et de loisirs : Proche de ce que tu as écrit
3. Professionnel en publicité, marketing et relations publiques : Dans ta spécialisation
4. Agent et courtier d'assurance : Dans ta spécialisation
5. Cadre supérieur, santé, enseignement et services sociaux : Piste moins évidente

### Correction : la règle des familles absentes

Un second test (coach de soccer et animateur de camp de jour, spécialisation Marketing) donnait encore une « piste moins évidente » de la famille Société, comme les deux premières professions. La règle des familles absentes avait seulement été proposée, jamais programmée. La piste doit maintenant venir d'une famille **absente des 4 autres professions affichées** et différente de celle de la spécialisation. Elle vient alors de Gestion et organisation.

Point à surveiller : la meilleure profession d'une famille absente peut correspondre faiblement au profil, par exemple « Agent de soutien aux utilisateurs » pour un profil sportif.

### ⚠️ Mise en garde

Les ajouts de professions et le seuil de démarquage ont été décidés **après avoir vu un test raté**. Ils risquent donc d'être trop bien ajustés à ce profil précis. **Ils devront être vérifiés sur les 30 profils d'évaluation** avant d'être considérés comme valables.

## Pour la prochaine séance

### Rôle prévu du modèle de langage

1. **Découper le profil en morceaux qui combinent les idées**, au lieu de couper phrase par phrase. Par exemple, « vente et technologie » doit former un seul morceau, pour que la recherche trouve les métiers qui se trouvent au croisement des deux.
2. **Choisir la piste moins évidente parmi les familles absentes, en expliquant son lien avec le profil.** Aujourd'hui, la règle prend la meilleure profession des familles qui restent, même si elle correspond faiblement au profil.
3. **Choisir les appellations d'emploi les plus parlantes** pour l'étudiant, au lieu des 3 premières de la liste.
4. **Reformuler les énoncés peu lisibles**, tout en gardant l'énoncé officiel accessible.
5. **Écarter les professions « Dans ta spécialisation » qui correspondent mal au profil.** Par exemple, « Agent et courtier d'assurance » pour un profil sportif.

### Tests manuels de l'utilisateur

**Test 1 : sport, coach de soccer et animateur de camp de jour (spécialisation Marketing)**

- Avant la correction, la piste moins évidente était « Cadre supérieur, santé, enseignement et services sociaux ». Elle venait de la famille Société, comme les deux premières professions.
- Après la correction, le profil a été reproduit avec un texte reformulé :

  | # | Étiquette | Profession | Famille |
  |---|---|---|---|
  | 1 | Proche de ce que tu as écrit | Directeur de programmes de sports et de loisirs | Société |
  | 2 | Proche de ce que tu as écrit | Directeur des services sociaux et communautaires | Société |
  | 3 | Dans ta spécialisation | Professionnel en publicité, marketing et relations publiques | Marketing et communications |
  | 4 | Dans ta spécialisation | Superviseur du service à la clientèle (sauf finance) | Marketing et communications |
  | 5 | Piste moins évidente | Cadre supérieur, commerce et services à la clientèle | Gestion et organisation |

- Ce qui manquait : une piste moins évidente qui vienne vraiment d'une autre famille. C'est corrigé.

**Test 2 : vendeur chez Best Buy (spécialisation Technologies de l'information)**

- Résultats affichés, **avant la correction** de la piste moins évidente :

  | # | Étiquette | Profession | Domaine | Liée à |
  |---|---|---|---|---|
  | 1 | Proche de ce que tu as écrit | Agent de transfert de technologie | Entrepreneuriat | « J'aime la technologie découvrir de nouvelles choses et partager mes connaissances » |
  | 2 | Proche de ce que tu as écrit | Superviseur des ventes de commerce de détail | Marketing et ventes | « J'ai déjà été vendeur chez Best Buy » |
  | 3 | Dans ta spécialisation | Agent de soutien aux utilisateurs | Technologies de l'information | |
  | 4 | Dans ta spécialisation | Développeur et programmeur de systèmes informatiques | Technologies de l'information | |
  | 5 | Piste moins évidente | Cadre supérieur, commerce et services à la clientèle | Entrepreneuriat | |

- La piste moins évidente venait de la même famille (Gestion et organisation) que la 1re profession. C'est le même bogue que dans le test 1, corrigé depuis.
- **Évaluation de l'utilisateur : 3 ou 4 pistes pertinentes sur 5.**
- Ce qui manquait : **Spécialiste des ventes techniques de commerce de gros** (62100.00) et **Spécialiste des systèmes commerciaux** (21221.00). Ces deux professions sont déjà dans la liste. Le problème vient donc de la recherche, qui ne fait pas le lien entre la vente et la technologie (voir le point 1 ci-dessus), et non des données.
- **Énoncé à reformuler** : celui du Superviseur des ventes de commerce de détail (62010.00) contient des codes du gouvernement entre parenthèses, par exemple « (64.100) Vendeurs/vendeuses et décorateurs-étalagistes… » et « (65.102) Garnisseurs/garnisseuses de tablettes… ». Ces codes ne sont pas parlants pour un étudiant (voir le point 4 ci-dessus).
