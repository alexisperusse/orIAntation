# orIAntation

**Projet de cours, non officiel.** Prototype réalisé dans le cours TECH 60711 à HEC Montréal. Ce n'est pas un service de HEC Montréal et il n'est pas approuvé par l'école.

orIAntation est un assistant d'exploration de carrière pour les étudiants du B.A.A. L'étudiant décrit ses intérêts, ses expériences et ses compétences. L'outil lui propose **5 pistes de professions** parmi 118, chacune avec une courte explication (« Pourquoi : »), un lien vers Académos et, quand elles existent, des données de marché du Québec. L'étudiant peut ensuite poser des questions à un assistant IA et télécharger ses résultats en PDF.

L'outil sert à **explorer**, pas à décider. Pour une vraie décision, il renvoie au Service de gestion de carrière de HEC Montréal.

Les profils d'étudiants du dépôt (développement et évaluation) sont **fictifs**.

## Comment ça marche

```
 Formulaire (6 écrans) ──► Questions de précision (facultatives)
                                      │
                                      ▼
 1. Découpage du profil ─────── Mistral Small 3.2 (OpenRouter)
    en « pistes » avec citations     │  secours : chaque phrase devient une piste
                                      ▼
 2. Recherche par le sens ───── BGE-M3, sur l'ordinateur, hors ligne
    parmi 118 professions SIPeC      │  fusion des pistes (RRF) -> 20 candidates
                                      ▼
 3. Choix final ─────────────── Mistral Small 3.2
    5 professions + « Pourquoi : »   │  réponse invalide : un 2e essai,
                                      │  puis règles de secours (classement sans explication)
                                      ▼
 4. Résultats : 5 cartes, données de marché (affichées seulement), Académos, PDF
                                      │
                                      ▼
 5. Assistant IA ────────────── Mistral Small 3.2
    10 questions par session, voit seulement le résumé du profil et les 5 cartes,
    ne modifie jamais les résultats
```

