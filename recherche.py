"""Recherche de professions par le sens, avec le modèle BGE-M3.

Principe :
- Chaque profession est transformée en « vecteur » (une liste de 1 024 nombres)
  qui représente le sens de son texte.
- Le profil de l'étudiant est transformé de la même façon.
- On compare les vecteurs avec la similarité cosinus : plus le score est proche
  de 1, plus les deux textes parlent de choses semblables.

Connexions externes : AUCUNE. Le modèle BAAI/bge-m3 a été téléchargé une seule
fois depuis Hugging Face (exception autorisée). Ce module force le mode hors
ligne : il utilise seulement la copie déjà présente sur l'ordinateur.

Utilisation dans le terminal (depuis le dossier du projet) :
    python recherche.py            -> (re)calcule l'index des professions
"""

import os

# Ces réglages doivent être faits AVANT d'importer sentence_transformers.
os.environ["HF_HUB_OFFLINE"] = "1"  # ne jamais se connecter à Hugging Face
os.environ["TRANSFORMERS_OFFLINE"] = "1"  # même chose pour la bibliothèque transformers
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"  # aucune statistique d'utilisation envoyée

import csv
import json
from pathlib import Path

import numpy as np

DOSSIER_DONNEES = Path(__file__).resolve().parent / "data_prototype"
FICHIER_PROFESSIONS = DOSSIER_DONNEES / "professions.csv"
FICHIER_VECTEURS = DOSSIER_DONNEES / "vecteurs.npy"
FICHIER_CODES = DOSSIER_DONNEES / "codes_index.json"

NOM_MODELE = "BAAI/bge-m3"

_modele = None  # le modèle est chargé une seule fois, au premier besoin


def _charger_modele():
    global _modele
    if _modele is None:
        from sentence_transformers import SentenceTransformer

        _modele = SentenceTransformer(NOM_MODELE)
    return _modele


def _lire_professions():
    """Renvoie la liste des professions (une ligne du CSV = un dictionnaire)."""
    with open(FICHIER_PROFESSIONS, encoding="utf-8", newline="") as fichier:
        return list(csv.DictReader(fichier))


def _texte_profession(profession):
    """Combine titre, énoncé et appellations en un seul texte."""
    return (
        f"{profession['titre']}. "
        f"{profession['enonce']} "
        f"Appellations d'emploi : {profession['appellations']}"
    )


def _vecteurs(textes):
    """Calcule les vecteurs normalisés (longueur 1) d'une liste de textes."""
    return _charger_modele().encode(
        textes, normalize_embeddings=True, convert_to_numpy=True, batch_size=8
    ).astype(np.float32)


def preparer_index():
    """Calcule le vecteur de chaque profession et le sauvegarde sur le disque.

    Crée deux fichiers dans data_prototype :
    - vecteurs.npy      : les vecteurs, une ligne par profession
    - codes_index.json  : les codes, dans le même ordre que les vecteurs
    """
    professions = _lire_professions()
    vecteurs = _vecteurs([_texte_profession(p) for p in professions])
    np.save(FICHIER_VECTEURS, vecteurs)
    with open(FICHIER_CODES, "w", encoding="utf-8") as fichier:
        json.dump([p["code"] for p in professions], fichier, ensure_ascii=False, indent=0)
    print(f"Index préparé : {len(professions)} professions.")


def _index_a_jour(professions):
    """Vrai si l'index sauvegardé correspond exactement aux codes de professions.csv."""
    if not FICHIER_VECTEURS.exists() or not FICHIER_CODES.exists():
        return False
    with open(FICHIER_CODES, encoding="utf-8") as fichier:
        codes_index = json.load(fichier)
    codes_csv = [p["code"] for p in professions]
    if codes_index != codes_csv:  # même codes, dans le même ordre
        return False
    return np.load(FICHIER_VECTEURS, mmap_mode="r").shape[0] == len(codes_csv)


