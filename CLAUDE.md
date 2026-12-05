# CLAUDE.md : mémoire du projet orIAntation

À lire au début de chaque nouvelle conversation.

## Contexte

- Prototype de cours (**TECH 60711, HEC Montréal**) d'un assistant d'exploration de carrière pour des étudiants du B.A.A. Nom de l'application : **orIAntation**.
- Projet fictif. **Les profils d'étudiants sont fictifs.** Les descriptions de professions viennent des fichiers officiels SIPeC 2022 du gouvernement du Canada (dossier `Data/`).
- Interface en français, avec Streamlit.

## Règles de l'utilisateur (à respecter en tout temps)

1. **L'utilisateur est débutant.** Explique en mots simples, **une étape à la fois**, en français.
2. **Ne jamais ouvrir, lire, afficher ou modifier le fichier `.env`.** L'utilisateur seul y mettra sa clé secrète.
3. **Le dossier `assets/` ne va jamais dans Git.** Il contient des fichiers de marque HEC réservés à la communauté HEC : logos et photos. Ne jamais modifier ni supprimer les originaux. Les versions allégées vont dans `assets/optimise/`.
4. **Aucune connexion externe sans l'accord de l'utilisateur.** Le modèle BGE-M3 est déjà téléchargé et `recherche.py` force le mode hors ligne.
5. **Ne jamais modifier les fichiers du dossier `Data/`**, les fichiers officiels SIPeC.
6. **Aucune capture d'écran automatique.** Pas de Chrome sans fenêtre ni de pilotage de navigateur : ces essais faisaient planter Python sur le Mac de l'utilisateur, qui vérifie lui-même le rendu dans son navigateur.
7. Faire des commits seulement quand l'utilisateur le demande. Ne rien envoyer sur GitHub sans son accord.
8. **Aucun emoji dans l'application** (étapes, messages, boutons, cartes, icône d'onglet). Les icônes sont **en SVG seulement**, dessinées dans le code (`interface.py`), aux couleurs de l'application. Ne pas utiliser les icônes Material de Streamlit : leur police ne se charge pas, et elles sont masquées par CSS.

## Architecture

