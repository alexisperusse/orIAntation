"""Tests HORS LIGNE du lot 12 : le nom du produit est « orIAntation », jamais l'ancien nom erroné.

Vérifie les textes vus par une personne : code de l'application et de l'interface, consignes du modèle,
PDF d'export (titre, nom du fichier, texte) et 1re page de l'application (AppTest, sans appel au modèle).
Seules exceptions permises : les variables techniques ORIATATION_ASSETS et ORIATATION_RETROACTION
(jamais affichées, gardées pour ne pas casser les réglages existants).

Utilisation, dans le dossier du projet :
    python scripts/tester_lot12.py
"""

import datetime
import os
import re
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))
os.environ["ORIATATION_RETROACTION"] = str(Path(tempfile.mkdtemp()) / "votes.csv")  # jamais le vrai fichier

import export_pdf  # noqa: E402
import interface  # noqa: E402

RESULTATS = []
ANCIEN = re.compile(r"oriatation", re.I)
VARIABLES_TECHNIQUES = re.compile(r"ORIATATION_(ASSETS|RETROACTION)")
NOM = "orIAntation"


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def sans_ancien_nom(texte):
    return not ANCIEN.search(VARIABLES_TECHNIQUES.sub("", texte))


def tests_sources():
    print("\nA. Code de l'application et consignes")
    fichiers = ["app.py", "interface.py", "export_pdf.py", "chat.py", "llm.py"]
    fichiers += [str(p.relative_to(RACINE)) for p in sorted((RACINE / "prompts").glob("*.md"))]
    for nom in fichiers:
        texte = (RACINE / nom).read_text(encoding="utf-8")
        lignes = [i for i, l in enumerate(texte.splitlines(), 1) if not sans_ancien_nom(l)]
        verifier(f"{nom} : aucune occurrence de l'ancien nom", not lignes, f"lignes {lignes}")
    verifier("app.py : titre de l'onglet", f'page_title="{NOM}"' in (RACINE / "app.py").read_text(encoding="utf-8"))
    verifier("message d'accueil de l'assistant", f"l'assistant IA d'{NOM}" in interface.MESSAGE_BIENVENUE)
    verifier("consigne de l'assistant", f"l'assistant IA d'{NOM}" in (RACINE / "prompts" / "clavardage.md").read_text(encoding="utf-8"))


def tests_interface():
    print("\nB. Interface (textes produits)")
    ancien = os.environ.get("ORIATATION_ASSETS")
    os.environ["ORIATATION_ASSETS"] = tempfile.mkdtemp()  # sans logo : le nom s'affiche en texte
    try:
        import importlib
        sans_logo = importlib.reload(interface)
        morceaux = []
        for nom in [n for n in dir(sans_logo) if not n.startswith("__")]:  # __file__ : chemin du dossier, jamais affiché
            objet = getattr(sans_logo, nom)
            if isinstance(objet, str):
                morceaux.append(objet)
            elif isinstance(objet, (list, tuple)):
                morceaux += [x for x in objet if isinstance(x, str)]
        verifier("constantes de texte de interface.py : aucun ancien nom", all(sans_ancien_nom(m) for m in morceaux))
        verifier("le nom en texte (sans logo) est « orIAntation »",
                 f">{NOM}<" in (RACINE / "interface.py").read_text(encoding="utf-8"))
    finally:
        if ancien is None:
            os.environ.pop("ORIATATION_ASSETS", None)
        else:
            os.environ["ORIATATION_ASSETS"] = ancien
        importlib.reload(interface)


def tests_pdf():
    print("\nC. PDF d'export")
    import tester_lot9 as t9
    resultats, pistes, marche = t9.inventer()
    pdf = t9.produire(resultats, pistes, marche)
    verifier("titre du PDF", export_pdf.TITRE_PAGE == f"{NOM} : tes pistes de carrière")
    verifier("nom du fichier téléchargé", export_pdf.nom_fichier(datetime.date(2026, 11, 28)) == f"{NOM}_resultats_2026-11-28.pdf")
    verifier("métadonnée Title du PDF", f"(orIAntation".encode() in pdf or NOM.encode() in pdf)
    verifier("aucun ancien nom dans le PDF (octets et texte)",
             not ANCIEN.search(pdf.decode("latin-1")) and not ANCIEN.search(t9.textes_du_pdf(pdf)))


def tests_page():
    print("\nD. Première page de l'application (AppTest, aucun appel au modèle)")
    try:
        from streamlit.testing.v1 import AppTest
    except ImportError:
        print("  (AppTest indisponible : partie sautée)")
        return
    at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=60)
    at.run()
    textes = []
    for type_ in ("markdown", "title", "header", "subheader", "caption", "text", "button", "checkbox"):
        for element in getattr(at, type_, []):
            textes.append(str(getattr(element, "value", "")) + " " + str(getattr(element, "label", "")))
    tout = "\n".join(textes)
    verifier("la page de consentement s'affiche", bool(tout.strip()) and not at.exception, at.exception)
    verifier("aucun ancien nom dans la page", sans_ancien_nom(tout))


if __name__ == "__main__":
    tests_sources()
    tests_interface()
    tests_pdf()
    tests_page()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
