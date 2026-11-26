"""Outils communs à l'évaluation (lot 8) : noms des professions du jeu d'évaluation, et formulaire.

Les professions attendues, acceptables et à éviter viennent de evaluation/profils_evaluation.json,
recopiées du .docx sans aucun changement. Ce module retrouve seulement le code de chacune dans
data_prototype/professions.csv, dans cet ordre :
1. titre exact ;
2. titre sans accents ni majuscules ;
3. correspondance écrite et justifiée dans evaluation/correspondances.json.
Un nom qui ne correspond à rien reste non trouvé : aucune correspondance n'est inventée.
"""

import csv
import json
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PROFILS = RACINE / "evaluation" / "profils_evaluation.json"
CORRESPONDANCES = RACINE / "evaluation" / "correspondances.json"
PROFESSIONS = RACINE / "data_prototype" / "professions.csv"
CHAMPS_PROFESSIONS = ("professions_attendues", "pistes_acceptables", "professions_a_eviter")


def sans_accents_ni_majuscules(texte):
    texte = unicodedata.normalize("NFD", (texte or "").lower())
    return " ".join("".join(c for c in texte if unicodedata.category(c) != "Mn").split())


def lire_professions(chemin=PROFESSIONS):
    with open(chemin, encoding="utf-8", newline="") as fichier:
        return list(csv.DictReader(fichier))


def lire_profils(chemin=PROFILS):
    return json.loads(Path(chemin).read_text(encoding="utf-8"))["profils"]


def lire_correspondances(chemin=CORRESPONDANCES):
    try:
        return {c["nom"]: c["titre"] for c in json.loads(Path(chemin).read_text(encoding="utf-8"))["correspondances"]}
    except OSError:
        return {}


def noms_du_jeu(profils):
    """Tous les noms de professions du jeu, avec les profils où ils apparaissent."""
    noms = {}
    for p in profils:
        for champ in CHAMPS_PROFESSIONS:
            for nom in p.get(champ, []):
                noms.setdefault(nom, set()).add(p["numero"])
    return noms


def resoudre(nom, professions, correspondances):
    """(code, titre, méthode) ou (None, None, "non trouvé")."""
    par_titre = {p["titre"]: p["code"] for p in professions}
    if nom in par_titre:
        return par_titre[nom], nom, "titre exact"
    par_norme = {sans_accents_ni_majuscules(t): t for t in par_titre}
    titre = par_norme.get(sans_accents_ni_majuscules(nom))
    if titre:
        return par_titre[titre], titre, "sans accents ni majuscules"
    titre = correspondances.get(nom)
    if titre in par_titre:
        return par_titre[titre], titre, "correspondance justifiée"
    return None, None, "non trouvé"


def codes_du_profil(profil, professions, correspondances):
    """{champ: [codes]} pour un profil (les noms non trouvés sont ignorés et listés à part)."""
    resultat, non_trouves = {}, []
    for champ in CHAMPS_PROFESSIONS:
        resultat[champ] = []
        for nom in profil.get(champ, []):
            code, _titre, _methode = resoudre(nom, professions, correspondances)
            if code:
                resultat[champ].append(code)
            else:
                non_trouves.append(nom)
    return resultat, non_trouves
