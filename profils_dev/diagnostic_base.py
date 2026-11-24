"""Diagnostic de la base de professions, SANS appel réseau et sans rien modifier.

1. Professions « centrales » (hubs) : similarité moyenne de chaque profession avec
   les 117 autres, à partir des vecteurs déjà calculés (data_prototype/vecteurs.npy).
2. Couverture : professions par domaine et par famille, liste du domaine
   Affaires internationales, présence d'Interprète et de Directeur d'édition.
3. Recherche de mots dans les fichiers SIPeC complets de Data/ (lecture seule),
   pour trouver les professions absentes de nos 118.

Utilisation, dans le dossier du projet :
    python profils_dev/diagnostic_base.py
Écrit profils_dev/diagnostic_base.md.
"""

import collections
import csv
import json
import re
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.path.insert(0, str(RACINE / "scripts"))

from tester_decoupage import charger_choix_de_app  # noqa: E402  (lit app.py sans lancer Streamlit)

FAMILLES = charger_choix_de_app()["FAMILLES"]
SURVEILLEES = ["20012.00", "00014.00", "41401.00"]
MOTS = ["durable", "environnement", "ESG", "climat", "langue", "traduction", "interprète",
        "tourisme", "arts", "spectacle", "théâtre", "culturel"]
# Une racine par mot, pour trouver aussi les pluriels et les dérivés (environnemental, culturelle…).
MOTIFS = {
    "durable": r"\bdurables?\b", "environnement": r"\benvironnement", "ESG": r"\bESG\b",
    "climat": r"\bclimat", "langue": r"\blangues?\b", "traduction": r"\btraduct",
    "interprète": r"\binterpr[èé]t", "tourisme": r"\btouris", "arts": r"\barts\b",
    "spectacle": r"\bspectacles?\b", "théâtre": r"\bth[ée][âa]tr", "culturel": r"\bculturel",
}


def lire_csv(chemin):
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))


def principal():
    professions = list(csv.DictReader(open(RACINE / "data_prototype/professions.csv", encoding="utf-8")))
    codes_index = json.loads((RACINE / "data_prototype/codes_index.json").read_text(encoding="utf-8"))
    assert codes_index == [p["code"] for p in professions], "L'index ne correspond pas à professions.csv"
    par_code = {p["code"]: p for p in professions}
    l = ["# Diagnostic de la base de professions", "",
         "> Généré par `profils_dev/diagnostic_base.py`, sans appel réseau. Les fichiers de `Data/` sont lus seulement.", ""]

    # 1. Hubs
    V = np.load(RACINE / "data_prototype/vecteurs.npy")
    S = V @ V.T
    n = len(professions)
    moyenne = (S.sum(axis=1) - np.diag(S)) / (n - 1)
    ordre = np.argsort(-moyenne)
    rang = {professions[i]["code"]: r for r, i in enumerate(ordre, 1)}
    l += ["## 1. Professions les plus « centrales »", "",
          f"Similarité cosinus moyenne avec les {n - 1} autres professions. Plus elle est haute, plus la profession "
          "ressemble à tout le monde, et plus elle risque de remonter pour n'importe quel profil.", "",
          "| Rang | Profession | Code | Domaine | Similarité moyenne |", "|---|---|---|---|---|"]
    for r, i in enumerate(ordre[:10], 1):
        p = professions[i]
        l.append(f"| {r} | {p['titre']} | {p['code']} | {p['domaine']} | {moyenne[i]:.3f} |")
    l += ["", "**Professions surveillées :**", ""]
    for code in SURVEILLEES:
        i = codes_index.index(code)
        l.append(f"- {par_code[code]['titre']} ({code}) : rang **{rang[code]}** sur {n}, similarité moyenne {moyenne[i]:.3f}")
    l += ["", f"Médiane de la base : {np.median(moyenne):.3f} ; minimum : {moyenne.min():.3f} "
          f"({professions[int(ordre[-1])]['titre']}).", ""]

    # 2. Couverture
    domaines = collections.Counter(p["domaine"] for p in professions)
    familles = collections.Counter(FAMILLES.get(p["domaine"], "?") for p in professions)
    l += ["## 2. Couverture de la base", "", "**Par domaine :**", "", "| Domaine | Famille | Professions |", "|---|---|---|"]
    for d, c in domaines.most_common():
        l.append(f"| {d} | {FAMILLES.get(d, '?')} | {c} |")
    l += ["", "**Par famille :**", "", "| Famille | Professions |", "|---|---|"]
    l += [f"| {f} | {c} |" for f, c in familles.most_common()]
    l += ["", "**Domaine Affaires internationales (liste complète) :**", ""]
    l += [f"- {p['titre']} ({p['code']})" for p in professions if p["domaine"] == "Affaires internationales"]
    l += ["", "**Présence vérifiée :**", ""]
    for code in ["51114.03", "51114.01", "50011.00"]:
        p = par_code.get(code)
        l.append(f"- {code} : " + (f"{p['titre']}, domaine {p['domaine']}" if p else "**absente**"))
    l.append("")

    # 3. Mots dans les fichiers SIPeC complets
    enonces = {ligne[0]: ligne[1] for ligne in lire_csv(RACINE / "Data/enonce-principal_sipec_2022_v1.0.csv")[1:]}
    appellations = collections.defaultdict(list)
    for ligne in lire_csv(RACINE / "Data/exemples-dappellation-demploi_sipec_2022_v1.0.csv")[1:]:
        appellations[ligne[0]].append(ligne[3])
    trouves = {}
    for code, enonce in enonces.items():
        textes = [enonce] + appellations.get(code, [])
        mots = {}
        for mot, motif in MOTIFS.items():
            exemples = [t for t in textes if re.search(motif, t, flags=0 if mot == "ESG" else re.IGNORECASE)]
            if exemples:
                mots[mot] = exemples
        if mots:
            trouves[code] = mots
    absents = {c: m for c, m in trouves.items() if c not in par_code}
    l += ["## 3. Mots cherchés dans les fichiers SIPeC complets", "",
          f"Fichiers lus : {len(enonces)} profils SIPeC. Mots : {', '.join(MOTS)}.", "",
          f"Profils SIPeC où au moins un mot apparaît (énoncé ou appellation) : **{len(trouves)}**, "
          f"dont **{len(absents)} absents** de nos {n} professions.", "",
          "**Nombre de profils par mot (absents de nos 118 / total) :**", "", "| Mot | Absents | Total |", "|---|---|---|"]
    for mot in MOTS:
        total = sum(mot in m for m in trouves.values())
        abs_ = sum(mot in m for m in absents.values())
        l.append(f"| {mot} | {abs_} | {total} |")
    l += ["", "**Profils SIPeC absents de nos 118 (énoncé raccourci, et jusqu'à 3 appellations qui contiennent un mot) :**", "",
          "| Code | Mots | Énoncé | Appellations |", "|---|---|---|---|"]
    for code in sorted(absents):
        mots = absents[code]
        exemples = sorted({t for ex in mots.values() for t in ex if t != enonces[code]})[:3]
        enonce = enonces[code].strip()
        enonce = enonce[:160] + ("…" if len(enonce) > 160 else "")
        l.append(f"| {code} | {', '.join(mots)} | {enonce} | {' ; '.join(exemples)} |")
    l.append("")

    (ICI / "diagnostic_base.md").write_text("\n".join(l), encoding="utf-8")
    print("Rapport : profils_dev/diagnostic_base.md")
    print("\n".join(l[: l.index("## 2. Couverture de la base")]))


if __name__ == "__main__":
    principal()
