"""Tests HORS LIGNE du lot 4e (verbes au singulier après « ce métier »). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot4e.py
"""

import csv
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import llm  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def tests_table():
    print("\nB1. Table des verbes")
    table = llm.VERBES_SINGULIER
    verifier("89 verbes dans la table", len(table) == 89, len(table))
    noms = {"gouvernement", "développement", "département", "établissement", "équipement", "financement",
            "mouvement", "parlement", "placement", "rendement", "recrutement", "traitement", "également",
            "notamment", "généralement", "talent", "événements", "environnement", "aménagement"}
    verifier("aucun nom ni adverbe dans la table (« expriment » et « informent » sont des verbes)",
             not (noms & set(table)) and {"expriment", "informent"} <= set(table))
    mots = set()
    for ligne in csv.DictReader(open(RACINE / "data_prototype/professions.csv", encoding="utf-8")):
        mots |= {m.lower() for m in re.findall(r"[^\W\d_]+", ligne["enonce"])}
    verifier("chaque verbe de la table vient des 118 descriptions", set(table) <= mots, sorted(set(table) - mots))
    manquants = sorted(m for m in mots if m.endswith("ent") and not m.endswith("ment")
                       and m not in table and m != "talent")
    manquants += sorted(m for m in ("font", "sont") if m in mots and m not in table)
    verifier("tous les mots en « -ent » des descriptions sont dans la table (sauf « talent »)", not manquants, manquants)
    verifier("aucun pluriel vers lui-même", all(a != b for a, b in table.items()))


def tests_correction():
    print("\nB2. Correction après « ce métier »")
    cas = [
        ('"j\'aime les chiffres" : ce métier analysent et évaluent les données.',
         '"j\'aime les chiffres" : ce métier analyse et évalue les données.', "verbes réguliers"),
        ("« créer » : ce métier conçoivent, font et mettent en œuvre des plans.",
         "« créer » : ce métier conçoit, fait et met en œuvre des plans.", "verbes irréguliers (conçoivent, font, mettent)"),
        ("« x » : ce métier entretiennent et tiennent les registres.",
         "« x » : ce métier entretient et tient les registres.", "entretiennent, tiennent"),
        ("« x » : Ce métier Planifient et ORGANISENT.", "« x » : Ce métier Planifie et ORGANISE.", "majuscules gardées"),
        ("« les gens analysent ce métier font » : ce métier analysent.",
         "« les gens analysent ce métier font » : ce métier analyse.", "citation intacte, même avec « ce métier » dedans"),
        ('"Ils planifient" : ce métier dirigent le gouvernement et les événements du département.',
         '"Ils planifient" : ce métier dirige le gouvernement et les événements du département.',
         "citation intacte ; « gouvernement », « événements », « département » intacts"),
        ("« x » : ce métier coordonne et veillent à ce que les produits soient expédiés.",
         "« x » : ce métier coordonne et veille à ce que les produits soient expédiés.", "arrêt à « que »"),
        ("« x » : ce métier aident les clients qui recherchent un emploi.",
         "« x » : ce métier aide les clients qui recherchent un emploi.", "arrêt à « qui »"),
        ("« x » : ce métier offre ses services.", "« x » : ce métier offre ses services.", "déjà au singulier : inchangé"),
        ("« analysent » : ils analysent.", "« analysent » : ils analysent.", "sans « ce métier » : inchangé"),
        ("« x » : ce métier analysentx et planifiaient.", "« x » : ce métier analysentx et planifiaient.", "mots entiers seulement"),
    ]
    for avant, attendu, nom in cas:
        obtenu = llm.verbes_au_singulier(avant)
        verifier(nom, obtenu == attendu, obtenu)

    print("\nB3. Dans choisir_final : après la vérification")
    profil = {"interets": "J'aime les chiffres et créer des tableaux.", "experiences": "", "competences": [], "a_eviter": ""}
    codes = ["11", "22", "33", "44", "55"]
    fiches = [{"code": c, "titre": c, "domaine": "Finance", "famille": "x", "description": "", "piste": ""} for c in codes]
    reponse = json.dumps({"choix": [{"code": c, "etiquette": llm.ETIQUETTE_PROCHE,
                                     "explication": '"j\'aime les chiffres" : ce métier analysent les données.'} for c in codes]})
    original = llm.demander
    try:
        llm.demander = lambda *_a, **_k: {"texte": reponse, "fournisseur": "F", "fin": "stop", "jetons_total": 0, "secondes": 0}
        r = llm.choisir_final({"pistes": [], "a_eviter": []}, "Finance", "Finance", "1re année", fiches, profil=profil)
        verifier("explication affichée corrigée", not r["plan_b"]
                 and r["choix"][0]["explication"] == '"j\'aime les chiffres" : ce métier analyse les données.', r["choix"][:1])
        verifier("le texte du modèle est gardé pour le suivi (explication_modele)",
                 r["choix"][0]["explication_modele"] == '"j\'aime les chiffres" : ce métier analysent les données.')
    finally:
        llm.demander = original


if __name__ == "__main__":
    tests_table()
    tests_correction()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