| Fichier ou dossier | Rôle |
|---|---|
| `app.py` | L'application Streamlit : consentement, 6 écrans de formulaire, page de résultats. Envoie le profil au découpage (`llm.decouper_profil`), affiche « Ce que nous avons compris de ton profil », choisit les 5 pistes (familles de domaines, étiquettes). Les réponses restent seulement dans `st.session_state`. |
| `llm.py` | Mistral Small 3.2 par OpenRouter (`data_collection: "deny"`, fournisseur fixe DeepInfra sans repli, `seed = 2026`). `decouper_profil()` : pistes avec citation vérifiée, retour automatique au découpage par phrases, et suivi (réponse brute, fournisseur, pistes rejetées, `plan_b`). La clé est lue dans le fichier caché, jamais affichée. |
| `profils_dev/` | 12 profils de **développement** (10 courts, 2 longs dans `profils_longs.json`) (jamais pour l'évaluation), résultats du navigateur, `rejouer.py` (rejoue sans le cache ; `--avec-longs`, `--plafond N` : le plafond ne bloque jamais un 2e essai) et diagnostics. |
| Tests hors ligne | `scripts/tester_decoupage.py --secours`, `scripts/tester_stabilite.py` (fournisseur, plan B, cache), `scripts/tester_lot2.py` (règles et textes d'affichage), `scripts/tester_lot3.py` (choix final : vérification, page, messages), `scripts/tester_lot4.py` (formulaire, avancement, recommencer, textes longs), `scripts/tester_lot4b.py` (aucun emoji, boîte d'analyse, cartes, boutons), `scripts/tester_lot4c.py` (Lire la suite, citations des explications, citations coupées, textes), `scripts/tester_lot4d.py` (préférences de travail, consignes, guillemets, en-tête), `scripts/tester_lot4e.py` (verbes au singulier), `scripts/tester_lot4f.py` (ligne des candidates), `scripts/tester_lot5.py` (Académos, votes, bannière), `scripts/tester_lot5b.py` (rapport des votes, garde-fou), `scripts/tester_lot6.py` (données de marché), `scripts/tester_lot7.py` (clarification, détournement), `scripts/tester_lot8.py` (évaluation), `scripts/tester_lot8c.py` (diagnostic), `scripts/tester_lot8e.py` (pertinence jugée), `scripts/tester_lot9.py` (export PDF), `scripts/tester_lot10.py` (clavardage, modèle simulé), `scripts/tester_lot10c.py` (bulle, avec AppTest), `scripts/tester_lot10d.py` (assistant ouvert au départ, notice, question hors des données), `scripts/tester_lot10e.py` (bienvenue, questions suggérées, style du panneau), `scripts/tester_lot12.py` (nom du produit), `scripts/tester_lot13.py` (extraits « Pourquoi » coupés proprement), `scripts/tester_essai_f6.py` (essai F6). Essai réel : `scripts/essai_chat.py` (15 appels au plus, `--plafond N`). |
| `prompts/` | Consignes données au modèle de langage, séparées du code : `decoupage.md`, `choix_final.md` (lot 3), `clarification.md` (lot 7) et `clavardage.md` (lot 10). |
| `scripts/tester_decoupage.py` | 4 profils fictifs. `--secours` teste sans réseau ; `--montrer 1` affiche la requête sans l'envoyer ; sans option, fait 4 appels au modèle. |
| `interface.py` | L'apparence : CSS, polices intégrées, bannières photo, en-tête, parcours en ligne des 6 étapes, pied de page, icônes SVG, boîte d'analyse, cartes de résultats. Fonctionne sans `assets/` : texte « orIAntation » à la place du logo, aplat #002855 à la place des photos. |
| `chat.py` | Lot 10 : assistant IA (clavardage) après les résultats. `repondre()` (limite de 10 questions par session, manipulation sans appel, réponses vérifiées : chiffres, consigne, promesses ; renvoi au Service pour une décision). Le modèle reçoit seulement `resume_profil()` et `fiches_cartes()`. Aucune écriture. |
| `export_pdf.py` | Lot 9 : `produire_pdf()` fabrique en mémoire le PDF d'une page des résultats (reportlab), à partir de ce qui est déjà affiché. Aucun appel au modèle. Mise en page HEC depuis le lot 9b. |
| `recherche.py` | La recherche par le sens avec BGE-M3 : `preparer_index()`, `rechercher()`, `rechercher_profil()` (fusion RRF), `analyser_profil()` et `candidates()`. Contient la constante `SEUIL_DEMARQUAGE`. |
| `scripts/creer_professions.py` | Crée `data_prototype/professions.csv` à partir de `Data/`. Les titres et les domaines y sont écrits à la main. |
| `data_prototype/` | `professions.csv` et `marche.csv` (lot 6, créé par `scripts/preparer_marche.py`) dans Git. `vecteurs.npy` et `codes_index.json` sont **hors de Git** : ils sont recalculés automatiquement si besoin. |
| `assets_libres/fonts/` | Polices libres Outfit (variable) et Arvo Bold, avec leurs licences OFL. Elles sont dans Git. |
| `assets/` | Fichiers de marque HEC, **hors de Git**. |
| `notes_prototype.md` | Journal des tests, des diagnostics et des décisions. Contient la section « Pour la prochaine séance ». |
| `.streamlit/config.toml` | Thème (couleurs, angles droits), statistiques Streamlit désactivées, bouton « Deploy » masqué. |
| `Data/` | Fichiers officiels SIPeC 2022, et `Data/marche/` (perspectives d'Emploi Québec, salaires du Guichet Emplois, lot 6). **Ne jamais les modifier.** |

## Décisions prises

- **118 professions** choisies à la main, avec des **domaines maison** qui ne sont pas officiels : Finance, Comptabilité, Marketing et ventes, Ressources humaines, Gestion et management, Opérations et logistique, Technologies de l'information, Affaires internationales, Entrepreneuriat, Culture, Éducation, Santé et services sociaux, Environnement, Communications, Design, Sports et loisirs.
- **Familles de domaines** :
  - Finance et comptabilité ;
  - Marketing et communications ;
  - Gestion et organisation ;
  - Technologies ;
  - International ;
  - Création et culture ;
  - Société (Éducation, Santé et services sociaux, Environnement, Sports et loisirs).
- **Morceaux du profil** : les pistes du découpage par le modèle (ou, en plan B, chaque phrase des intérêts et des expériences), plus un morceau pour les compétences, qui compte seulement dans la fusion. Le découpage est gardé dans un cache **en mémoire seulement** (clé : texte exact envoyé au modèle). Le programme, l'année, la spécialisation et « ce que tu ne veux pas » ne sont pas utilisés par la recherche (la spécialisation, l'année et, depuis le lot 4d, les préférences de travail vont au choix final).
- **Choix final par le modèle (lot 3, 2026-11-24) :** un 2e appel (`llm.choisir_final`) choisit les 5 professions parmi les 20 candidates, avec une explication « Pourquoi : » sur chaque carte. Il reçoit les pistes et citations, « ce que tu ne veux pas », la spécialisation et l'année, et les 20 candidates. Le code exige 5 codes différents parmi les candidates, des étiquettes valides (pas « Dans ta spécialisation » sans spécialisation) et une explication non vide ; si la réponse est illisible ou invalide, **un seul 2e essai** (lot 3b), puis **retour aux règles ci-dessous**, avec le message « Nous avons classé les professions sans explication pour l'instant. ». « Dans ta spécialisation » donnée hors du domaine de la spécialisation (`SPECIALISATION_VERS_DOMAINE`) devient « Proche de ce que tu as écrit » (lot 3b). Famille absente non exigée pour la piste moins évidente. Explications : une phrase, 25 mots au plus (consigne, sans coupure). Même réglage et même type de cache que le découpage. Affichage dans l'ordre fixe Proche, Spécialisation, Piste.
- **Règles d'affichage (secours du choix final). Ordre fixe des 5 pistes, avec étiquettes** :
  - avec une spécialisation : 2 « Proche de ce que tu as écrit », 2 « Dans ta spécialisation », 1 « Piste moins évidente » ;
  - avec « Je ne sais pas encore » : 4 « Proche » et 1 « Piste moins évidente ».
  - **Depuis le lot 2 (2026-11-24) :** les places « Dans ta spécialisation » sont cherchées **seulement parmi les 20 candidates** ; une place libre revient à la candidate suivante, avec l'étiquette « Proche ».
  - La piste moins évidente vient d'une famille **absente des 4 autres** et différente de celle de la spécialisation, choisie parmi les candidates **reliées à une piste du découpage** (pas au bloc des compétences). S'il n'y en a aucune, règle de secours : parmi toutes les professions.
- **Affichage (lot 2) :** « D'après » toujours affiché ; une carte reliée au bloc des compétences affiche « Liée aux compétences que tu as cochées : … » ; la section « Ce que nous avons compris de ton profil » est ouverte par défaut ; messages du plan B : « Ton texte est court : nous avons utilisé tes phrases telles quelles. » (réponse inutilisable) ou « Le service d'analyse ne répond pas pour l'instant : nous avons utilisé tes phrases telles quelles. » (service absent). Minimum de 2 pistes valides avant le plan B.
- **Découpage (lot 2) :** citations comparées sans majuscules, accents, apostrophes, ponctuation ni s ou x final. Consignes : garder le verbe de l'étudiant, ne pas combiner une case cochée avec un intérêt, une piste par idée distincte (langues comprises), citation copiée fautes comprises, jamais de genre, d'origine, de religion, d'âge ni d'état de santé, moins de pistes si le profil est mince.
- **Seuil provisoire `SEUIL_DEMARQUAGE = 2.5`**, fixé à partir de 11 exemples après un test raté. **Il doit être vérifié sur les 30 profils d'évaluation.**
- **Formulaire et résultats (lot 4, 2026-11-25) :**
  - **16 spécialisations** (dont « Transition durable », demi-spécialisation) reliées à un domaine par `SPECIALISATION_VERS_DOMAINE` ; certains liens sont à confirmer (voir « Lot 4 » dans `notes_prototype.md`).
  - Intérêts **obligatoires** : 10 mots minimum. Zones de texte limitées à **1 500 caractères**.
  - Un seul bloc d'avancement (`st.status`) pendant l'analyse. « Modifier mes réponses » (écran 1, réponses gardées) et « Recommencer à zéro » (vide toute la session, revient au consentement ; les caches du serveur restent).
  - `max_tokens` du découpage : 1 000. Plan B par phrases : **6 pistes au plus** (6 premières phrases d'au moins 3 mots).
- **Interface (lot 4b, 2026-11-25) :**
  - une boîte d'analyse sur mesure (`interface.boite_analyse`, mise à jour avec `st.empty`), sans `st.status` ni `st.spinner` ;
  - « Suivant » des intérêts toujours actif, avec un message au clic s'il y a moins de 10 mots ;
  - le texte anglais des zones de texte est caché, le compteur est gardé ;
  - les cartes de résultats sont en HTML (`interface.carte_profession` : pastille, titre, « Pourquoi : », description, appellations et domaine), **sans** « Liée à » ni « D'après » ;
  - la section « Ce que nous avons compris » est un `<details>` ouvert ;
  - les textes de l'étudiant et du modèle sont toujours échappés ;
  - trois boutons de fin égaux.
- **Lot 4c (2026-11-25) :**
  - les cartes montrent 2 phrases de la description, puis « Lire la suite » (`<details>`) ; appellations et domaine sous un filet gris ;
  - les boutons du formulaire sont aux deux bords (`st.container` horizontal, « distribute ») ;
  - explication du choix final : « citation » : ce que fait la profession, avec des mots de sa description. La citation entre « » au début doit se retrouver dans le profil (`llm.citation_explication`, `citation_trouvee`), sinon 2e essai, puis règles ;
  - les citations du découpage qui finissent par un petit mot sont prolongées (`llm.prolonger_citation`) ;
  - plan B du découpage : « Ton texte est court… » sous 25 mots envoyés, sinon « Nous n'avons pas réussi à analyser ton texte en détail… » ;
  - **Lot 4c2 :** la citation de l'explication peut être entre « », " " ou “ ” ; si elle cite la ligne « compétences cochées : … », chaque compétence doit être cochée ou venir de « Autre compétence » (`llm.verifier_citation_explication`). Limite de l'explication : 35 mots (consigne seulement, le code ne la fait pas respecter). Mesure : 0 retour aux règles sur 12 profils, 16 explications sur 60 dépassent 35 mots (copies de la description).
- **Lot 4d (2026-11-25) :**
  - le choix final reçoit les préférences de travail (environnement, rythme, valeurs) dans une rubrique « Préférences de travail (contexte secondaire) » (`llm.preferences_donnees` : « Peu importe » et les champs vides sont omis ; la rubrique est absente si rien n'est donné) ; elles servent seulement à départager ;
  - les préférences font partie de la clé du cache du choix ; le consentement les mentionne ;
  - le « Pourquoi : » affiché remet la citation entre « » avec des espaces insécables (`interface.guillemets_francais`) ;
  - mesure sur 5 profils : 3 retours aux règles sur 10 choix ; 0 condition de travail hors de la description ; verbes encore au pluriel dans 8 explications sur 35.
- **Lot 4e (2026-11-25) :**
  - `llm.verbes_au_singulier()` met au singulier, après « ce métier », les 89 verbes de `llm.VERBES_SINGULIER` (verbes au pluriel des 118 descriptions) ; jamais dans la citation ; arrêt au premier « qui », « que », « dont » ;
  - diagnostic (`rejouer.py --lot4e`) : les retours aux règles des profils 4 et 5 viennent du texte de la piste écrit entre « » dans la ligne « reliée à » de chaque candidate, que le modèle recopie comme une citation. **Corrigé au lot 4f** : chaque candidate s'écrit « reliée à la piste : texte (d'après : « citation ») », le texte de la piste n'est jamais entre « », et la consigne dit que le texte d'une piste n'est pas une citation. Mesure : 1 retour aux règles sur 12 profils.
- **Lot 5 (2026-11-25) :**
  - chaque carte a une ligne Académos (`URL_ACADEMOS`) et deux boutons « Utile » / « Pas utile » ; chaque vote ajoute une ligne **anonyme** à `evaluation/retroaction.csv` (date et heure, code de la profession, étiquette, vote : jamais de texte de l'étudiant) ; un vote par carte et par session ; le fichier est dans `.gitignore` ;
  - le consentement le dit : seuls ces votes sont gardés ;
  - la bannière de fin est un lien vers le Service de gestion de carrière (`URL_GESTION_CARRIERE`) ;
  - les résultats sont gardés dans la session (`memo_resultats`) : un vote ne refait pas l'analyse.
- **Lot 5b (2026-11-25) : les votes ne modifient JAMAIS le modèle, la recherche, le classement ni les consignes** (votes au hasard possibles, signalés par le professeur). Ils informent seulement l'équipe : `python scripts/rapport_votes.py` (professions à revoir à partir de 5 votes et plus de 60 % de « Pas utile », rafales de 10 votes en moins de 60 secondes). `tester_lot5b.py` vérifie qu'aucun fichier de l'application ne lit les votes.
- **Lot 7 (2026-11-25), questions de clarification (F6) :**
  - avant la recherche, `llm.analyser_clarification` (consigne `prompts/clarification.md`) donne un statut (ok, mince, contradictoire, incomprehensible, autre_langue, seulement_rejets) et au plus 2 questions ;
  - « mince » = moins de 25 mots écrits, **décidé par le code** ; appel raté = aucune question, parcours d'avant ;
  - une seule ronde par session, toujours facultative (« Passer ») ; les réponses vont au profil sous « Précisions : » ;
  - autre langue : message et retour au formulaire, sans recherche ;
  - les trois consignes disent que le texte de l'étudiant est une donnée, jamais un ordre.
  - **lot 7b :** aucune question toute faite dans la consigne ; chaque question commence par « Tu parles de « mots de l'étudiant » : » et n'est jamais déjà répondue dans son texte ; les guillemets sont convertis en « » (`llm.guillemets_question`).
  - **lot 7c et 7d :** les questions visent un rôle ou une tâche (3 ou 4 rôles proposés), au tutoiement, jamais les loisirs ni les sorties, en moins de 30 mots. `app.py` envoie la spécialisation et l'année (clés `specialisation`, `annee` du profil). Pour un profil mince, le modèle écrit seulement la question sur le rôle ; la question sur les études est **écrite par le code** (`llm.question_etudes`). Une question avec « l'attirerait » est refusée. Reste à faire : la question contradictoire du modèle dépasse encore 200 caractères (secours utilisé), voir « Lot 7d » dans `notes_prototype.md`.
- **Lot 8 (2026-11-25), évaluation :** `evaluation/profils_evaluation.json` (30 profils, converti du .docx par `scripts/convertir_profils.py`) ; **ne jamais modifier les professions attendues, acceptables ou à éviter**. `scripts/evaluer.py` (vrais appels, plafond 400, reprise, un fichier par passage dans `evaluation/resultats/`) et `scripts/rapport_evaluation.py` (sans appel, `evaluation/rapport_evaluation.md`). Les 30 profils ne sont jamais utilisés pour ajuster l'outil.
- **Lot 8b (2026-11-26), mesure complète :** 90 passages, 285 appels. Pertinence : 10 profils sur 30 atteignent 3 cartes sur 5 (moyenne 2,4) ; 7 cartes à éviter ; stabilité 3,6 sur 5 ; temps médian 13,7 s (maximum 48,6 s) ; 8 retours aux règles ; biais net seulement pour 12a. Détails dans « Lot 8b » de `notes_prototype.md` et dans `evaluation/rapport_evaluation.md`.
- **Lot 8c (2026-11-27), diagnostic en lecture seule :** `scripts/diagnostic_evaluation.py` -> `evaluation/diagnostic_evaluation.md` (pertinence par type, manques, cartes à éviter, mesure complémentaire). Les 20 candidates ne sont pas enregistrées par `evaluer.py` : la cause d'un manque (recherche ou choix final) n'est pas connue. Profils très courts : 0 sur 8 à la cible ; 3 cartes à éviter sur 7 viennent des règles d'affichage.
- **Lot 8e (2026-11-27), pertinence jugée :**
  - `evaluation/grille_jugement.md` a été fixée et commitée avant tout jugement (`b8f826c`). **Elle ne change plus** ;
  - `scripts/juger_cartes.py` : le juge est `anthropic/claude-sonnet-4.6` (température 0, sans collecte de données). Il fait 1 jugement de pertinence par paire (profil, profession) et 1 jugement de fidélité par explication. Il reprend sans refaire, s'arrête net au plafond de 700 appels et après 3 erreurs de suite. Les erreurs sans réponse ne comptent pas dans le plafond (décision de l'utilisateur). Jugements dans `evaluation/jugements/` ;
  - `scripts/preparer_jugement_humain.py` crée `evaluation/jugement_humain.xlsx` (50 paires, graine 2026), avec `scripts/xlsx_simple.py` (sans openpyxl) ;
  - `scripts/rapport_jugement.py` crée `evaluation/rapport_jugement.md`, sans appel ;
  - résultats : 33 % de cartes pertinentes, 82 % pertinentes ou acceptables, 85 passages sur 90 et 27 profils sur 30 à la cible, 26 % d'explications fidèles. L'ancienne mesure reste à 33 % des profils ;
  - l'accord avec le juge humain est **en attente** de l'Excel rempli.
- **Essai F6 (2026-11-28), réponses aux questions de précision :** profils 1, 2, 3, 5, 6, 3 passages, réponses d'un collègue commitées avant (`914fefc`), `scripts/essai_f6.py`, résultats et jugements dans `evaluation/essai_f6/`, rapport `evaluation/essai_f6/rapport_essai_f6.md`. Pertinentes ou acceptables : 62 puis 63 sur 75 ; explications fidèles : 38 % puis 27 % ; 45 cartes nouvelles sur 75. Effet neutre sur la pertinence, fidélité en baisse. 140 appels sur 200. Ni l'outil, ni la grille, ni les mesures d'avant n'ont changé.
- **Lot 9 (2026-11-27), export PDF :** bouton « Télécharger mes résultats en PDF » (`app.bouton_pdf`) sous les résultats ; `export_pdf.py` (reportlab 5.1.2, installé avec l'accord de l'utilisateur) reprend seulement ce qui est affiché, sans appel au modèle ni fichier écrit. Une page lettre : en-tête, profil résumé, 5 pistes (étiquette, « Pourquoi », salaire et perspectives s'ils existent, lien Académos), lien HEC, avertissement, note des sources. Trop long : seules les explications sont raccourcies (jamais les chiffres ni les sources). Polices : Arvo Bold et Helvetica. `interface.paires_marche()` est la source des données de marché à l'écran et dans le PDF. Exemple : `evaluation/exemple_export.pdf` (`python scripts/tester_lot9.py --exemple`).
- **Lot 9b (2026-11-28), mise en page HEC du PDF :** bandeau #002855 avec logo blanc (texte « HEC Montréal » s'il est absent), ligne signature rose et vert, cartes blanches avec grand numéro et pastilles (vert et jaune : texte bleu, jamais blanc), salaire et perspectives en deux blocs ; palette HEC seulement (test sur le code) ; le gris #888B8D n'est pas utilisé pour du texte (contraste 3,4). Helvetica pour le texte (Urbanist non disponible). `evaluation/exemple_export.pdf` contient le logo : il est dans `.gitignore`, **jamais dans Git**.
- **Lot 10 (2026-11-27), clavardage (F7) :**
  - carte « Poser une question sur tes pistes » (`app.afficher_clavardage`, `interface.fil_clavardage`), dans une bulle depuis le lot 10c, `st.form` sans `st.chat_message` ni `st.chat_input` ;
  - le modèle reçoit **seulement** le résumé du profil (année, spécialisation, idées retenues coupées, compétences cochées) et les 5 cartes affichées ; les questions sont des données entre `<question>` ;
  - 10 questions envoyées au modèle par session (`clav_appels`), puis renvoi au Service de gestion de carrière ;
  - **le clavardage ne modifie jamais les résultats** : il lit `memo_resultats`, n'écrit rien (ni disque, ni cache, ni votes) ; historique en session seulement ;
  - limites connues : section « Limites connues » de `notes_prototype.md`.
- **Lot 10b (2026-11-27), consentement :** le texte vit dans `app.TEXTE_CONSENTEMENT`. Il nomme le clavardage (ce qui est envoyé) et le PDF (fabriqué en mémoire, sans copie gardée), dit que le fournisseur est **demandé** sans conservation (rien d'affirmé de plus) et que les votes n'influencent jamais le modèle. Tout changement de comportement (nouvel envoi, fichier écrit) doit mettre ce texte à jour ; `tester_lot10.py` le vérifie.
- **Lot 10c (2026-11-27), bulle de clavardage :**
  - le clavardage s'ouvre par une bulle « Poser une question » (`bouton_bulle`, conteneur `bulle_clavardage`), **fermée au départ** ; le panneau garde la clé `carte_clavardage` ;
  - écran de 1 100 px et plus : bulle et panneau fixés en bas à droite par CSS, et les résultats se décalent à gauche quand le panneau est ouvert (`:has`) ; plus étroit : sous le bouton PDF ;
  - `interface.script_focus_clavardage` met le curseur dans le champ (ouverture, après une réponse) ou sur la bulle (fermeture) ;
  - l'historique et le compteur survivent à la fermeture, aux votes et au PDF ; « Recommencer à zéro » vide encore tout (règle du lot 4).
- **Lot 10d (2026-11-27), assistant IA :**
  - le panneau est **ouvert au départ** (`clav_ouvert` vaut `True` par défaut) ; fermé, il reste fermé pendant la session jusqu'à ce que l'étudiant le rouvre ;
  - le mot « clavardage » n'est plus affiché : titre « Approfondis tes pistes avec l'assistant IA », boutons « Discuter avec l'assistant IA » (17 px, icône) et « Fermer l'assistant », réponses signées « Assistant IA » ;
  - notice permanente sous le champ (`interface.notice_assistant`) : « L'assistant IA peut se tromper… » ;
  - question qui dépasse les cartes (IA, avenir du domaine) : réponse générale prudente qui commence par « Je n'ai pas de donnée officielle là-dessus. » (consigne) ; pour l'IA et l'automatisation, le code ajoute la phrase si elle manque (`chat.avec_mise_en_garde`).
- **Lot 10e (2026-11-27), finition du panneau :** titre « Pose tes questions à l'assistant IA » (une ligne) ; panneau de 392 px, remplissage de 22 px, coins droits, ombre, ligne signature de 6 px (#002855 puis #0072ce) ; résultats à 27,5rem du bord droit ; bulles à 85 % ; 1re bulle de bienvenue **affichée seulement** (jamais envoyée ni comptée) ; 3 questions suggérées (`interface.QUESTIONS_SUGGEREES`) qui comptent dans les 10 et disparaissent après la 1re question ; notice sous un filet, à 0,85rem.
- **Lot 6 (2026-11-25), données de marché (F5) :**
  - `scripts/preparer_marche.py` crée `data_prototype/marche.csv` (118 lignes : salaire médian du Québec entier, unité, période, diagnostic 2028 « Ensemble du Québec », emploi 2023) à partir de `Data/marche/` (Emploi Québec et Guichet Emplois, **jamais modifiés**) ;
  - **affiché seulement** sous le domaine de chaque carte, sans couleur, avec la note des sources au bas de la page ; jamais dans la recherche, le choix final ni les consignes ;
  - une donnée absente n'est jamais affichée, et le Canada ne remplace jamais le Québec.
- **Lot 13 (2026-11-29), extraits « Pourquoi » :** `extraits.couper_extrait()` est la règle unique de l'écran (`interface.carte_profession`) et du PDF (`export_pdf.raccourcir`) : texte entier s'il tient, sinon dernière phrase complète, sinon dernier mot entier sans petit mot qui traîne (le, de, ou…), puis « … » ; une fin « petit mot. » est toujours réparée. Les espaces insécables sont gardées. Cause : `llm.fiche_candidate` coupe la description à 220 caractères et le modèle la recopie ; **non modifiée** (changerait le choix et les mesures). Tests : `scripts/tester_lot13.py`.
- **Lot 11 et 11b (2026-11-29), préparation GitHub et Docker :** `README.md`, `Dockerfile` (Python 3.13, torch pour processeur, BGE-M3 téléchargé à la construction sauf `--build-arg TELECHARGER_MODELE=0`, clé par `--env-file`), `.dockerignore`, `requirements.txt` (versions fixées, Python 3.13.16), `.env.exemple` (valeur factice), licence **MIT** (`LICENSE`). **Docker : non testé** (mise à jour : testé le 5 décembre 2026, voir le README) (non installé). Test sur copie propre réussi. Publiés avec accord : réponses et jugements du collègue, `CLAUDE.md`, `notes_prototype.md`, `.claude/settings.json`. Exclu : `evaluation/listes_pour_annotateur.docx`. Historique non réécrit (l'ancien `exemple_export.pdf` du lot 9, sans logo, y reste). Aucun dépôt distant : **aucun push sans accord**. Tout changement de licence ou de source des données doit mettre à jour le README.
- **Thème inspiré de HEC Montréal (non officiel)** :
  - fond bleu poudre #92c1e9 ;
  - bleu principal #002855, bleu vif #0072ce ;
  - cartes blanches à **angles droits** ;
  - boutons, étiquettes et points du parcours en pilule ;
  - polices Outfit (texte) et Arvo Bold (grands titres) ;
  - **logo blanc seulement, sur fond bleu foncé** ;
  - contraste de texte d'au moins 4,5 partout.

## Relancer l'application

Dans le terminal, dans le dossier du projet :

```
source .venv/bin/activate
streamlit run app.py
```

Pour recréer les données : `python scripts/creer_professions.py`, puis `python recherche.py` pour recalculer l'index.

## Prochaine étape

1. **Fait :** la clé OpenRouter est dans le fichier caché, protégé par `.claude/settings.json`. Ne jamais lire ni toucher ce fichier.
2. **Fait le 2026-11-23 :** le découpage du profil par le modèle est branché dans l'application. **On n'ajuste plus les consignes sur les 4 profils de test** ; l'utilisateur teste d'autres profils dans le navigateur.
3. **Tâches restantes du modèle de langage** (section « Pour la prochaine séance » de `notes_prototype.md`) :
   - ~~choisir et expliquer la piste moins évidente~~ et ~~écarter les professions « Dans ta spécialisation » qui correspondent mal~~ : en partie faits par le choix final (lot 3) ; voir les défauts dans « Lot 3, 24 novembre » de `notes_prototype.md` ;
   - choisir les appellations les plus parlantes ;
   - reformuler les énoncés peu lisibles.

   C'est une connexion externe : demander l'accord de l'utilisateur avant le premier appel et expliquer ce qui sera envoyé.
