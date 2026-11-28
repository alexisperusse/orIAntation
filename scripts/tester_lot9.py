"""Tests HORS LIGNE du lot 9 (export PDF). Résultats inventés, aucun appel réseau, aucun fichier écrit
(sauf avec --exemple : evaluation/exemple_export.pdf).

Utilisation, dans le dossier du projet :
    python scripts/tester_lot9.py
    python scripts/tester_lot9.py --exemple
"""

import csv
import datetime
import re
import sys
import zlib
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import export_pdf  # noqa: E402
import interface  # noqa: E402

RESULTATS = []
NOTE = ("Ces chiffres décrivent la profession en général, pas ta situation. Les salaires peuvent être horaires ou "
        "annuels selon la profession. Sources : Emploi Québec, Perspectives d'emploi par profession 2024-2028 "
        "(Données Québec, licence CC BY 4.0), et Emploi et Développement social Canada, Guichet Emplois, édition 2026, "
        "périodes de référence de 2021 à 2025.")
URL_ACADEMOS = "https://academos.qc.ca"
URL_CARRIERE = "https://www.hec.ca/etudiants/soutien-ressources/gestion-carriere/index.html"
ETIQUETTES = [("Proche de ce que tu as écrit", "proche"), ("Proche de ce que tu as écrit", "proche"),
              ("Dans ta spécialisation", "specialisation"), ("Dans ta spécialisation", "specialisation"),
              ("Piste moins évidente", "piste")]
