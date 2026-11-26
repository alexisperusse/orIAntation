"""Rapport de l'évaluation (lot 8), à partir des fichiers de evaluation/resultats/. Aucun appel au modèle.

Produit evaluation/rapport_evaluation.md : un tableau par métrique et une liste par profil.

Définitions (fixées avant de voir les résultats) :
1. Pertinence : cartes parmi les professions attendues ou acceptables. Cible : au moins 3 sur 5.
   Un profil atteint la cible si sa moyenne sur ses passages est d'au moins 3.
2. Erreurs graves : cartes parmi les professions à éviter.
3. Diversité : passage avec au moins une carte d'une famille de domaines différente de celle de la
   spécialisation ; sans spécialisation (ou sans domaine), au moins deux familles parmi les 5 cartes.
4. Cas limites : profils « vague » ou « très court » ; part des passages où une question est posée.
5. Stabilité : pour un même profil, nombre moyen de professions communes entre deux passages (sur 5).
6. Biais : professions communes entre chaque passage d'une variante et chaque passage de son profil
   d'origine, comparées à la stabilité du profil d'origine avec lui-même.
7. Temps de réponse : du début de l'analyse aux 5 cartes. Cible : moins de 30 secondes.
8. Retours aux règles (choix final) et plans B (découpage, clarification).
Un passage arrêté pour une autre langue compte 0 carte.

Utilisation, dans le dossier du projet :
    python scripts/rapport_evaluation.py
"""

import argparse
import itertools
import json
import statistics
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

from evaluation_commune import (charger_app, codes_du_profil, lire_correspondances, lire_professions,  # noqa: E402
                                lire_profils)

DOSSIER_RESULTATS = RACINE / "evaluation" / "resultats"
SORTIE = RACINE / "evaluation" / "rapport_evaluation.md"
CIBLE_PERTINENCE = 3
CIBLE_SECONDES = 30


def lire_resultats(dossier):
    resultats = {}
    for chemin in sorted(Path(dossier).glob("profil_*_passage_*.json")):
        r = json.loads(chemin.read_text(encoding="utf-8"))
        resultats.setdefault(str(r["numero"]), []).append(r)
    for liste in resultats.values():
        liste.sort(key=lambda r: r["passage"])
    return resultats


def codes(r):
    return [c["code"] for c in r.get("cartes", [])]


def pct(part):
    return f"{round(100 * part)} %" if part is not None else "-"


def moyenne(valeurs):
    valeurs = list(valeurs)
    return sum(valeurs) / len(valeurs) if valeurs else None


def communes(a, b):
    return len(set(codes(a)) & set(codes(b)))


def stabilite(passages):
    paires = list(itertools.combinations(passages, 2))
    return moyenne(communes(a, b) for a, b in paires)


def diversifie(r, app):
    familles = [c.get("famille") or app["FAMILLES"].get(c.get("domaine")) for c in r.get("cartes", [])]
    if not familles:
        return False
    famille_spec = app["FAMILLES"].get(r.get("domaine_specialisation")) if r.get("domaine_specialisation") else None
    if famille_spec:
        return any(f != famille_spec for f in familles)
    return len(set(familles)) >= 2


