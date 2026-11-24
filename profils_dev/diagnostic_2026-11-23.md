# Diagnostic du 23 novembre 2026 (sans correction)

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**
> Sources :
> - [rejeu_2026-11-23_tous_x1.md](rejeu_2026-11-23_tous_x1.md) : les 10 profils, 1 fois ;
> - [rejeu_2026-11-23_profil7_x2.md](rejeu_2026-11-23_profil7_x2.md) : le profil 7, 2 fois de plus ;
> - [diagnostic_base.md](diagnostic_base.md) : la base de professions, sans réseau ;
> - le code d'`app.py`, lu sans modification.
>
> Appels au modèle : **12** (10 + 2). Aucun fichier existant n'a été modifié, sauf `notes_prototype.md`.

## Ce qui a été réutilisé, et ce qui manque dans le code existant

- **Sélection des 5 professions :** `choisir_resultats` est lue dans `app.py` sans modification, avec `charger_choix_de_app()` de `scripts/tester_decoupage.py`. Cette fonction lit le code sans lancer Streamlit. Il n'a pas fallu restructurer `app.py`.
- **`llm.py` ne donne pas accès à tout.** `decouper_profil()` ne renvoie :
  - ni la réponse brute ;
  - ni le fournisseur ;
  - ni la raison de fin de la réponse ;
  - ni la liste des pistes rejetées quand le plan B est déclenché (seulement les nombres, dans le message d'erreur).

  `rejouer.py` fait donc l'appel lui-même, avec exactement le même contenu (`llm.requete`, `llm.messages_decoupage`, température 0, 600 jetons). Il applique ensuite les mêmes fonctions de vérification : `lire_json_decoupage`, `citation_trouvee` et `decoupage_par_phrases`.

## 3.2 Reproductibilité

**Mêmes 5 professions que dans le navigateur :** dans le même ordre pour les profils 5, 8, 9 et 10, mais différentes pour les 6 autres.

| Profil | Professions en commun avec le navigateur |
|---|---|
| 1 | 4 sur 5 (Rédacteur (non technique) remplacé par Scientifique des données) |
| 2 | 3 sur 5 |
| 3 | 1 sur 5. Cette fois, pas de piste inventée « concevoir des jeux vidéo » |
| 4 | 4 sur 5 (Statisticien remplacé par Scientifique des données) |
| 6 | 3 sur 5. Cette fois, le théâtre donne 2 pistes, et Directeur d'édition, de cinéma ou d'arts de la scène est **1er** |
| 7 | 3, puis 3, puis 5 sur 5 selon la répétition |

**Profil 7, les 3 découpages à température 0 :** ils sont **tous différents**. Il y a les mêmes 3 thèmes, mais avec d'autres mots et d'autres citations : « travail en solo et concentration », « travail concentré et autonome », « travailler seul et concentré ». Seul le 3e redonne exactement les 5 cartes du navigateur.

**Fournisseur :** **DeepInfra** pour les 12 appels, d'après le champ `provider` de la réponse d'OpenRouter. Le fournisseur des tests du navigateur n'est pas connu : l'application ne le note pas. La température 0 ne garantit donc pas le même résultat, même avec le même fournisseur.

**Temps :** de 6,6 à 25,2 secondes par appel, soit plus qu'hier (4 à 10 s).

## 3.3 Profil 9 : pourquoi le plan B ?

**Ton hypothèse est confirmée en partie.** Réponse brute :
- piste 1 : « livraison de marchandises », citation « livreur 1 an », acceptée ;
- piste 2 : « gestion de la logistique », citation **« j'aime les camion pis la logistique »**, rejetée.

Le modèle a ajouté l'apostrophe : il a écrit « j'aime » au lieu de « jaime ». En revanche, il a gardé « camion » au singulier. La vérification découpe « j'aime » en « j » + « aime », alors que le profil contient le mot « jaime ». Le mot « aime » est donc introuvable, et la citation est rejetée. Il reste 1 piste valide, moins que le minimum de 2 : c'est le plan B.

## 3.4 Profil 8 : pourquoi rien sur les langues parlées ?

**Le modèle n'a proposé aucune piste sur les langues parlées, ni sur le voyage. Rien n'a été rejeté.** Il a fait seulement 2 pistes, sous le minimum de 3 demandé par les consignes : « guider des touristes dans une ville » et « enseigner des langues ». La phrase « I speak English, Spanish and Catalan » est ignorée.

Pourtant, cette phrase seule donne **Interprète en 1re position** (similarité 0,48).

Avec les pistes du modèle, Interprète est **5e des 20 candidates** et 5e du classement fusionné. Elle n'est quand même pas affichée, pour trois raisons :
- avec une spécialisation, il y a seulement 2 places « Proche » ;
- les 2 places « Dans ta spécialisation » vont au domaine Affaires internationales ;
- la piste moins évidente prend la 1re profession d'une famille absente dans le classement fusionné. C'est Professionnel en publicité, marketing et relations publiques, 1re grâce au bloc des compétences.

Même en ajoutant à la main une piste « parler plusieurs langues », sans appel au modèle, Interprète n'est que 3e des candidates.

## 3.5 Inès : une piste sans « D'après »

**Hypothèse confirmée par le code.** Dans `app.py:394`, la ligne « D'après » s'affiche seulement si `piste["citation"] != piste["texte"]`. Une piste dont le texte est **identique** à sa citation s'affiche donc seule. C'était voulu pour le plan B, où texte et citation sont la même phrase. Mais cela se produit aussi quand le modèle reprend la citation telle quelle comme piste, comme « trouver des façons de faire plus efficaces ». Une citation vide est impossible : elle aurait été rejetée.

## 3.6 Cartes issues du bloc des compétences

**Le mécanisme est confirmé dans le code :**
- `app.py:318` construit le texte « Mes compétences : … » ;
- `recherche.py:272` attache à chaque profession le morceau où elle est le mieux classée, et ce morceau peut être celui des compétences ;
- `app.py:414-415` cherche une citation dans le dictionnaire des pistes. Le bloc des compétences n'y est pas, donc il n'y a pas de « D'après ».

Que ce bloc compte seulement dans la fusion était **voulu pour la recherche**. Son affichage brut, sans « D'après », n'a jamais été décidé : c'est un effet de bord.

Dans le rejeu, la carte vient de ce bloc 5 fois : la piste moins évidente des profils 3, 8, 9 et 10, et une place « Dans ta spécialisation » du profil 2.

## 3.7 Section « Ce que nous avons compris » repliée ?

**Oui.** `app.py:387` appelle `st.expander(...)` sans `expanded=`. La valeur par défaut de Streamlit est `expanded: bool = False` (`streamlit/elements/layouts.py:1890`). La section est donc repliée au départ, et une copie de la page sans l'ouvrir ne contient pas les pistes. C'est très probablement ce qui s'est passé pour les profils 1 et 6.

## 3.8 Hubs, d'après les vecteurs (sans appel)

Similarité moyenne avec les 117 autres professions. La médiane est de 0,568.

| Rang | Profession | Similarité moyenne |
|---|---|---|
| 1 | Directeur des achats | 0,627 |
| 2 | Agent d'administration | 0,621 |
| 3 | Directeur de banques et d'autres services de placements | 0,617 |
| 4 | Directeur du crédit | 0,614 |
| 5 | Directeur des relations publiques | 0,614 |
| 6 | Directeur du marketing | 0,611 |
| 7 | Agent des ressources humaines et de recrutement | 0,611 |
| 8 | Directeur des ventes corporatives | 0,605 |
| **9** | **Gestionnaire de systèmes informatiques** | **0,604** |
| 10 | Directeur financier | 0,604 |

| Profession surveillée | Rang sur 118 | Similarité moyenne |
|---|---|---|
| Gestionnaire de systèmes informatiques | **9** | 0,604 |
| Cadre supérieur, commerce et services à la clientèle | **57** | 0,570 |
| Économiste et analyste des politiques économiques | **61** | 0,568 |

**Conclusion :** seul Gestionnaire de systèmes informatiques est un vrai hub de la base. Cadre supérieur (commerce) et Économiste sont dans la moyenne. Ils montent à cause de la **fusion RRF**, qui favorise ce qui est moyennement classé partout, avec en plus le bloc des compétences. La **règle de la piste moins évidente** les ramène ensuite, puisqu'elle prend la 1re profession d'une famille absente dans le classement fusionné.

**Preuve, profil 8 :** le classement fusionné commence par Professionnel en publicité, Cadre supérieur (commerce), puis Conseiller en développement de carrière, tous trois rattachés au bloc des compétences. Ils passent devant Traducteur et Interprète.

## 3.9 Couverture de la base

**Par famille :**

| Famille | Professions |
|---|---|
| Gestion et organisation | 33 |
| Finance et comptabilité | 23 |
| Marketing et communications | 20 |
| Technologies | 15 |
| Société | 15 |
| Création et culture | 7 |
| International | 5 |

Le détail par domaine est dans [diagnostic_base.md](diagnostic_base.md).

**Affaires internationales (5 professions) :** Courtier en douanes, Courtier maritime, Économiste et analyste des politiques économiques, Consultant en immigration et en citoyenneté, Agent de projets d'aide et de développement internationaux.

**Présentes dans la base :** Interprète (51114.03), Traducteur (51114.01) et Directeur d'édition, de cinéma ou d'arts de la scène (50011.00).

**Fichiers SIPeC complets :** sur 900 profils, 118 contiennent au moins un des mots cherchés, et **93 sont absents** de notre base. Aucun profil ne contient « ESG ». Professions absentes qui auraient convenu :

| Profil | Code SIPeC | Profession (titre tiré de l'énoncé) |
|---|---|---|
| **5** | 41400.04 | Agents de programmes et de politiques de la science (appellations : « consultant en développement durable », « chargé de projet en environnement ») |
| **5** | 20011.02 | Directeurs de service des sciences (« gestionnaire en développement durable ») |
| **6** | 51120.04 | Directeurs artistiques (cinéma, diffusion et arts de la scène) |
| **6** | 53121.02 | Professeurs d'art dramatique |
| **6** | 53121.01 | Acteurs et comédiens. Moins proche d'un B.A.A. |
| **8** | 64320.01 | Guides touristiques |
| **8** | 64310.00 | Conseillers en voyages |
| **8** | 62022.00 | Superviseurs des services d'hébergement, de voyages et de tourisme |
| **8** | 51114.02 | Terminologues |
| **8** | 41409.05 | Linguistes |
| **8** | 53100.03 | Interprètes de musée |

Aucune profession SIPeC ne correspond directement à la finance durable : le mot « durable » n'apparaît que dans 6 profils, tous scientifiques ou de gestion de programmes.

## Corrections proposées (non faites), par ordre de priorité

1. **Reproductibilité.**
   - Fixer le fournisseur : `provider.order` avec `allow_fallbacks: false`.
   - Ajouter un `seed` si le fournisseur l'accepte.
   - Noter le fournisseur et la réponse brute en mémoire de session.
   - Pour l'évaluation, faire chaque profil au moins 3 fois.
2. **Bloc des compétences et piste moins évidente.**
   - Ne plus attacher une carte au bloc des compétences, ou l'afficher « D'après tes compétences cochées ».
   - Choisir la piste moins évidente parmi les professions liées à une **vraie piste**, et non dans tout le classement fusionné.
   - Envisager une pénalité de centralité, en soustrayant la similarité moyenne, pour Gestionnaire de systèmes informatiques.
3. **Vérification des citations.** Ignorer les apostrophes d'élision (« j'aime » = « jaime ») et les pluriels simples. Le plan B du profil 9 disparaîtrait.
4. **Consignes de découpage.**
   - Garder le verbe de l'étudiant : jouer n'est pas concevoir, apprendre n'est pas enseigner.
   - Ne jamais combiner une case cochée avec un intérêt.
   - Une piste par phrase importante, y compris les langues parlées.
   - Pas deux pistes avec la même citation.
   - Respecter le minimum de 3 pistes, ou relever `MIN_PISTES_VALIDES`.
5. **Places « Dans ta spécialisation ».** Prévoir un score minimal, sinon laisser la place à une piste « Proche » (tâche e prévue).
6. **Affichage.**
   - Toujours afficher « D'après », en comparant les textes normalisés, ou en écrivant « (tes mots) ».
   - Ouvrir la section « Ce que nous avons compris » par défaut.
   - Message du plan B plus simple, par exemple « On a lu ton profil phrase par phrase. ».
7. **Base de professions.** Ajouter au moins 41400.04, 64320.01, 64310.00 et 51120.04 avec `scripts/creer_professions.py`, puis recalculer l'index.
8. **À plus long terme.**
   - Signaler un profil mince ou contradictoire.
   - Utiliser « ce que tu ne veux pas » et les préférences.
   - Retirer les mentions de genre et d'origine **avant** l'envoi au fournisseur (profil 10).
