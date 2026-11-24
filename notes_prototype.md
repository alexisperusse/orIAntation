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

## 2026-11-23 — Découpage du profil par le modèle de langage

### Mise en place

- **Modèle :** Mistral Small 3.2 (`mistralai/mistral-small-3.2-24b-instruct`) par OpenRouter, dans `llm.py`. Chaque requête demande un fournisseur qui ne collecte pas les données (`provider: data_collection = "deny"`). La clé est lue dans le fichier caché du projet et n'est jamais affichée.
- **Consignes séparées du code :** `prompts/decoupage.md`. Température 0, pour des résultats reproductibles.
- **Test de connexion :** réponse « Bonjour, je suis prêt. » en 0,9 s, avec 33 jetons.
- **Script de test :** `scripts/tester_decoupage.py`, avec 4 profils fictifs écrits pour l'occasion : Best Buy, Sport et camp de jour, B (musique) et C (programmation et environnement).

### Version 1 : le modèle reçoit tout le profil

- **Envoyé au modèle :** l'année, la spécialisation, les intérêts, les expériences, les compétences, les préférences et ce que l'étudiant ne veut pas.
- **Best Buy : 62100 et 21221 sont affichées toutes les deux** (2e et 4e). Avec l'ancien découpage par phrases, elles étaient seulement 9e et 21e dans le classement. La piste « vente de produits technologiques et conseil à la clientèle » fait le lien entre la vente et la technologie.
- **Sport :** « Agent et courtier d'assurance » disparaît. **B :** « Statisticien » disparaît et « Planificateur de congrès et d'événements » apparaît.
- **Défauts :**
  - le modèle invente des idées à partir de la spécialisation, par exemple « animer des ateliers de développement personnel » ;
  - les préférences se glissent dans les pistes, par exemple « Télétravail en analyse de données pour une PME » ;
  - le profil C perd l'environnement dans les pistes « Proche ».

### Version 2 : citations obligatoires

- **Le modèle reçoit seulement** les intérêts, les expériences, les compétences et ce que l'étudiant ne veut pas. La spécialisation et les préférences servent ailleurs : aux règles d'affichage, puis au choix final.
- **Chaque piste doit avoir une « citation »** tirée du profil. Le code vérifie que la citation existe vraiment. Une piste avec une citation introuvable est rejetée. S'il reste moins de 2 pistes valides, on revient au découpage par phrases.
- **Consignes :** d'abord au moins une piste par thème distinct, puis des pistes qui combinent deux thèmes ; de 3 à 6 pistes ; un type de travail, jamais une préférence.
- **Résultats :**
  - plus aucune piste inventée, et plus aucune préférence dans les pistes ;
  - **62100 est affichée en 1re position** pour Best Buy. **21221 n'est plus affichée** : elle passe au 10e rang des candidates, et les places « Dans ta spécialisation » vont à d'autres professions de TI ;
  - l'environnement revient dans les pistes « Proche » du profil C, avec le Directeur de systèmes de gestion des déchets ;
  - 2 pistes fidèles du profil C ont été rejetées. Leur citation, « J'aime analyser des données », raccourcissait la phrase du profil : « J'aime programmer en Python et analyser des données ».
- **Assouplissement :** une citation est maintenant acceptée dans deux cas :
  - elle est copiée mot pour mot du profil ;
  - tous ses mots importants, sans les petits mots comme « le » ou « des », se trouvent dans une même phrase du profil.

  Les mots pris dans deux phrases différentes, les mots absents du profil et les citations tirées de « ce que tu ne veux pas » restent rejetés. Les 13 tests sans réseau réussissent (`python scripts/tester_decoupage.py --secours`).

### Temps de réponse et jetons

| Version | Temps par profil | Jetons par appel |
|---|---|---|
| 1 | 5,4 à 8,4 s | 950 à 1 023 |
| 2 | 4,4 à 9,6 s | 993 à 1 132 |

Environ 800 jetons par appel viennent des consignes. L'attente est visible : l'application affiche un message d'attente.

### Branchement dans l'application

- La recherche utilise les pistes du modèle. Le morceau des compétences compte encore seulement dans la fusion. Si l'appel échoue, ou si la réponse est invalide, l'application revient automatiquement au découpage par phrases et l'indique discrètement.
- La section repliable « Ce que nous avons compris de ton profil » montre les pistes avec leur citation.
- La ligne « Liée à ce que tu as écrit » cite la piste qui a fait monter la profession, avec en dessous « D'après : » et la citation.
- Le découpage est gardé dans la session : le modèle n'est pas rappelé tant que le profil ne change pas.
- L'écran de consentement indique maintenant ce qui est envoyé au modèle de langage.

### ⚠️ Mise en garde

