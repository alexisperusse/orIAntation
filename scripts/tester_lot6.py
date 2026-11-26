"""Tests HORS LIGNE du lot 6 (données de marché, affichées seulement). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot6.py
"""

import csv
import json
import os
import re
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))
os.environ["ORIATATION_RETROACTION"] = str(Path(tempfile.mkdtemp()) / "votes.csv")  # jamais le vrai fichier

import interface  # noqa: E402
import llm  # noqa: E402
import preparer_marche  # noqa: E402

RESULTATS = []
MARCHE = RACINE / "data_prototype" / "marche.csv"


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def lire(chemin, encodage="utf-8"):
    with open(chemin, encoding=encodage, newline="") as fichier:
        return list(csv.DictReader(fichier))


def nombre_affiche(texte):
    """« 57 200 » ou « 62,50 » (tel qu'affiché) -> 57200.0 ou 62.5."""
    return float(texte.replace(interface.ESPACE_FINE, "").replace(" ", "").replace(",", "."))


def tests_sources():
    print("\nD1. Toute valeur affichée existe dans les fichiers sources")
    salaires = {l["NOC_CNP"].removeprefix("NOC_"): l for l in lire(preparer_marche.SALAIRES, "utf-8-sig")
                if l["prov"] == "QC" and l["ER_Code_Code_RE"] == "ER24"}
    perspectives = {l["Code_CNP_2021"]: l for l in lire(preparer_marche.PERSPECTIVES, "utf-8-sig")
                    if l["Nom_Region"] == "Ensemble du Québec"}
    marche = {l["code"]: l for l in lire(MARCHE)}
    professions = lire(RACINE / "data_prototype" / "professions.csv")
    verifier("marche.csv : une ligne par profession (118)", len(marche) == 118 and set(marche) == {p["code"] for p in professions})

    original = preparer_marche.SORTIE
    try:
        preparer_marche.SORTIE = Path(tempfile.mkdtemp()) / "marche.csv"
        preparer_marche.preparer()
        verifier("marche.csv est à jour (identique à une nouvelle sortie du script)",
                 preparer_marche.SORTIE.read_text(encoding="utf-8") == MARCHE.read_text(encoding="utf-8"))
    finally:
        preparer_marche.SORTIE = original

    erreurs, salaires_vus, diagnostics_vus = [], 0, 0
    for code, ligne in marche.items():
        cnp = code[:5]
        for html in interface.lignes_marche(ligne):
            if "Salaire médian" in html:
                salaires_vus += 1
                m = re.search(r":</strong> ([\d\u202f,]+)\u00a0\$ (de l'heure|par année)</p>", html)
                source = salaires.get(cnp, {})
                attendu_unite = "par année" if source.get("Annual_Wage_Flag_Salaire_annuel") == "1" else "de l'heure"
                if not m or not source or nombre_affiche(m.group(1)) != float(source["Median_Wage_Salaire_Median"]) \
                        or m.group(2) != attendu_unite:
                    erreurs.append((code, html))
            else:
                diagnostics_vus += 1
                source = perspectives.get(cnp, {}).get("Diagnostic_2028", "")
                if interface.DIAGNOSTICS.get(source.strip().lower()) not in html:
                    erreurs.append((code, html))
    verifier(f"{salaires_vus} salaires affichés = médiane du Québec entier (QC, ER24), bonne unité", not erreurs, erreurs[:3])
    verifier(f"{diagnostics_vus} perspectives affichées = diagnostic « Ensemble du Québec »", not erreurs)
    verifier("comptes attendus : 116 salaires, 108 diagnostics publiés", salaires_vus == 116 and diagnostics_vus == 108,
             (salaires_vus, diagnostics_vus))