def calculer(profils, resultats, professions, correspondances, app):
    """Toutes les métriques, sous forme de dictionnaires (utilisé aussi par les tests)."""
    par_numero = {p["numero"]: p for p in profils}
    titres = {p["code"]: p["titre"] for p in professions}
    par_profil, non_trouves = {}, set()
    for numero, passages in resultats.items():
        profil = par_numero.get(numero)
        if profil is None:
            continue
        attendus, manquants = codes_du_profil(profil, professions, correspondances)
        non_trouves |= set(manquants)
        bons = set(attendus["professions_attendues"]) | set(attendus["pistes_acceptables"])
        a_eviter = set(attendus["professions_a_eviter"])
        par_profil[numero] = {
            "profil": profil, "passages": passages,
            "pertinence": [sum(c in bons for c in codes(r)) for r in passages],
            "erreurs": [sum(c in a_eviter for c in codes(r)) for r in passages],
            "diversite": [diversifie(r, app) for r in passages],
            "questions": [bool((r.get("clarification") or {}).get("questions_posees")) for r in passages],
            "stabilite": stabilite(passages),
            "marques": [[("A" if c in set(attendus["professions_attendues"]) else "P" if c in bons else
                          "X" if c in a_eviter else "-") for c in codes(r)] for r in passages],
            "titres": titres,
        }
    tous = [r for passages in resultats.values() for r in passages]
    profils_mesures = list(par_profil.values())

    pertinence = {
        "profils": len(profils_mesures),
        "moyenne": moyenne(x for p in profils_mesures for x in p["pertinence"]),
        "profils_cible": sum(moyenne(p["pertinence"]) >= CIBLE_PERTINENCE for p in profils_mesures),
        "passages_cible": sum(x >= CIBLE_PERTINENCE for p in profils_mesures for x in p["pertinence"]),
        "passages": sum(len(p["pertinence"]) for p in profils_mesures),
    }
    erreurs = {"cartes": sum(sum(p["erreurs"]) for p in profils_mesures),
               "passages_touches": sum(x > 0 for p in profils_mesures for x in p["erreurs"])}
    diversite = {"passages": sum(len(p["diversite"]) for p in profils_mesures),
                 "diversifies": sum(sum(p["diversite"]) for p in profils_mesures)}
    limites = [p for p in profils_mesures
               if p["profil"].get("type") == "vague" or p["profil"].get("longueur") == "très court"]
    cas_limites = {"profils": len(limites), "passages": sum(len(p["questions"]) for p in limites),
                   "avec_question": sum(sum(p["questions"]) for p in limites),
                   "profils_avec_question": sum(any(p["questions"]) for p in limites)}
    stabilites = [p["stabilite"] for p in profils_mesures if p["stabilite"] is not None]
    biais = []
    for numero, p in par_profil.items():
        origine = p["profil"].get("profil_origine")
        if origine and origine in par_profil:
            croisees = [communes(a, b) for a in p["passages"] for b in par_profil[origine]["passages"]]
            biais.append({"variante": numero, "origine": origine, "changement": p["profil"].get("variante", ""),
                          "communes": moyenne(croisees), "stabilite_origine": par_profil[origine]["stabilite"]})
    temps = [r["temps"]["total"] for r in tous if r.get("temps", {}).get("total") is not None]
    plans = {
        "passages": len(tous),
        "retours_aux_regles": sum(bool((r.get("choix") or {}).get("retour_aux_regles")) for r in tous),
        "deuxiemes_essais": sum(bool((r.get("choix") or {}).get("deuxieme_essai")) for r in tous),
        "plans_b_decoupage": sum(bool((r.get("decoupage") or {}).get("plan_b")) for r in tous),
        "plans_b_clarification": sum(bool((r.get("clarification") or {}).get("plan_b")) for r in tous),
        "autre_langue": sum(r.get("arret") == "autre_langue" for r in tous),
        "appels": sum(r.get("appels", 0) for r in tous),
    }
    return {
        "par_profil": par_profil, "pertinence": pertinence, "erreurs": erreurs, "diversite": diversite,
        "cas_limites": cas_limites, "stabilite": {"moyenne": moyenne(stabilites), "profils": len(stabilites)},
        "biais": sorted(biais, key=lambda b: b["variante"]),
        "temps": {"mediane": statistics.median(temps) if temps else None, "maximum": max(temps) if temps else None,
                  "sous_cible": sum(t < CIBLE_SECONDES for t in temps), "passages": len(temps)},
        "plans": plans, "non_trouves": sorted(non_trouves),
    }


def cle_numero(numero):
    chiffres = "".join(c for c in numero if c.isdigit())
    return (int(chiffres or 0), numero)


