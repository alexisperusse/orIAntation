"""Tests HORS LIGNE du lot 5 (Académos, votes « Utile » / « Pas utile », lien de la bannière). Aucun appel réseau.

Les votes sont écrits dans un fichier TEMPORAIRE (variable ORIATATION_RETROACTION) : le vrai fichier
evaluation/retroaction.csv n'est jamais touché.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot5.py
"""

import csv
import os
import re
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

DOSSIER = tempfile.mkdtemp(prefix="oria_votes_")
FICHIER = Path(DOSSIER) / "evaluation" / "retroaction.csv"
os.environ["ORIATATION_RETROACTION"] = str(FICHIER)  # avant tout lancement de app.py
VRAI_FICHIER = RACINE / "evaluation" / "retroaction.csv"
CONTENU_AVANT = VRAI_FICHIER.read_bytes() if VRAI_FICHIER.exists() else None  # pour vérifier qu'il n'a pas bougé

import interface  # noqa: E402
import llm  # noqa: E402

RESULTATS = []
ACADEMOS = "https://academos.qc.ca"
GESTION = "https://www.hec.ca/etudiants/soutien-ressources/gestion-carriere/index.html"


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def lignes():
    return list(csv.reader(FICHIER.open(encoding="utf-8"))) if FICHIER.exists() else []


def tests_liens():
    print("\nA et C. Liens")
    app = (RACINE / "app.py").read_text(encoding="utf-8")
    verifier("adresses gardées dans des constantes en haut de app.py",
             f'URL_ACADEMOS = "{ACADEMOS}"' in app and f'URL_GESTION_CARRIERE = "{GESTION}"' in app
             and app.index("URL_ACADEMOS =") < app.index("def "))
    carte = interface.carte_profession("proche", "Proche", "Rédacteur (non technique)", None, "D.", [], "Culture",
                                       url_academos=ACADEMOS)
    verifier("carte : ligne « Parler à quelqu'un qui fait ce métier » avec le titre et le lien Académos",
             "<strong>Parler à quelqu'un qui fait ce métier :</strong> cherche « Rédacteur (non technique) » sur "
             in carte and f'<a class="oria-lien" href="{ACADEMOS}" target="_blank" rel="noopener noreferrer">Académos' in carte)
    verifier("la ligne est sous le domaine", carte.index("Domaine :") < carte.index("Parler à quelqu'un"))
    piege = interface.carte_profession("proche", "Proche", "<b>X</b> & Y", None, "D.", [], "Culture", url_academos=ACADEMOS)
    verifier("titre échappé dans la ligne Académos", "« &lt;b&gt;X&lt;/b&gt; &amp; Y »" in piege)
    verifier("sans adresse (anciens appels) : pas de ligne Académos", "Académos" not in interface.carte_profession(
        "proche", "Proche", "A", None, "D.", [], "Culture"))
    banniere = interface.banniere_fin(GESTION)
    verifier("bannière : lien vers le Service de gestion de carrière, nouvel onglet",
             f'<a class="oria-banniere-lien" href="{GESTION}" target="_blank" rel="noopener noreferrer">' in banniere
             and banniere.endswith("</section></a>"))
    verifier("bannière : « Voir les services » sous le texte",
             banniere.index("En parler avec un conseiller") < banniere.index("Voir les services"))
    verifier("bannière sans adresse : inchangée, pas de lien", "<a " not in interface.banniere_fin())

    from streamlit.testing.v1 import AppTest

    from tester_lot4 import ETAT_RESULTATS, faux_modele, nouvelle_page, DECOUPAGE_COURT

    original = llm.demander
    try:
        llm.demander = faux_modele(DECOUPAGE_COURT)
        at = nouvelle_page(ETAT_RESULTATS, ecran=7)
        textes = [m.value for m in at.markdown]
        cartes = [t for t in textes if 'class="oria-carte"' in t]
        verifier("page des résultats : 5 cartes, chacune avec le lien Académos",
                 len(cartes) == 5 and all(f'href="{ACADEMOS}"' in c for c in cartes))
        verifier("page des résultats : la bannière de fin est un lien",
                 any(f'href="{GESTION}"' in t and "Voir les services" in t for t in textes))
        verifier("page des résultats : 2 boutons de vote par carte",
                 sorted(b.label for b in at.button if str(b.key).startswith("vote_")) == ["Pas utile"] * 5 + ["Utile"] * 5)
    finally:
        llm.demander = original