def rechercher(texte_profil, k=15):
    """Renvoie les k professions les plus proches du profil, de la plus proche à la moins proche.

    Chaque résultat est un dictionnaire : code, titre, domaine, score.
    Le score est la similarité cosinus (entre -1 et 1 ; plus haut = plus proche).
    """
    if not texte_profil or not texte_profil.strip():
        raise ValueError("Le profil est vide : impossible de faire une recherche.")

    professions = _lire_professions()
    if not _index_a_jour(professions):
        print("L'index ne correspond plus à professions.csv : recalcul automatique en cours...")
        preparer_index()

    vecteurs_professions = np.load(FICHIER_VECTEURS)
    vecteur_profil = _vecteurs([texte_profil])[0]

    # Les vecteurs sont normalisés : la similarité cosinus est alors un simple produit scalaire.
    scores = vecteurs_professions @ vecteur_profil

    k = min(k, len(professions))
    meilleurs = np.argsort(-scores)[:k]
    return [
        {
            "code": professions[i]["code"],
            "titre": professions[i]["titre"],
            "domaine": professions[i]["domaine"],
            "score": float(scores[i]),
        }
        for i in meilleurs
    ]


CONSTANTE_RRF = 60  # valeur standard de la Reciprocal Rank Fusion


def rechercher_profil(morceaux, k=20):
    """Recherche à partir de plusieurs courts textes, puis fusionne les classements.

    morceaux : liste de courts textes (un par intérêt, expérience ou groupe de
               compétences). Le programme, l'année et la spécialisation ne doivent
               PAS en faire partie.

    Méthode (Reciprocal Rank Fusion) :
    1. Pour chaque morceau, on classe les professions de la plus proche (rang 1)
       à la moins proche.
    2. Chaque morceau donne à chaque profession 1 / (60 + rang).
    3. On additionne ces points : une profession bien classée par plusieurs
       morceaux, ou très bien classée par un seul, monte dans la liste finale.

    Renvoie les k meilleures professions. Chaque résultat est un dictionnaire :
    rang_fusionne, code, titre, domaine, score_rrf,
    meilleur_morceau (le morceau qui lui a donné le plus de points)
    et rang_dans_meilleur_morceau.
    """
    morceaux = [m.strip() for m in morceaux if m and m.strip()]
    if not morceaux:
        raise ValueError("Aucun morceau de profil : impossible de faire une recherche.")

    professions = _lire_professions()
    if not _index_a_jour(professions):
        print("L'index ne correspond plus à professions.csv : recalcul automatique en cours...")
        preparer_index()
    vecteurs_professions = np.load(FICHIER_VECTEURS)

    # Similarité cosinus de chaque morceau avec chaque profession
    # (une ligne par morceau, une colonne par profession).
    similarites = _vecteurs(morceaux) @ vecteurs_professions.T

    # Rang de chaque profession pour chaque morceau (1 = la plus proche).
    ordre = np.argsort(-similarites, axis=1)
    rangs = np.empty_like(ordre)
    for m in range(len(morceaux)):
        rangs[m, ordre[m]] = np.arange(1, len(professions) + 1)

    points = 1.0 / (CONSTANTE_RRF + rangs)  # points donnés par chaque morceau
    scores_rrf = points.sum(axis=0)

    k = min(k, len(professions))
    meilleurs = np.argsort(-scores_rrf, kind="stable")[:k]
    resultats = []
    for position, i in enumerate(meilleurs, 1):
        meilleur = int(np.argmin(rangs[:, i]))  # le morceau où elle est le mieux classée
        resultats.append(
            {
                "rang_fusionne": position,
                "code": professions[i]["code"],
                "titre": professions[i]["titre"],
                "domaine": professions[i]["domaine"],
                "score_rrf": float(scores_rrf[i]),
                "meilleur_morceau": morceaux[meilleur],
                "rang_dans_meilleur_morceau": int(rangs[meilleur, i]),
            }
        )
    return resultats


if __name__ == "__main__":
    preparer_index()
