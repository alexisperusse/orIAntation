"""Tests HORS LIGNE du lot 4f (ligne « reliée à la piste » des candidates). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot4f.py
"""

import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import llm  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def tests():
    print("\nLot 4f. Ligne de chaque candidate")
    decoupage = {"pistes": [{"texte": "créer des campagnes sur les réseaux sociaux",
                             "citation": "J'aime comprendre ce qui fait qu'une campagne fonctionne"}], "a_eviter": []}
    fiches = [{"code": "11", "titre": "Analyste en marketing", "domaine": "Marketing et ventes", "famille": "x",
               "piste": "créer des campagnes sur les réseaux sociaux", "description": "Ils analysent."},
              {"code": "22", "titre": "Comptable", "domaine": "Comptabilité", "famille": "y",
               "piste": "compétences cochées : Leadership", "description": "Ils tiennent les comptes."}]
    m = llm.message_choix(decoupage, "Marketing", "Marketing et ventes", "2e année", fiches)
    ligne1 = next(x for x in m.splitlines() if x.startswith("- code 11"))
    ligne2 = next(x for x in m.splitlines() if x.startswith("- code 22"))
    verifier("format « reliée à la piste : texte (d'après : « citation ») »",
             "| reliée à la piste : créer des campagnes sur les réseaux sociaux "
             "(d'après : « J'aime comprendre ce qui fait qu'une campagne fonctionne ») |" in ligne1, ligne1)
    verifier("le texte de la piste n'est jamais entre « »",
             "« créer des campagnes" not in m and "« créer des campagnes" not in ligne1, m)
    verifier("ancienne forme « reliée à : « » disparue", "reliée à : «" not in m)
    verifier("compétences cochées : sans guillemets, sans « d'après »",
             "| reliée à la piste : compétences cochées : Leadership |" in ligne2, ligne2)
    sans_citation = llm.message_choix({"pistes": [{"texte": "vente"}], "a_eviter": []}, None, None, None,
                                      [dict(fiches[0], piste="vente")])
    verifier("piste sans citation : le texte sert de citation (comme dans la liste des pistes)",
             "reliée à la piste : vente (d'après : « vente ») |" in sans_citation, sans_citation)
    consignes = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")
    verifier("consigne : « Le texte d'une piste n'est pas une citation »",
             "Le texte d'une piste n'est pas une citation. Cite toujours les mots de l'étudiant, "
             "comme ceux qui suivent « d'après »." in consignes)


if __name__ == "__main__":
    tests()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
