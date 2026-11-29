"""Tests HORS LIGNE du lot 13 : les extraits « Pourquoi : » coupés proprement, à l'écran et dans le PDF.

Règle (extraits.couper_extrait) : texte entier s'il tient ; sinon fin de la dernière phrase complète
qui tient ; sinon dernier mot entier, sans ponctuation ni petit mot qui traîne, puis « … ».
Jamais « mot. » après une coupe (« …des entreprises, le. » devient « …des entreprises… »).

Utilisation, dans le dossier du projet :
    python scripts/tester_lot13.py
"""

import csv
import os
import re
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
os.environ["ORIATATION_RETROACTION"] = str(Path(tempfile.mkdtemp()) / "votes.csv")  # jamais le vrai fichier

import export_pdf  # noqa: E402
import extraits  # noqa: E402
import interface  # noqa: E402
import llm  # noqa: E402

RESULTATS = []
PETITS = "|".join(sorted(extraits.PETITS_MOTS, key=len, reverse=True))
FIN_FAUTIVE = re.compile(rf"(^|[\s'’])({PETITS})\s*[.…]$", re.I)

# Les deux explications réelles : le modèle a recopié la description coupée par llm.fiche_candidate.
ANALYSTE = ("« la finance » : ce métier rassemble et analyse de l'information financière comme les "
            "prévisions économiques, le volume d'échange et les mouvements de capitaux, les résultats "
            "financiers des entreprises, le.")
PRODUCTEUR = ("« le cinéma » : ce métier supervise les différentes étapes et les horaires de la production "
              "de spectacles, de films cinématographiques ou.")
COURT = "« les chiffres » : ce métier vérifie les états financiers des entreprises."


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def fin_propre(texte):
    return not FIN_FAUTIVE.search(texte)


def description(code):
    with open(RACINE / "data_prototype" / "professions.csv", encoding="utf-8") as f:
        return next(r["enonce"] for r in csv.DictReader(f) if r["code"] == code)


def tests_regle():
    print("Règle commune (extraits.couper_extrait)")
    a = extraits.couper_extrait(ANALYSTE)
    verifier("Analyste en placements : finit par « entreprises… »", a.endswith("des entreprises…"), a)
    verifier("Analyste en placements : plus de « le. » final", fin_propre(a), a)
    p = extraits.couper_extrait(PRODUCTEUR)
    verifier("Producteur de films : finit par « cinématographiques… »", p.endswith("films cinématographiques…"), p)
    verifier("Producteur de films : plus de « ou. » final", fin_propre(p), p)
    verifier("texte court gardé intact (sans limite)", extraits.couper_extrait(COURT) == COURT)
    verifier("texte court gardé intact (limite large)", extraits.couper_extrait(COURT, 500) == COURT)
    deux = "Première phrase courte. Deuxième phrase beaucoup plus longue qui ne tient pas dans la limite."
    verifier("coupe à la fin de la dernière phrase complète", extraits.couper_extrait(deux, 40) == "Première phrase courte.")
    mot = extraits.couper_extrait("les résultats financiers des entreprises, le volume", 45)
    verifier("coupe au mot entier, sans petit mot ni virgule", mot == "les résultats financiers des entreprises…", mot)
    verifier("« un deux… » comme avant (lot 9)", extraits.couper_extrait("un deux trois quatre", 12) == "un deux…")
    verifier("une fin normale n'est pas touchée", extraits.couper_extrait("Il gère des projets.") == "Il gère des projets.")
    verifier("« … » final avec petit mot réparé", extraits.couper_extrait("des films ou…") == "des films…")
    for code, titre in (("11101.02", "Analyste en placements"), ("51120.01", "Producteur de films")):
        d = extraits.couper_extrait(description(code), llm.LONGUEUR_DESCRIPTION)
        verifier(f"description SIPeC de {titre} coupée à 220 : fin propre", fin_propre(d) and len(d) <= 220, d)


def tests_meme_fonction():
    print("Écran et PDF : la même fonction")
    verifier("interface.couper_extrait est extraits.couper_extrait", interface.couper_extrait is extraits.couper_extrait)
    appels = []
    original = interface.couper_extrait
    interface.couper_extrait = lambda t, m=None: appels.append((t, m)) or "SENTINELLE"
    try:
        verifier("export_pdf.raccourcir passe par interface.couper_extrait",
                 export_pdf.raccourcir("abc", 10) == "SENTINELLE" and appels == [("abc", 10)])
        html = interface.carte_profession("proche", "Proche", "Titre", "abc", "Desc.", [], "Finance")
        verifier("la carte de l'écran passe par interface.couper_extrait", "SENTINELLE" in html)
    finally:
        interface.couper_extrait = original
    source_pdf = (RACINE / "export_pdf.py").read_text(encoding="utf-8")
    verifier("le PDF n'a plus sa propre coupe", "rsplit" not in source_pdf.split("def raccourcir")[1].split("\ndef ")[0])


def tests_affichage():
    print("Affichage")
    html = interface.carte_profession("proche", "Proche", "Analyste en placements", ANALYSTE, "Desc.", [], "Finance")
    pourquoi = re.search(r'oria-pourquoi">(.*?)</p>', html).group(1)
    verifier("écran : Analyste finit par « entreprises… »", pourquoi.endswith("des entreprises…"), pourquoi)
    html = interface.carte_profession("proche", "Proche", "Producteur", PRODUCTEUR, "Desc.", [], "Culture")
    pourquoi = re.search(r'oria-pourquoi">(.*?)</p>', html).group(1)
    verifier("écran : Producteur finit par « cinématographiques… »", pourquoi.endswith("cinématographiques…"), pourquoi)
    html = interface.carte_profession("proche", "Proche", "Titre", COURT, "Desc.", [], "Finance")
    verifier("écran : explication courte intacte", "états financiers des entreprises.</p>" in html)
    for texte, attendu in ((ANALYSTE, "des entreprises…"), (PRODUCTEUR, "cinématographiques…")):
        r = export_pdf.raccourcir(interface.guillemets_francais(texte), None)
        verifier(f"PDF sans limite : finit par « {attendu} »", r.endswith(attendu), r)
        r = export_pdf.raccourcir(interface.guillemets_francais(texte), 90)
        verifier("PDF avec limite : fin propre et « … »", fin_propre(r) and r.endswith("…") and len(r) <= 90, r)
    verifier("PDF : explication courte intacte", export_pdf.raccourcir(COURT, 300) == COURT)


if __name__ == "__main__":
    tests_regle()
    tests_meme_fonction()
    tests_affichage()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
