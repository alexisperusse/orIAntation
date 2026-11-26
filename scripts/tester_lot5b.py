"""Tests HORS LIGNE du lot 5b (rapport interne des votes, garde-fou). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot5b.py
"""

import csv
import datetime
import re
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

import rapport_votes  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def code_sans_commentaires(chemin):
    """Le code Python sans les commentaires ni les docstrings (une mention dans un commentaire n'est pas une lecture)."""
    import ast
    import io
    import tokenize

    source = chemin.read_text(encoding="utf-8")
    docstrings = {(n.body[0].value.lineno) for n in ast.walk(ast.parse(source))
                  if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body
                  and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant)
                  and isinstance(n.body[0].value.value, str)}
    morceaux = []
    for jeton in tokenize.generate_tokens(io.StringIO(source).readline):
        if jeton.type == tokenize.COMMENT or (jeton.type == tokenize.STRING and jeton.start[0] in docstrings):
            continue
        morceaux.append(jeton.string)
    return " ".join(morceaux)


def tests_garde_fou():
    print("\nB. Garde-fou : les votes ne servent jamais au modèle, à la recherche ni au classement")
    for nom in ("llm.py", "recherche.py"):
        code = code_sans_commentaires(RACINE / nom)
        verifier(f"{nom} ne mentionne pas le fichier des votes", not re.search(r"retroaction|RETROACTION|votes_cartes", code))
    app = code_sans_commentaires(RACINE / "app.py")
    verifier("app.py : le fichier des votes est ouvert une seule fois, en ajout (« a »), jamais en lecture",
             app.count("FICHIER_RETROACTION . open (") == 1 and 'FICHIER_RETROACTION . open ( "a"' in app
             and not re.search(r"read_text|DictReader|csv \. reader", app.split("def enregistrer_vote")[1].split("def voter")[0]))
    verifier("app.py : aucun lecteur CSV ne vise le fichier des votes",
             not re.search(r"(reader|read_text|open)\s*\(\s*FICHIER_RETROACTION", app.replace(" ", ""))
             or app.replace(" ", "").count("FICHIER_RETROACTION.open(") == 1)
    sources = " ".join(code_sans_commentaires(RACINE / f) for f in ("app.py", "interface.py", "llm.py", "recherche.py"))
    verifier("aucun de ces fichiers n'importe le rapport des votes", "rapport_votes" not in sources)
    for nom in ("decoupage.md", "choix_final.md", "clarification.md"):
        texte = (RACINE / "prompts" / nom).read_text(encoding="utf-8")
        verifier(f"consigne {nom} : aucune mention des votes", not re.search(r"vote|Utile|retroaction", texte))


def ecrire(chemin, lignes):
    with open(chemin, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerow(["date_heure", "code_profession", "etiquette", "vote"])
        ecrivain.writerows(lignes)


def tests_rapport():
    print("\nA. Rapport sur de petits fichiers temporaires")
    dossier = Path(tempfile.mkdtemp())
    absent = dossier / "absent.csv"
    texte = rapport_votes.rapport(absent)
    verifier("fichier absent : le rapport le dit, sans erreur", len(texte) == 1 and "Aucun fichier de votes" in texte[0])
    vide = dossier / "vide.csv"
    ecrire(vide, [])
    verifier("fichier sans vote : le rapport le dit", "aucun vote" in rapport_votes.rapport(vide)[0])

    debut = datetime.datetime(2026, 11, 25, 14, 0, 0)
    lignes = []
    # Directeur financier : 6 votes, dont 5 « Pas utile » (83 %) -> à revoir. Votes espacés de 10 minutes.
    for i in range(6):
        lignes.append([(debut + datetime.timedelta(minutes=10 * i)).isoformat(timespec="seconds"), "10010.00",
                       "Proche de ce que tu as écrit", "pas_utile" if i < 5 else "utile"])
    # Comptable : 4 votes « Pas utile » -> pas signalée (moins de 5 votes).
    for i in range(4):
        lignes.append([(debut + datetime.timedelta(hours=2, minutes=10 * i)).isoformat(timespec="seconds"), "11100.02",
                       "Dans ta spécialisation", "pas_utile"])
    # Rafale : 12 votes en 33 secondes (toutes les 3 s), à 16 h 59.
    rafale = debut + datetime.timedelta(hours=2)
    for i in range(12):
        lignes.append([(rafale + datetime.timedelta(seconds=3 * i, minutes=59)).isoformat(timespec="seconds"),
                       "21210.03", "Piste moins évidente", "utile"])
    # 9 votes en 30 secondes : pas une rafale.
    for i in range(9):
        lignes.append([(debut + datetime.timedelta(hours=5, seconds=3 * i)).isoformat(timespec="seconds"),
                       "41401.00", "Piste moins évidente", "utile"])
    lignes.append(["pas une date", "10010.00", "Proche de ce que tu as écrit", "utile"])
    fichier = dossier / "votes.csv"
    ecrire(fichier, lignes)
    avant = fichier.read_bytes()
    texte = "\n".join(rapport_votes.rapport(fichier))
    verifier("total et part de « Pas utile » (31 votes, 9 « Pas utile », 29 %)",
             "Votes en tout : 31, dont 9 « Pas utile » (29 %)." in texte, texte[:400])
    verifier("ligne illisible ignorée et comptée", "Lignes illisibles ignorées : 1." in texte)
    verifier("titre pris dans professions.csv", "Directeur financier (10010.00) : 6 vote(s), 83 % « Pas utile »" in texte)
    verifier("profession signalée : au moins 5 votes et plus de 60 % de « Pas utile »",
             re.search(r"Directeur financier \(10010\.00\)[^\n]*à revoir par l'équipe", texte))
    verifier("profession non signalée avec moins de 5 votes, même à 100 %",
             re.search(r"Comptable \(11100\.02\) : 4 vote\(s\), 100 % « Pas utile »$", texte, flags=re.M))
    verifier("par étiquette : les trois étiquettes", all(e in texte for e in rapport_votes.ETIQUETTES)
             and "- Proche de ce que tu as écrit : 6 vote(s), 83 % « Pas utile »  -> à revoir par l'équipe" in texte)
    verifier("rafale détectée, avec son heure : 12 votes", "- 12 votes entre 2026-11-25 16:59:00 et 16:59:33 : votes possiblement au hasard" in texte,
             texte[-400:])
    verifier("9 votes en moins de 60 secondes : pas de rafale", texte.count("votes possiblement au hasard") == 1)
    verifier("le rapport ne modifie jamais le fichier", fichier.read_bytes() == avant)

    longue = dossier / "longue.csv"
    ecrire(longue, [[(debut + datetime.timedelta(seconds=5 * i)).isoformat(timespec="seconds"), "10010.00",
                      "Proche de ce que tu as écrit", "utile"] for i in range(25)])
    trouvees = rapport_votes.rafales(rapport_votes.lire_votes(longue)[0])
    verifier("une longue rafale (25 votes, 5 s d'écart) est réunie en une seule", len(trouvees) == 1 and trouvees[0][2] == 25,
             trouvees)

    script = code_sans_commentaires(RACINE / "scripts" / "rapport_votes.py")
    verifier("rapport_votes.py n'ouvre le fichier qu'en lecture", '"w"' not in script and '"a"' not in script)


if __name__ == "__main__":
    tests_garde_fou()
    tests_rapport()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