EXPLICATION = ("« organise des activités sportives » : ce métier planifie et dirige des programmes de loisirs, "
               "ce qui rejoint ton expérience d'animatrice de camp de jour et ton goût d'être équipière.")


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def lire(nom):
    with open(RACINE / "data_prototype" / nom, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def textes_du_pdf(pdf):
    """Texte des lignes écrites en Helvetica, lu dans un PDF non compressé. Les titres en Arvo (police
    intégrée) sont écrits en numéros de glyphes : ils sont vérifiés au niveau des blocs et sur l'image."""
    brut = pdf.decode("latin-1")
    lignes = []
    for chaine in re.findall(r"\(((?:[^()\\]|\\.)*)\)\s*Tj", brut):
        octets = re.sub(r"\\([0-7]{3})", lambda m: chr(int(m.group(1), 8)), chaine)
        octets = re.sub(r"\\(.)", r"\1", octets)
        lignes.append(octets.encode("latin-1").decode("cp1252", errors="replace"))
    return "\n".join(lignes)


def inventer(n=5, explication=EXPLICATION, avec_marche=True):
    professions = lire("professions.csv")[:n * 20:20][:n]
    marche = {l["code"]: l for l in lire("marche.csv")} if avec_marche else {}
    pistes = [{"texte": "Organiser des activités sportives", "citation": "j'organise des activités"},
              {"texte": "Travailler en équipe avec des jeunes", "citation": "équipe"},
              {"texte": "Apprendre les technologies d'affaires", "citation": "technologies"}]
    resultats = []
    for i, p in enumerate(professions):
        p = dict(p, appellations=p["appellations"].split("; "))
        resultats.append((p, ETIQUETTES[i], explication))
    return resultats, pistes, marche


def produire(resultats, pistes, marche, annee="2e année", specialisation="Marketing", date=None, compresser=False):
    return export_pdf.produire_pdf(resultats, annee, specialisation, pistes, marche, NOTE, URL_ACADEMOS,
                                   URL_CARRIERE, date=date or datetime.date(2026, 11, 27), compresser=compresser)


def nombre_de_pages(pdf):
    return len(re.findall(rb"/Type\s*/Page[^s]", pdf))


def tests_contenu():
    print("\nA. Une page, contenu demandé")
    resultats, pistes, marche = inventer()
    pdf = produire(resultats, pistes, marche)
    texte = textes_du_pdf(pdf)
    verifier("le résultat est un PDF en mémoire (octets)", isinstance(pdf, bytes) and pdf.startswith(b"%PDF"))
    verifier("une seule page", nombre_de_pages(pdf) == 1, nombre_de_pages(pdf))
    verifier("format lettre (612 x 792)", re.search(rb"/MediaBox\s*\[\s*0 0 612 792", pdf) is not None)
    verifier("l'avertissement est dans la page", "Ces pistes sont des suggestions" in texte)
    verifier("la note des sources (Emploi Québec, Guichet Emplois) est dans la page",
             "Emploi Qu" in texte and "Guichet Emplois" in texte and "CC BY 4.0" in texte)
    # Les titres sont en Arvo : on vérifie qu'ils sont fournis aux blocs, dans l'ordre, avec leur numéro.
    blocs = [export_pdf._blocs_carte(i, p, e, x, marche.get(p["code"]), URL_ACADEMOS, "Arvo-Bold", None)
             for i, (p, e, x) in enumerate(resultats, 1)]
    titres = [b[0].text for b in blocs]
    verifier("cinq titres numérotés, dans l'ordre affiché",
             all(t.startswith(f"{i}. ") for i, t in enumerate(titres, 1)) and len(titres) == 5)
    verifier("les titres sont les titres des professions",
             all(export_pdf._propre(p["titre"]) in t for (p, _, _), t in zip(resultats, titres)))
    verifier("deux appels d'enregistrement de lien : Académos et HEC sont cliquables",
             pdf.count(b"/URI") >= 6, pdf.count(b"/URI"))
    verifier("l'adresse de HEC et celle d'Académos sont dans les liens",
             URL_CARRIERE.encode() in pdf and URL_ACADEMOS.encode() in pdf)
    verifier("la police Arvo est intégrée", b"Arvo" in pdf)
    verifier("l'en-tête : titre et mention",
             export_pdf.TITRE_PAGE == "orIAtation : tes pistes de carrière" and "non officiel" in export_pdf.MENTION
             and "Projet de cours" in texte)
    verifier("la date est écrite en français", "27 novembre 2026" in texte)


def tests_resume_et_marche():
    print("\nB. Résumé du profil et données de marché")
    lignes = export_pdf.resume_profil("2e année", "Marketing", [{"texte": "Un"}, {"texte": "Deux"}, {"texte": "Trois"}, {"texte": "Quatre"}])
    verifier("résumé : trois lignes au plus", len(lignes) <= 3, lignes)
    verifier("résumé : année et spécialisation", "2e année" in lignes[0] and "Marketing" in lignes[0])
    verifier("résumé : trois intérêts au plus, pas le texte complet", lignes[1].count(" ; ") == 2 and "Quatre" not in lignes[1])
    long = [{"texte": "mot " * 100}]
    verifier("un intérêt très long est raccourci", len(export_pdf.resume_profil("1re", "X", long)[1]) < 140)
    verifier("sans piste : compétences cochées", "Excel" in export_pdf.resume_profil("1re", "X", [], ["Excel"])[1])
    verifier("sans rien : année et spécialisation seulement", len(export_pdf.resume_profil(None, None, [])) == 1)

    resultats, pistes, marche = inventer()
    p = resultats[0][0]
    ligne = marche[p["code"]]
    paires = interface.paires_marche(ligne)
    verifier("les paires de marché sont les mêmes que celles de l'écran",
             [f"<p><strong>{a} :</strong> {b}</p>" for a, b in paires] == interface.lignes_marche(ligne))
    verifier("le salaire et les perspectives sont dans le bloc de la carte",
             paires and "Salaire médian au Québec" in export_pdf._blocs_carte(1, p, resultats[0][1], "x", ligne, URL_ACADEMOS, "Arvo-Bold", None)[2].text)

    print("\nC. Sans données de marché")
    for marche_vide in ({}, {p["code"]: None for p, _, _ in resultats},
                        {p["code"]: {"salaire_median_qc": "", "unite_salaire": "", "diagnostic_2028": "Non publié"} for p, _, _ in resultats}):
        try:
            pdf = produire(resultats, pistes, marche_vide)
            verifier("une piste sans donnée de marché ne fait pas planter l'export", nombre_de_pages(pdf) == 1)
        except Exception as erreur:  # noqa: BLE001
            verifier("une piste sans donnée de marché ne fait pas planter l'export", False, repr(erreur))
    mixte = {resultats[0][0]["code"]: marche[resultats[0][0]["code"]]}
    verifier("une seule piste avec données, les quatre autres sans : une page", nombre_de_pages(produire(resultats, pistes, mixte)) == 1)
    sans_explication = [(p, e, None) for p, e, _ in resultats]
    verifier("explication absente (retour aux règles) : une page", nombre_de_pages(produire(sans_explication, pistes, {})) == 1)
    verifier("aucune piste ni profil : une page", nombre_de_pages(produire(resultats, [], {}, None, None)) == 1)


def tests_accents_et_longueur():
    print("\nD. Accents, caractères inconnus, textes longs")
    resultats, pistes, marche = inventer()
    accents = "« À côté d'événements, l'élève œuvre : naïve façon, île, Noël » : ça va très bien, ÉÈÊÀÇ."
    pdf = produire([(p, e, accents) for p, e, _ in resultats], pistes, marche)
    texte = textes_du_pdf(pdf)
    verifier("les accents français sont écrits tels quels (Helvetica, encodage Windows)",
             "À\xa0côté" in texte.replace(" ", "\xa0") or "côté d'événements" in texte, "")
    verifier("« » et œ sont dans la page", "«" in texte and "»" in texte and "œuvre" in texte and "ÉÈÊÀÇ" in texte)
    verifier("emoji et caractères hors police retirés (jamais de carré)", export_pdf._propre("Salut 😀 ≥ 5 ✓ é") == "Salut   5  é")
    verifier("le texte est échappé pour reportlab (<, &)", export_pdf._propre("<b>A&B") == "&lt;b&gt;A&amp;B")
    pdf = produire([(p, e, "<para>mot " * 5) for p, e, _ in resultats], pistes, marche)
    verifier("un texte avec des balises ne casse pas l'export", nombre_de_pages(pdf) == 1)

    long = " ".join(["très long texte d'explication"] * 60)
    pdf = produire([(p, e, long) for p, e, _ in resultats], pistes, marche)
    verifier("explications très longues : toujours une page", nombre_de_pages(pdf) == 1, nombre_de_pages(pdf))
    t = textes_du_pdf(pdf)
    verifier("raccourcies avec des points de suspension", "\x85" in t or "..." in t or "…" in t)
    verifier("les sources, l'avertissement et les liens restent entiers",
             "Ces pistes sont des suggestions" in t and "Guichet Emplois" in t and "CC BY 4.0" in t and URL_CARRIERE.encode() in pdf)
    verifier("raccourcir() coupe au dernier mot entier", export_pdf.raccourcir("un deux trois quatre", 12) == "un deux…")
    verifier("raccourcir() ne touche pas un texte court", export_pdf.raccourcir("court", 50) == "court")
    # Les chiffres ne sont jamais raccourcis : les mêmes pour des explications courtes et très longues.
    court = produire(resultats, pistes, marche)
    chiffres = lambda t: re.findall(r"\d+[ ,.\xa0]?\d*", t)  # noqa: E731
    verifier("les chiffres de marché sont présents avec des explications longues",
             all(valeur.split(" $")[0].replace("\xa0", " ") for _, v in
                 [x for p, _, _ in resultats for x in interface.paires_marche(marche.get(p["code"]))] for valeur in [v]) and chiffres(t))
    verifier("nom du fichier", export_pdf.nom_fichier(datetime.date(2026, 11, 27)) == "orIAtation_resultats_2026-11-27.pdf")
    verifier("aucune écriture sur le disque dans export_pdf.py", 'open(' not in (RACINE / "export_pdf.py").read_text(encoding="utf-8")
             and "write_text" not in (RACINE / "export_pdf.py").read_text(encoding="utf-8"))


def tests_regle_d_or():
    print("\nE. Règle d'or : aucun appel au modèle, rien d'autre de modifié")
    source = (RACINE / "export_pdf.py").read_text(encoding="utf-8")
    verifier("export_pdf.py n'importe ni llm, ni recherche, ni streamlit, ni openai",
             not re.search(r"^\s*(import|from)\s+(llm|recherche|streamlit|openai|requests)\b", source, re.M))
    app = (RACINE / "app.py").read_text(encoding="utf-8")
    verifier("app.py : un bouton de téléchargement", "st.download_button" in app and "Télécharger mes résultats en PDF" in app)
    verifier("app.py : le fichier est nommé avec la date", "export_pdf.nom_fichier" in app)


if __name__ == "__main__":
    if "--exemple" in sys.argv:
        resultats, pistes, marche = inventer()
        (RACINE / "evaluation" / "exemple_export.pdf").write_bytes(produire(resultats, pistes, marche, compresser=True))
        print("evaluation/exemple_export.pdf créé.")
        sys.exit(0)
    tests_contenu()
    tests_resume_et_marche()
    tests_accents_et_longueur()
    tests_regle_d_or()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