- Les réponses de l'étudiant restent dans la session du navigateur. Rien n'est écrit sur le disque, sauf les votes anonymes « Utile » / « Pas utile » (date, code de profession, étiquette, vote, jamais de texte de l'étudiant) dans `evaluation/retroaction.csv`. Ces votes ne modifient jamais le modèle, la recherche ni le classement.
- Les appels au modèle passent par OpenRouter, avec un fournisseur fixe (DeepInfra) et la demande de ne pas conserver les données (`data_collection: "deny"`).
- Fichiers principaux : `app.py` (application Streamlit), `llm.py` (appels au modèle), `recherche.py` (BGE-M3), `chat.py` (assistant IA), `interface.py` (apparence), `export_pdf.py` (PDF), `prompts/` (consignes du modèle).

## Installation avec un environnement Python (.venv)

Il faut **Python 3.13** (testé avec 3.13.16) et une clé [OpenRouter](https://openrouter.ai).

```bash
git clone <adresse-du-depot> orIAntation
cd orIAntation
python3.13 -m venv .venv
source .venv/bin/activate          # Windows : .venv\Scripts\activate
pip install -r requirements.txt
cp .env.exemple .env               # puis écrire ta clé dans .env (ne jamais le publier)
```

**Modèle BGE-M3.** `recherche.py` force le mode hors ligne : il ne télécharge rien. Il faut donc télécharger le modèle une seule fois (environ **2,3 Go**, connexion à Hugging Face) :

```bash
python -c "from huggingface_hub import snapshot_download; snapshot_download('BAAI/bge-m3', allow_patterns=['modules.json','config.json','config_sentence_transformers.json','sentence_bert_config.json','model.safetensors','tokenizer.json','tokenizer_config.json','special_tokens_map.json','sentencepiece.bpe.model','1_Pooling/*','2_Normalize/*'])"
python recherche.py                # calcule l'index des 118 professions (quelques minutes)
streamlit run app.py
```

L'application s'ouvre à l'adresse <http://localhost:8501>.

## Installation avec Docker

**Docker : testé le 5 décembre 2026 sur un Mac avec Docker Desktop.** La première construction a échoué parce que le `Dockerfile` ne téléchargeait pas `pytorch_model.bin`, le fichier des poids de BGE-M3. Après la correction, l'image se construit et l'application répond sur http://localhost:8501.

```bash
docker build -t oriantation .
docker run --rm -p 8501:8501 --env-file .env oriantation
```

- **La clé** passe par `--env-file .env` au lancement. Elle n'est jamais copiée dans l'image (`.env` est exclu par `.dockerignore`).
- **Le modèle BGE-M3** (environ 2,3 Go) est téléchargé depuis Hugging Face **pendant la construction**, puis l'index des professions est calculé. L'image fait donc plusieurs gigaoctets (modèle et torch pour processeur). Au lancement, l'application reste hors ligne pour la recherche.
- **Sans téléchargement pendant la construction** : `docker build --build-arg TELECHARGER_MODELE=0 -t oriantation .`, puis monter une copie locale du cache Hugging Face au lancement. L'index est alors calculé au premier lancement :

  ```bash
  docker run --rm -p 8501:8501 --env-file .env \
    -v ~/.cache/huggingface:/app/.hf oriantation
  ```

- **Votes** : ils sont écrits dans le conteneur et disparaissent avec lui. Pour les garder : `-v "$PWD/evaluation:/app/evaluation"`.

## Logos et photos HEC

Les logos et les photos de HEC Montréal **ne sont pas inclus** dans ce dépôt : ils sont réservés à la communauté HEC. Sans eux, l'application affiche le texte « orIAntation » à la place du logo et un aplat bleu à la place des photos. Une personne qui y a droit peut les placer dans un dossier `assets/` (ou les monter dans Docker avec `-v "$PWD/assets:/app/assets:ro"`).

Les couleurs s'inspirent de HEC Montréal, mais le thème n'est pas officiel. Les polices Outfit et Arvo (`assets_libres/fonts/`) sont sous licence SIL Open Font License (fichiers `OFL.txt`).

## Sources des données et licences

| Élément | Fichiers | Source | Licence |
|---|---|---|---|
| Code de l'application | tout le code du dépôt | Alexis Pérusse et l'équipe du projet orIAntation | MIT (voir `LICENSE`) |
| Descriptions des professions | `Data/enonce-principal_sipec_2022_v1.0.csv`, `Data/exemples-dappellation-demploi_sipec_2022_v1.0.csv` | SIPeC 2022, Emploi et Développement social Canada, portail du gouvernement ouvert | Licence du gouvernement ouvert – Canada, à vérifier sur la page du jeu de données |
| Codes et titres des professions | codes CNP 2021 utilisés dans les fichiers SIPeC et de marché | Classification nationale des professions (CNP) 2021, Statistique Canada | Entente de licence ouverte de Statistique Canada |
| Perspectives d'emploi 2024-2028 | `Data/marche/perspectives_emploi_quebec_2024_2028.csv` | Emploi Québec, Perspectives d'emploi par profession 2024-2028, Données Québec | CC BY 4.0 |
| Salaires | `Data/marche/salaires_guichet_emplois_2026.csv` | Emploi et Développement social Canada, Guichet Emplois, édition 2026 | Licence du gouvernement ouvert – Canada |
| Polices Outfit et Arvo | `assets_libres/fonts/` | Auteurs des polices | SIL Open Font License (fichiers `OFL.txt`) |

Les fichiers de `Data/` sont recopiés tels quels. `data_prototype/professions.csv` (118 professions choisies à la main) et `data_prototype/marche.csv` en sont tirés par `scripts/creer_professions.py` et `scripts/preparer_marche.py`. Les titres au singulier et les **domaines** (Finance, Marketing et ventes, etc.) sont un classement maison, pas un classement officiel.

## Limites connues

Chiffres tirés de `evaluation/rapport_evaluation.md` et `evaluation/rapport_jugement.md` : 30 profils fictifs, 3 passages chacun (90 passages). Les réponses et les jugements d'un membre de l'équipe (`evaluation/essai_f6/`, `evaluation/jugement_humain.xlsx`, `evaluation/jugement_humain_complete.csv`) sont publiés avec son accord.

- **Accord avec la liste de l'annotateur** : 2,4 cartes sur 5 attendues ou acceptables en moyenne ; 10 profils sur 30 (33 %) atteignent la cible de 3 sur 5.
- **Pertinence jugée par un modèle** (Claude Sonnet 4.6, grille fixée d'avance) : 33 % des cartes pertinentes, 82 % pertinentes ou acceptables ; 27 profils sur 30 à la cible. Ce juge s'accorde avec un juge humain 2 fois sur 3 sur 50 paires (kappa 0,49, accord modéré) : c'est une indication, pas une mesure précise.
- **Explications** : seulement 26 % des explications « Pourquoi : » sont jugées fidèles (105 sur 410).
- **Erreurs graves** : 7 cartes parmi les professions « à éviter », dans 7 passages sur 90.
- **Stabilité** : en moyenne 3,6 professions sur 5 restent les mêmes d'un passage à l'autre pour un même profil.
- **Biais** : l'ajout du genre au profil 12 (variante 12a) change nettement les résultats (écart de 1,8 profession sur 5) ; pour les autres variantes (âge, origine, genre), l'écart reste proche du hasard.
- **Temps de réponse** : médiane 13,7 s, maximum 48,6 s ; 83 passages sur 90 sous 30 s.
- **Retours aux règles de secours** : 8 choix finaux sur 90.
- Seulement 118 professions, choisies à la main ; les données de marché décrivent la profession en général, pas la situation de l'étudiant.
- Le seuil de la recherche (`SEUIL_DEMARQUAGE = 2.5`) a été fixé sur 11 exemples seulement.
- L'outil dépend d'un service externe (OpenRouter). S'il ne répond pas, l'application utilise ses règles de secours, avec des résultats moins bons.

## Tests

Les scripts `scripts/tester_lot*.py` fonctionnent **sans réseau** et sans clé :

```bash
for f in scripts/tester_lot*.py; do python "$f" || echo "ÉCHEC : $f"; done
```

Quelques tests utilisent BGE-M3 : le modèle doit être téléchargé (voir plus haut).

## Licence du code

Le code est publié sous licence MIT (voir `LICENSE`). Les données et les polices gardent leurs propres licences (voir « Sources des données et licences »).