def tests_absentes():
    print("\nD2. Une donnée absente n'est pas affichée")
    marche = {l["code"]: l for l in lire(MARCHE)}
    sans_salaire = marche["00012.00"]  # Cadre supérieur, services financiers : médiane du Québec absente
    verifier("salaire absent au Québec : case vide, même si le Canada en a un (jamais mélangés)",
             sans_salaire["salaire_median_qc"] == "" and sans_salaire["unite_salaire"] == "")
    verifier("salaire absent : aucune ligne « Salaire médian »",
             not any("Salaire médian" in l for l in interface.lignes_marche(sans_salaire)))
    non_publie = [l for l in marche.values() if l["diagnostic_2028"] == "Non publié"]
    verifier("diagnostic « Non publié » (10 professions) : aucune ligne « Perspectives »",
             len(non_publie) == 10 and not any("Perspectives" in h for l in non_publie for h in interface.lignes_marche(l)))
    verifier("aucune donnée de marché : aucune ligne", interface.lignes_marche(None) == []
             and interface.lignes_marche({"salaire_median_qc": "", "unite_salaire": "", "diagnostic_2028": ""}) == [])
    verifier("valeur illisible ou unité inconnue : aucune ligne, jamais de valeur inventée",
             interface.lignes_marche({"salaire_median_qc": "abc", "unite_salaire": "horaire"}) == []
             and interface.lignes_marche({"salaire_median_qc": "40", "unite_salaire": "mensuel"}) == [])
    carte = interface.carte_profession("proche", "Proche", "Cadre", None, "D.", [], "Finance", marche=sans_salaire)
    verifier("carte sans salaire ni diagnostic : ni « Salaire » ni « Perspectives »",
             "Salaire" not in carte and "Perspectives" not in carte)
    carte = interface.carte_profession("proche", "Proche", "Directeur financier", None, "D.", [], "Finance",
                                       url_academos="https://academos.qc.ca", marche=marche["10010.00"])
    verifier("ordre : domaine, salaire, perspectives, puis Académos",
             carte.index("Domaine :") < carte.index("Salaire médian") < carte.index("Perspectives") < carte.index("Académos"))
    verifier("affichage sobre : ni couleur ni classe sur les lignes de marché (texte gris des détails)",
             not any("style=" in h or "class=" in h for l in marche.values() for h in interface.lignes_marche(l))
             and not re.search(r"(rouge|vert|red|green|#c0392b|#2ecc71)", "".join(interface.DIAGNOSTICS.values())))