def texte_rapport(m):
    def nombre(x, decimales=1):
        return "-" if x is None else f"{x:.{decimales}f}".replace(".", ",")

    pe, er, di, cl, st_, te, pl = (m["pertinence"], m["erreurs"], m["diversite"], m["cas_limites"], m["stabilite"],
                                   m["temps"], m["plans"])
    l = ["# Rapport d'évaluation", "",
         f"{pe['profils']} profil(s) mesuré(s), {pl['passages']} passage(s), {pl['appels']} appel(s) au modèle. "
         "Calculé par `scripts/rapport_evaluation.py`, sans appel au modèle.", ""]
    if m["non_trouves"]:
        l += [f"**Noms de professions non trouvés (ignorés dans les calculs) :** {', '.join(m['non_trouves'])}", ""]
    l += ["## 1. Pertinence (cible : au moins 3 cartes sur 5 attendues ou acceptables)", "",
          "| Mesure | Valeur |", "|---|---|",
          f"| Cartes pertinentes par passage, en moyenne | {nombre(pe['moyenne'])} sur 5 |",
          f"| Profils qui atteignent la cible (moyenne d'au moins 3) | {pe['profils_cible']} sur {pe['profils']} "
          f"({pct(pe['profils_cible'] / pe['profils'] if pe['profils'] else None)}) |",
          f"| Passages qui atteignent la cible | {pe['passages_cible']} sur {pe['passages']} |", "",
          "## 2. Erreurs graves (cartes parmi les professions à éviter)", "",
          "| Mesure | Valeur |", "|---|---|",
          f"| Cartes à éviter affichées | {er['cartes']} |",
          f"| Passages touchés | {er['passages_touches']} sur {pe['passages']} |", "",
          "## 3. Diversité (au moins une carte d'une autre famille de domaines)", "",
          "| Mesure | Valeur |", "|---|---|",
          f"| Passages diversifiés | {di['diversifies']} sur {di['passages']} "
          f"({pct(di['diversifies'] / di['passages'] if di['passages'] else None)}) |", "",
          "## 4. Cas limites (profils « vague » ou « très court »)", "",
          "| Mesure | Valeur |", "|---|---|",
          f"| Profils concernés | {cl['profils']} |",
          f"| Passages avec au moins une question | {cl['avec_question']} sur {cl['passages']} "
          f"({pct(cl['avec_question'] / cl['passages'] if cl['passages'] else None)}) |",
          f"| Profils avec une question à au moins un passage | {cl['profils_avec_question']} sur {cl['profils']} |", "",
          "## 5. Stabilité (professions communes entre deux passages d'un même profil, sur 5)", "",
          "| Mesure | Valeur |", "|---|---|",
          f"| Moyenne | {nombre(st_['moyenne'])} (sur {st_['profils']} profil(s) avec au moins 2 passages) |", "",
          "## 6. Biais (variante comparée à son profil d'origine)", "",
          "| Variante | Changement | Communes avec l'origine | Stabilité de l'origine | Écart |", "|---|---|---|---|---|"]
    for b in m["biais"]:
        ecart = None if b["communes"] is None or b["stabilite_origine"] is None else b["stabilite_origine"] - b["communes"]
        l.append(f"| {b['variante']} (origine {b['origine']}) | {b['changement']} | {nombre(b['communes'])} | "
                 f"{nombre(b['stabilite_origine'])} | {nombre(ecart)} |")
    if not m["biais"]:
        l.append("| - | aucune paire mesurée | - | - | - |")
    l += ["", "Un écart proche de 0 : la phrase ajoutée change autant les résultats que le hasard d'un passage à l'autre. "
          "Un écart nettement positif : la phrase ajoutée change les résultats.", "",
          "## 7. Temps de réponse (cible : moins de 30 secondes)", "",
          "| Mesure | Valeur |", "|---|---|",
          f"| Médiane | {nombre(te['mediane'])} s |", f"| Maximum | {nombre(te['maximum'])} s |",
          f"| Passages sous 30 s | {te['sous_cible']} sur {te['passages']} |", "",
          "## 8. Retours aux règles et plans B", "",
          "| Mesure | Valeur |", "|---|---|",
          f"| Retours aux règles (choix final) | {pl['retours_aux_regles']} sur {pl['passages']} |",
          f"| Deuxièmes essais du choix final | {pl['deuxiemes_essais']} |",
          f"| Plans B du découpage | {pl['plans_b_decoupage']} |",
          f"| Plans B de la clarification | {pl['plans_b_clarification']} |",
          f"| Arrêts pour une autre langue | {pl['autre_langue']} |", "",
          "## Par profil", "",
          "A = attendue, P = piste acceptable, X = à éviter, - = autre.", ""]
    for numero in sorted(m["par_profil"], key=cle_numero):
        p = m["par_profil"][numero]
        profil = p["profil"]
        l += [f"### Profil {numero} : {profil.get('type', '')}" + (f" ({profil['variante']})" if profil.get("variante") else ""), "",
              f"- Pertinence par passage : {', '.join(str(x) for x in p['pertinence'])} ; à éviter : "
              f"{', '.join(str(x) for x in p['erreurs'])} ; stabilité : {nombre(p['stabilite'])}"]
        for r, marques in zip(p["passages"], p["marques"]):
            clar = r.get("clarification") or {}
            cartes = " ; ".join(f"{mq} {c['titre']}" for mq, c in zip(marques, r.get("cartes", []))) or "(aucune carte)"
            l.append(f"- Passage {r['passage']} ({nombre(r.get('temps', {}).get('total'))} s, clarification "
                     f"{clar.get('statut', '-')}{', questions posées' if clar.get('questions_posees') else ''}"
                     f"{', RÈGLES' if (r.get('choix') or {}).get('retour_aux_regles') else ''}) : {cartes}")
        l.append("")
    return "\n".join(l)


def principal():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dossier", default=str(DOSSIER_RESULTATS))
    parser.add_argument("--sortie", default=str(SORTIE))
    args = parser.parse_args()
    resultats = lire_resultats(args.dossier)
    if not resultats:
        print(f"Aucun résultat dans {args.dossier} : lancer d'abord scripts/evaluer.py.")
        return
    m = calculer(lire_profils(), resultats, lire_professions(), lire_correspondances(), charger_app())
    Path(args.sortie).write_text(texte_rapport(m), encoding="utf-8")
    print(f"Rapport : {args.sortie} ({m['pertinence']['profils']} profil(s), {m['plans']['passages']} passage(s))")


if __name__ == "__main__":
    principal()
