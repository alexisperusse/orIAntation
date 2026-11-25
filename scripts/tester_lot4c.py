"""Tests HORS LIGNE du lot 4c (page des résultats, explications, citations, textes). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot4c.py
"""

import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

import interface  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def regle(selecteur):
    """Le contenu de la règle CSS qui commence exactement par ce sélecteur."""
    m = re.search(re.escape(selecteur) + r"\s*\{([^}]*)\}", interface.CSS)
    return m.group(1) if m else ""


def tests_a():
    print("\nA. Page des résultats")
    longue = ("Les analystes étudient les marchés. Ils préparent des rapports. "
              "Ils conseillent les dirigeants. Ils suivent les tendances.")
    carte = interface.carte_profession("proche", "Proche de ce que tu as écrit", "Analyste",
                                       "« j'aime les chiffres » : ce métier étudie les marchés.", longue, ["analyste"], "Finance")
    verifier("deux premières phrases visibles",
             '<p class="oria-carte-description">Les analystes étudient les marchés. Ils préparent des rapports.</p>' in carte)
    verifier("la suite dans un <details> « Lire la suite », avec le chevron SVG",
             '<details class="oria-suite"><summary><span>Lire la suite</span>' + interface.CHEVRON in carte
             and "Ils conseillent les dirigeants. Ils suivent les tendances.</p></details>" in carte)
    verifier("le <details> est fermé au départ", '<details class="oria-suite" open' not in carte)
    courte = interface.carte_profession("proche", "Proche", "A", None, "Une phrase. Deux phrases.", [], "Finance")
    verifier("description courte (2 phrases) : pas de « Lire la suite »", "Lire la suite" not in courte)
    une = interface.carte_profession("proche", "Proche", "A", None, "Une seule longue phrase, sans point final", [], "Finance")
    verifier("une seule phrase : pas de « Lire la suite »", "Lire la suite" not in une)
    piege = interface.carte_profession("proche", "Proche", "A", None,
                                       "Phrase un. Phrase deux. Puis <script>x</script> & suite.", [], "<b>D</b>")
    verifier("la suite et le domaine sont échappés",
             "<script>" not in piege and "&lt;script&gt;" in piege and "&lt;b&gt;D&lt;/b&gt;" in piege)
    verifier("couper_description : début et reste",
             interface.couper_description("A b. C d! E f? G h.") == ("A b. C d!", "E f? G h."))

    verifier("espace d'environ 12 px sous le titre (0.75rem), qui l'emporte sur la remise à zéro",
             "margin: 0 0 0.75rem !important" in regle(".stApp .oria-carte .oria-carte-titre"))
    verifier("espace sous « Pourquoi » avant la description",
             "margin: 0 0 1rem !important" in regle(".stApp .oria-carte .oria-pourquoi"))
    details = regle(".stApp .oria-carte .oria-carte-details")
    verifier("détails sous un fin filet gris, en petit, avec un espace régulier",
             "border-top: 1px solid" in details and "gap: 0.45rem" in details and "font-size: 0.9rem" in details)
    verifier("étiquettes en gras dans les détails",
             "<strong>Exemples d'appellations d'emploi :</strong>" in carte and "<strong>Domaine :</strong>" in carte)
    verifier("section compris : espace entre l'en-tête et le texte (règle plus précise que la remise à zéro)",
             "margin: 1.1rem 0 0.8rem !important" in regle(".stApp .oria-compris .oria-compris-intro"))

    app = (RACINE / "app.py").read_text(encoding="utf-8")
    nav = app[app.index("def boutons_navigation"):app.index("def afficher_consentement")]
    verifier("boutons du formulaire dans une rangée « distribute » (Précédent à gauche, Suivant à droite)",
             'horizontal=True, horizontal_alignment="distribute"' in nav and "st.columns" not in nav)
    verifier("ancienne règle « bouton_suivant » retirée du CSS", "st-key-bouton_suivant" not in interface.CSS)

    from streamlit.testing.v1 import AppTest

    for ecran in range(1, 7):
        at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=60)
        at.session_state["ecran"] = ecran
        at.run()
        ok = not at.exception and at.button(key="bouton_precedent") and at.button(key="bouton_suivant")
        verifier(f"écran {ecran} : Précédent et Suivant présents, aucune erreur", ok)


if __name__ == "__main__":
    tests_a()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