Les consignes ont été ajustées sur ces **4 profils seulement**, et je les ai écrits moi-même. **On arrête d'ajuster sur ces 4 profils.** La suite : des tests de l'utilisateur dans le navigateur avec d'autres profils, puis les 30 profils d'évaluation.

## Tests des profils de développement, 23 novembre

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale** (l'évaluation utilisera 30 profils séparés).

**Total : entre 21 et 28 sur 50, soit environ 2,5 sur 5.** Les notes ont été données par l'utilisateur et par Claude (claude.ai), à partir de copies de la page de résultats dans le navigateur.

**Fichiers :**
- les profils : `profils_dev/profils.json` ;
- les résultats du navigateur : `profils_dev/resultats_2026-11-23_navigateur.md` et `profils_dev/cartes_navigateur_2026-11-23.json` ;
- le diagnostic : `profils_dev/diagnostic_2026-11-23.md`, avec `rejeu_2026-11-23_*.md` et `diagnostic_base.md` ;
- les scripts : `profils_dev/rejouer.py` et `profils_dev/diagnostic_base.py`.

**Constats :**

1. **Points forts :** les pistes sont surtout fidèles, les citations sont présentes, l'anglais est compris, les fautes n'ont pas d'effet sur la recherche, le plan B fonctionne, et aucune piste ne mentionne le genre ni l'origine.
2. **Hubs :** Gestionnaire de systèmes informatiques apparaît dans 5 profils sur 10, Cadre supérieur (commerce) dans 3, et Économiste et analyste des politiques économiques dans 2. La piste moins évidente est un hub 7 fois sur 10, et elle vient au moins 4 fois du bloc des compétences.
3. **Interprétations trop généreuses qui passent la vérification des citations :** jouer devient concevoir, apprendre devient enseigner, animer devient diriger, sortir avec des amis devient organiser des activités sociales, et une case cochée est combinée à un intérêt.
4. **Pièges de mots :** « musique électronique » donne Directeur des affaires électroniques ; « parler devant une foule » donne Interprète.
5. **Des intérêts principaux ne produisent aucune piste**, même quand la profession est dans la base : le théâtre, les langues parlées, la finance durable.
6. **Les deux places « Dans ta spécialisation » sont parfois remplies par des choix médiocres** : Actuaire, Superviseur de commis, Courtier maritime.
7. **Niveaux souvent élevés** (cadre supérieur, directeur) pour des étudiants de 1re et 2e année. Il ne faut pas filtrer mécaniquement par titre : Directeur des opérations du transport a été jugé bon pour le profil 9.
8. **Découpage :** il y a des quasi doublons (profils 4 et 5), et la même citation est reprise par toutes les cartes (profil 5).
9. **Affichage :**
   - a) une piste sans « D'après » dans la section « Ce que nous avons compris » (Inès) ;
   - b) des cartes issues du bloc des compétences, avec un texte brut et sans « D'après » ;
   - c) la section « Ce que nous avons compris » est absente de deux copies ;
   - d) le message du plan B est trop technique.
10. **L'outil ne signale ni un profil mince (Maxime) ni une contradiction (profil 7).** « Ce que tu ne veux pas » et les préférences ne servent pas encore.
11. **La reproductibilité est à vérifier** (voir le diagnostic).

**Diagnostic (résumé de `profils_dev/diagnostic_2026-11-23.md`, 12 appels) :**

- **Reproductibilité :** non reproductible à température 0. Les 3 découpages du profil 7 sont différents, tous avec le fournisseur DeepInfra. Le rejeu redonne les 5 mêmes professions que le navigateur pour seulement 4 profils sur 10.
- **Profil 9 :** le modèle a écrit « j'aime » au lieu de « jaime », et la vérification a rejeté la citation. Il restait 1 piste valide : plan B.
- **Profil 8 :** aucune piste sur les langues parlées n'a été proposée, donc rien n'a été rejeté. Interprète est 5e des candidates, mais elle n'est pas affichée à cause des règles d'affichage.
- **Affichage :**
  - « D'après » est caché quand le texte de la piste est identique à sa citation ;
  - le bloc des compétences n'a jamais de citation ;
  - la section « Ce que nous avons compris » est repliée par défaut.
- **Hubs :** seul Gestionnaire de systèmes informatiques est central dans la base (9e sur 118). Cadre supérieur (commerce) et Économiste sont dans la moyenne : ils montent à cause de la fusion RRF, du bloc des compétences et de la règle de la piste moins évidente.

## Pour la prochaine séance

### Rôle prévu du modèle de langage

1. ~~**Découper le profil en morceaux qui combinent les idées**~~ : **fait le 2026-11-23** (voir plus haut). Reste à le vérifier sur d'autres profils.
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