def tests_requetes():
    print("\nD3. Aucune donnée de marché dans les requêtes au modèle, aucun texte de l'étudiant dans marche.csv")
    import streamlit as st
    from streamlit.testing.v1 import AppTest

    envoyes = []
    consignes_choix = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")
    decoupage = json.dumps({"pistes": [
        {"texte": "analyser des données financières", "citation": "J'aime analyser les états financiers", "source": "intérêts"},
        {"texte": "budget d'un club", "citation": "Trésorier de mon club de soccer", "source": "expériences"}]})

    def faux(messages, *_a, **_k):
        envoyes.append(json.dumps(messages, ensure_ascii=False))
        if messages[0]["content"] == consignes_choix:
            codes = re.findall(r"^- code (\S+) \|", messages[1]["content"], flags=re.M)
            texte = json.dumps({"choix": [{"code": c, "etiquette": llm.ETIQUETTE_PROCHE,
                                           "explication": '"J\'aime analyser" : lien.'} for c in codes[:5]]})
        elif "clarification" in messages[0]["content"][:400] or "questions" in messages[0]["content"][:600]:
            texte = '{"statut": "ok", "questions": []}'
        else:
            texte = decoupage
        return {"texte": texte, "fournisseur": "F", "fin": "stop", "jetons_total": 0, "secondes": 0}

    original = llm.demander
    try:
        llm.demander = faux
        st.cache_resource.clear()
        at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=180)
        at.session_state["ecran"] = 7
        etat = {"rep_specialisation": "Finance", "rep_annee": "2e année",
                "rep_interets": "J'aime analyser les états financiers et comprendre comment les entreprises gagnent leur argent.",
                "rep_experiences": "Trésorier de mon club de soccer pendant deux ans, je préparais le budget."}
        for cle, valeur in etat.items():
            at.session_state[cle] = valeur
        at.run()
        textes = [m.value for m in at.markdown]
        verifier("page affichée : 5 cartes, des lignes de marché, et la note des sources",
                 not at.exception and sum('class="oria-carte"' in t for t in textes) == 5
                 and any("Salaire médian au Québec" in t for t in textes)
                 and '<p class="oria-source">Ces chiffres décrivent la profession en général, pas ta situation. '
                 "Les salaires peuvent être horaires ou annuels selon la profession. "
                 "Sources : Emploi Québec, Perspectives d'emploi par profession 2024-2028 (Données Québec, licence "
                 "CC BY 4.0), et Emploi et Développement social Canada, Guichet Emplois, édition 2026, "
                 "périodes de référence de 2021 à 2025.</p>" in textes)
        tout = " ".join(envoyes)
        marche = lire(MARCHE)
        motifs = ["Salaire médian", "salaire_median", "Perspectives d'emploi", "diagnostic", "Diagnostic",
                  "Léger Déficit", "Non publié", "emploi_estime", "Guichet", "marche.csv"]
        verifier(f"{len(envoyes)} requêtes au modèle : aucun mot des données de marché", envoyes and not any(m in tout for m in motifs),
                 [m for m in motifs if m in tout])
        salaires_affiches = [l["salaire_median_qc"] for l in marche if l["salaire_median_qc"]]
        verifier("aucun salaire de marche.csv recopié dans les lignes des candidates",
                 not any(f" {s} $" in tout or f"salaire : {s}" in tout for s in salaires_affiches))
        fiche = llm.fiche_candidate({"code": "1", "titre": "t", "domaine": "d", "enonce": "e", "morceau": "m"}, "f", "x")
        verifier("une candidate envoyée au modèle n'a que ses champs habituels",
                 set(fiche) == {"code", "titre", "description", "domaine", "famille", "piste"})
    finally:
        llm.demander = original
        st.cache_resource.clear()

    contenu = MARCHE.read_text(encoding="utf-8")
    entete = contenu.splitlines()[0].split(",")
    verifier("marche.csv : seulement les 7 colonnes prévues", entete == preparer_marche.COLONNES, entete)
    motifs_valeurs = {"code": r"\d{5}\.\d\d", "code_cnp": r"\d{5}", "salaire_median_qc": r"(\d+(\.\d+)?)?",
                      "unite_salaire": r"(horaire|annuel)?", "periode_salaire": r"(\d{4}(-\d{4})?)?",
                      "diagnostic_2028": r"(Déficit|Léger [Dd]éficit|Équilibre|Léger [Ss]urplus|Surplus|Non publié)?",
                      "emploi_estime_2023": r"\d*"}
    mauvaises = [(l["code"], c, l[c]) for l in marche for c, motif in motifs_valeurs.items() if not re.fullmatch(motif, l[c])]
    verifier("marche.csv : seulement des codes, des nombres et des valeurs fixes (aucun texte de l'étudiant)",
             not mauvaises, mauvaises[:3])
    script = (RACINE / "scripts" / "preparer_marche.py").read_text(encoding="utf-8")
    verifier("preparer_marche.py ne lit que les deux sources et professions.csv (rien de la session)",
             "session_state" not in script and "streamlit" not in script and "llm" not in script)
    sources = (RACINE / "Data" / "marche")
    verifier("les deux fichiers sources existent (jamais modifiés par le script : il les lit seulement)",
             (sources / "perspectives_emploi_quebec_2024_2028.csv").exists()
             and (sources / "salaires_guichet_emplois_2026.csv").exists()
             and script.count('open(chemin, encoding="utf-8-sig", newline="")') == 1 and '"w"' in script
             and script.count('"w"') == 1 and "SORTIE" in script.split('"w"')[0].splitlines()[-1])


if __name__ == "__main__":
    tests_sources()
    tests_absentes()
    tests_requetes()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
