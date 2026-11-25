"""Tests HORS LIGNE du lot 4 (formulaire, « Recommencer », textes longs). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot4.py
"""

import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import llm  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def nouvelle_page(etat=None, ecran=0):
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=180)
    at.session_state["ecran"] = ecran
    for cle, valeur in (etat or {}).items():
        at.session_state[cle] = valeur
    at.run()
    return at


def tests_b():
    print("\nB. Intérêts obligatoires (10 mots minimum)")
    court = "J'aime la musique et les jeux"  # 6 mots
    dix = "un deux trois quatre cinq six sept huit neuf dix"
    neuf = "un deux trois quatre cinq six sept huit neuf"
    for texte, attendu, nom in ((court, True, "texte de 6 mots"), (neuf, True, "texte de 9 mots"),
                                (dix, False, "texte de 10 mots"), ("", True, "zone vide")):
        at = nouvelle_page({"rep_interets": texte}, ecran=2)
        suivant = at.button(key="bouton_suivant")
        verifier(f"{nom} : « Suivant » {'grisé' if attendu else 'actif'}", suivant.disabled is attendu, suivant.disabled)
        message_visible = any("10 mots minimum" in c.value for c in at.caption)
        verifier(f"{nom} : message {'affiché' if attendu else 'absent'}", message_visible is attendu)
    at = nouvelle_page({"rep_interets": "mot  \n  espaces   multiples   et   retours " * 3}, ecran=2)
    verifier("les espaces multiples et les retours à la ligne ne comptent pas comme des mots",
             at.button(key="bouton_suivant").disabled is False)
    for ecran in (3, 5, 6):
        at = nouvelle_page({}, ecran=ecran)
        verifier(f"écran {ecran} : reste facultatif (« Suivant » actif)", at.button(key="bouton_suivant").disabled is False)


if __name__ == "__main__":
    tests_b()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
