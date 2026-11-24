"""Tests HORS LIGNE du lot 2 (règles et textes d'affichage). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot2.py
"""

import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

from tester_decoupage import charger_choix_de_app  # noqa: E402  (lit app.py sans lancer Streamlit)

APP = charger_choix_de_app()
choisir = APP["choisir_resultats"]
PROCHE, SPECIALISATION, PISTE = APP["PROCHE"][0], APP["SPECIALISATION"][0], APP["PISTE"][0]
COMP = APP["PREFIXE_COMPETENCES"] + "Leadership"
RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def prof(code, domaine, morceau="une piste"):
    return {"code": code, "titre": f"Profession {code}", "domaine": domaine, "morceau": morceau}


def resume(choisies):
    return [(p["code"], etiquette) for p, (etiquette, _style) in choisies]


def tests_regles():
    print("\nC1. Piste moins évidente reliée à une vraie piste")
    candidates = [
        prof("A", "Finance"), prof("B", "Finance"),
        prof("C", "Comptabilité"), prof("D", "Comptabilité"),
        prof("HUB", "Technologies de l'information", COMP),  # reliée au bloc des compétences
        prof("CULT", "Culture", "j'aime le théâtre"),
    ]
    classement = [candidates[i] for i in (4, 0, 1, 2, 3, 5)]  # le hub est 1er de la fusion
    choisies = choisir({"candidates": candidates, "classement": classement}, "Finance")
    verifier("le hub du bloc des compétences est écarté", resume(choisies)[-1] == ("CULT", PISTE), resume(choisies))
    verifier("pas de règle de secours", not choisies[-1][0].get("piste_secours"))

    print("\nC1 bis. Aucune candidate reliée à une piste dans une famille absente : règle de secours")
    candidates = [prof("A", "Finance"), prof("B", "Finance"), prof("C", "Finance"), prof("D", "Finance"),
                  prof("HUB", "Technologies de l'information", COMP)]
    autre = prof("ENV", "Environnement")  # hors des 20 candidates
    classement = candidates + [autre]
    choisies = choisir({"candidates": candidates, "classement": classement}, None)
    verifier("la règle actuelle reprend la main", resume(choisies)[-1][1] == PISTE, resume(choisies))
    verifier("la piste est marquée « piste_secours »", choisies[-1][0].get("piste_secours") is True)

    print("\nC2. Places « Dans ta spécialisation » limitées aux 20 candidates")
    candidates = [prof("A", "Culture"), prof("B", "Culture"), prof("FIN1", "Finance"),
                  prof("C", "Communications"), prof("D", "Design"), prof("E", "Éducation")]
    hors = prof("FIN2", "Finance")  # du bon domaine, mais pas parmi les candidates
    classement = [hors] + candidates
    choisies = choisir({"candidates": candidates, "classement": classement}, "Finance")
    r = resume(choisies)
    verifier("une seule profession du domaine dans les candidates -> 1 place « Spécialisation »",
             r[2] == ("FIN1", SPECIALISATION), r)
    verifier("la profession hors des candidates n'est pas affichée", "FIN2" not in [c for c, _ in r], r)
    verifier("la place libre revient à la candidate suivante, étiquette « Proche »", r[3] == ("C", PROCHE), r)
    verifier("toujours 5 professions", len(r) == 5, r)

    print("\nC2 bis. Aucune profession du domaine dans les candidates")
    candidates = [prof(c, "Culture") for c in "ABCDEF"] + [prof("G", "Environnement")]
    choisies = choisir({"candidates": candidates, "classement": candidates + [prof("FIN", "Finance")]}, "Finance")
    r = resume(choisies)
    verifier("4 « Proche » puis la piste", [e for _, e in r] == [PROCHE] * 4 + [PISTE], r)


if __name__ == "__main__":
    tests_regles()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