def tests_votes():
    print("\nB. Votes")
    from tester_lot4 import ETAT_RESULTATS, faux_modele, nouvelle_page, DECOUPAGE_COURT

    original = llm.demander
    try:
        llm.demander = faux_modele(DECOUPAGE_COURT)
        verifier("aucun fichier avant le premier vote", not FICHIER.exists())
        at = nouvelle_page(ETAT_RESULTATS, ecran=7)
        verifier("afficher la page ne crée aucun fichier", not FICHIER.exists())
        titres = re.findall(r'class="oria-carte-titre"[^>]*>([^<]+)<', " ".join(m.value for m in at.markdown))

        at.button(key="vote_utile_2").click().run()
        rows = lignes()
        verifier("1 vote : en-tête + 1 ligne", len(rows) == 2 and rows[0] == ["date_heure", "code_profession", "etiquette", "vote"], rows)
        date, code, etiquette, vote = rows[1]
        verifier("la ligne : date et heure, code de la profession, étiquette de la carte, vote",
                 re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d", date) and re.fullmatch(r"\d{5}\.\d\d", code)
                 and etiquette in ("Proche de ce que tu as écrit", "Dans ta spécialisation", "Piste moins évidente")
                 and vote == "utile", rows[1])
        brut = FICHIER.read_text(encoding="utf-8")
        textes_etudiant = [ETAT_RESULTATS["rep_interets"], ETAT_RESULTATS["rep_experiences"], "organiser", "festival",
                           "Lien avec ta piste", "Pourquoi"] + titres
        verifier("aucun texte de l'étudiant, aucune piste, aucune explication, aucun titre dans le fichier",
                 not any(t in brut for t in textes_etudiant) and len(rows[1]) == 4, brut)

        markdown = " ".join(m.value for m in at.markdown)
        verifier("après le clic : « Merci pour ton avis » pour cette carte seulement",
                 markdown.count("Merci pour ton avis") == 1
                 and [b.key for b in at.button if str(b.key).startswith("vote_")].count("vote_utile_2") == 0
                 and len([b for b in at.button if str(b.key).startswith("vote_")]) == 8)

        # Un seul vote par carte : on rejoue le même vote directement (clic retardé, deuxième onglet…).
        at.session_state["votes_cartes"]  # existe
        at2 = at
        at2.run()
        verifier("rejouer la page n'ajoute aucune ligne", len(lignes()) == 2)
        app = (RACINE / "app.py").read_text(encoding="utf-8")
        verifier("voter() refuse un deuxième vote pour la même carte (le code est noté avant l'écriture)",
                 "if code in votes:\n        return" in app and app.index("votes[code] = vote") < app.index("enregistrer_vote(code, etiquette, vote)\n    except"))

        at.button(key="vote_pas_utile_4").click().run()
        rows = lignes()
        verifier("2e carte : 2e ligne, « Pas utile », sans nouvel en-tête",
                 len(rows) == 3 and rows[2][3] == "pas_utile" and rows[2][1] != rows[1][1], rows)
        verifier("les deux cartes votées affichent « Merci », les trois autres gardent leurs boutons",
                 " ".join(m.value for m in at.markdown).count("Merci pour ton avis") == 2
                 and len([b for b in at.button if str(b.key).startswith("vote_")]) == 6)
        verifier("les 5 cartes n'ont pas changé après les votes (résultats gardés dans la session)",
                 re.findall(r'class="oria-carte-titre"[^>]*>([^<]+)<', " ".join(m.value for m in at.markdown)) == titres)

        at.button(key="bouton_recommencer").click().run()
        verifier("« Recommencer à zéro » vide aussi les votes de la session (le fichier garde les lignes)",
                 "votes_cartes" not in at.session_state and len(lignes()) == 3)
    finally:
        llm.demander = original


def tests_fichier():
    print("\nB. Fichier, consentement, Git")
    gitignore = (RACINE / ".gitignore").read_text(encoding="utf-8")
    verifier("evaluation/retroaction.csv est dans .gitignore", "evaluation/retroaction.csv" in gitignore.splitlines())
    verifier("le vrai fichier de votes n'a pas été touché par ces tests",
             str(FICHIER).startswith(DOSSIER)
             and (VRAI_FICHIER.read_bytes() if VRAI_FICHIER.exists() else None) == CONTENU_AVANT)
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=60)
    at.run()
    texte = " ".join(m.value for m in at.markdown)
    verifier("consentement : nouvelle phrase sur les votes anonymes",
             "Rien de ce que tu écris n'est sauvegardé dans un compte ni sur un disque." in texte
             and "Seuls tes votes « Utile » ou "
             "« Pas utile », anonymes, sont gardés, pour améliorer le prototype." in texte
             and "Rien n'est sauvegardé dans un compte" not in texte)


if __name__ == "__main__":
    tests_liens()
    tests_votes()
    tests_fichier()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
