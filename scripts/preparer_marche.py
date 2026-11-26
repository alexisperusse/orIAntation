"""Crée data_prototype/marche.csv : une ligne par profession de data_prototype/professions.csv, avec
les données de marché du Québec. Lot 6 (F5).

Sources, dans Data/marche/ (jamais modifiées, lues seulement) :
- perspectives_emploi_quebec_2024_2028.csv (Emploi Québec, Données Québec, licence CC BY 4.0) :
  lignes « Ensemble du Québec », diagnostic 2028 et emploi estimé en 2023 ;
- salaires_guichet_emplois_2026.csv (EDSC, Guichet Emplois) : ligne du Québec entier
  (prov = QC, ER_Code_Code_RE = ER24), salaire médian, période de référence, indicateur annuel.

Correspondance : les 5 premiers chiffres du code SIPeC de professions.csv sont le code CNP 2021
(Code_CNP_2021 ; NOC_CNP sans le préfixe « NOC_ »).

Aucune valeur n'est inventée ni complétée :
- salaire absent pour le Québec -> case vide, même si le Canada en a un (jamais mélangés) ;
- les valeurs sont recopiées telles quelles (seuls les espaces autour sont retirés).

Utilisation, dans le dossier du projet :
    python scripts/preparer_marche.py
"""

import csv
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PERSPECTIVES = RACINE / "Data" / "marche" / "perspectives_emploi_quebec_2024_2028.csv"
SALAIRES = RACINE / "Data" / "marche" / "salaires_guichet_emplois_2026.csv"
PROFESSIONS = RACINE / "data_prototype" / "professions.csv"
SORTIE = RACINE / "data_prototype" / "marche.csv"

REGION_QUEBEC = "Ensemble du Québec"
PROVINCE_QUEBEC, REGION_ECONOMIQUE_QUEBEC = "QC", "ER24"
VALEURS_ABSENTES = {"", "NA", "N/A"}
COLONNES = ["code", "code_cnp", "salaire_median_qc", "unite_salaire", "periode_salaire",
            "diagnostic_2028", "emploi_estime_2023"]


def lire(chemin):
    # utf-8-sig : les deux fichiers commencent par une marque d'ordre des octets (BOM).
    with open(chemin, encoding="utf-8-sig", newline="") as fichier:
        return list(csv.DictReader(fichier))


def valeur(texte):
    texte = (texte or "").strip()
    return "" if texte in VALEURS_ABSENTES else texte


def code_cnp(code_sipec):
    return code_sipec.strip()[:5]


def preparer():
    perspectives = {ligne["Code_CNP_2021"].strip(): ligne for ligne in lire(PERSPECTIVES)
                    if ligne["Nom_Region"].strip() == REGION_QUEBEC}
    salaires = {ligne["NOC_CNP"].strip().removeprefix("NOC_"): ligne for ligne in lire(SALAIRES)
                if ligne["prov"].strip() == PROVINCE_QUEBEC
                and ligne["ER_Code_Code_RE"].strip() == REGION_ECONOMIQUE_QUEBEC}
    lignes = []
    for profession in lire(PROFESSIONS):
        cnp = code_cnp(profession["code"])
        salaire = salaires.get(cnp, {})
        perspective = perspectives.get(cnp, {})
        median = valeur(salaire.get("Median_Wage_Salaire_Median"))
        unite = ""
        if median:  # l'unité et la période n'ont de sens que si le salaire existe
            unite = "annuel" if valeur(salaire.get("Annual_Wage_Flag_Salaire_annuel")) == "1" else "horaire"
        lignes.append({
            "code": profession["code"],
            "code_cnp": cnp,
            "salaire_median_qc": median,
            "unite_salaire": unite,
            "periode_salaire": valeur(salaire.get("Reference_Period")) if median else "",
            "diagnostic_2028": valeur(perspective.get("Diagnostic_2028")),
            "emploi_estime_2023": valeur(perspective.get("emploi_estime_2023")),
        })
    with open(SORTIE, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=COLONNES)
        ecrivain.writeheader()
        ecrivain.writerows(lignes)
    return lignes


if __name__ == "__main__":
    lignes = preparer()
    print(f"{len(lignes)} professions écrites dans {SORTIE.relative_to(RACINE)}")
    print(f"  avec salaire médian au Québec : {sum(bool(l['salaire_median_qc']) for l in lignes)}")
    print(f"  avec diagnostic publié : {sum(bool(l['diagnostic_2028']) and l['diagnostic_2028'] != 'Non publié' for l in lignes)}")
    taille = SALAIRES.stat().st_size / 1_000_000
    print(f"  taille de {SALAIRES.name} : {taille:.1f} Mo" + (" (plus de 50 Mo : à mettre dans .gitignore)" if taille > 50 else ""))
