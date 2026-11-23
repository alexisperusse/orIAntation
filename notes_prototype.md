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
