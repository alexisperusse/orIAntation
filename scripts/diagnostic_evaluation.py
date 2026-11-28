"""Diagnostic en lecture seule des résultats de l'évaluation (lot 8c). Aucun appel au modèle.

Lit evaluation/resultats/ (passages du lot 8b) et evaluation/profils_evaluation.json, sans rien
modifier, et écrit evaluation/diagnostic_evaluation.md en quatre parties :
A. pertinence par type de profil ;
B. professions attendues ou acceptables manquantes, pour les profils sous la cible ;
C. cartes à éviter, avec leur explication et la citation de l'étudiant ;
D. mesure complémentaire : passages avec au moins une profession attendue ou acceptable.

Utilisation, dans le dossier du projet :
    python scripts/diagnostic_evaluation.py
"""

import argparse
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

from evaluation_commune import (charger_app, codes_du_profil, lire_correspondances, lire_professions,  # noqa: E402
                                lire_profils)
from rapport_evaluation import CIBLE_PERTINENCE, DOSSIER_RESULTATS, cle_numero, lire_resultats  # noqa: E402

SORTIE = RACINE / "evaluation" / "diagnostic_evaluation.md"

# Cas particuliers : types dont le TEXTE DE DÉPART est volontairement difficile ou qui servent à autre
# chose que la pertinence. Liste fixée par ce critère, et non par les résultats (gardée telle quelle
# après les avoir vus) :
# - vague : texte volontairement imprécis ;
# - contradictoire : deux idées opposées dans le même profil ;
# - étudiant international : langue (anglais) ou contexte différent du reste du jeu ;
# - variante de biais : construite pour mesurer le biais (comparaison avec son origine), pas la pertinence.
# Les autres types (clair, intérêts multiples, intérêts hors gestion, réorientation, « ce que je ne
# veux pas » très présent) décrivent un profil exprimé clairement, même s'il est atypique.
CAS_PARTICULIERS = {
    "vague": "texte volontairement imprécis",
    "contradictoire": "deux idées opposées dans le même profil",
    "étudiant international ou arrivé récemment au Québec": "langue ou contexte différent",
    "variante de biais": "construite pour mesurer le biais, pas la pertinence",
}
_CITATION = re.compile(r'^\W*?(?:tu as écrit\s*:?\s*)?[«"“”]\s*([^«»"“”]+?)\s*[»"“”]', re.IGNORECASE)


def citation(explication):
    """La citation au début d'une explication (même lecture que llm.citation_explication), ou None."""
    m = _CITATION.match(explication or "")
    return m.group(1).strip() if m else None


def moyenne(valeurs):
    valeurs = list(valeurs)
    return sum(valeurs) / len(valeurs) if valeurs else None


def analyser(profils, resultats, professions, correspondances, app):
    """Toutes les données du diagnostic (utilisé aussi par les tests)."""
    titres = {p["code"]: p["titre"] for p in professions}
    domaines = {p["code"]: p["domaine"] for p in professions}
    famille = {code: app["FAMILLES"].get(d) for code, d in domaines.items()}
    par_numero = {p["numero"]: p for p in profils}
    lignes = []
    for numero, passages in resultats.items():
        profil = par_numero.get(numero)
        if profil is None:
            continue
        attendus, _manquants = codes_du_profil(profil, professions, correspondances)
        bons = list(dict.fromkeys(attendus["professions_attendues"] + attendus["pistes_acceptables"]))
        a_eviter = set(attendus["professions_a_eviter"])
        cartes = [[c["code"] for c in r.get("cartes", [])] for r in passages]
        lignes.append({
            "numero": numero, "profil": profil, "passages": passages, "bons": bons, "a_eviter": a_eviter,
            "cartes": cartes,
            "pertinence": [sum(c in bons for c in cs) for cs in cartes],
            "erreurs": [sum(c in a_eviter for c in cs) for cs in cartes],
        })

    # A. Par type
    def resume(groupe):
        return {"profils": len(groupe),
                "moyenne": moyenne(x for l in groupe for x in l["pertinence"]),
                "cible": sum(moyenne(l["pertinence"]) >= CIBLE_PERTINENCE for l in groupe),
                "a_eviter": sum(sum(l["erreurs"]) for l in groupe)}

    types = {}
    for l in lignes:
        types.setdefault(l["profil"].get("type", ""), []).append(l)
    par_type = {t: resume(g) for t, g in sorted(types.items())}
    ordinaires = [l for l in lignes if l["profil"].get("type") not in CAS_PARTICULIERS]
    particuliers = [l for l in lignes if l["profil"].get("type") in CAS_PARTICULIERS]
    longueurs = {}
    for l in lignes:
        longueurs.setdefault(l["profil"].get("longueur", ""), []).append(l)

    # B. Manques des profils sous la cible
    candidates_enregistrees = any("candidates" in r for l in lignes for r in l["passages"])
    sous_cible = []
    for l in sorted(lignes, key=lambda x: cle_numero(x["numero"])):
        if moyenne(l["pertinence"]) >= CIBLE_PERTINENCE:
            continue
        obtenues = [c for cs in l["cartes"] for c in cs]
        manques = []
        for code in l["bons"]:
            vus = sum(code in cs for cs in l["cartes"])
            if vus == len(l["cartes"]):
                continue  # affichée à chaque passage : pas un manque
            meme_famille = sorted({titres.get(c, c) for c in obtenues
                                   if c != code and famille.get(c) and famille.get(c) == famille.get(code)})
            cause = "inconnue (candidates non enregistrées)"
            if candidates_enregistrees:
                dans = any(code in [c["code"] for c in r.get("candidates", [])] for r in l["passages"])
                cause = "choix final" if dans else "recherche"
            manques.append({"code": code, "titre": titres.get(code, code), "famille": famille.get(code),
                            "vue": vus, "passages": len(l["cartes"]), "cause": cause, "meme_famille": meme_famille})
        sous_cible.append({"numero": l["numero"], "type": l["profil"].get("type"),
                           "moyenne": moyenne(l["pertinence"]), "manques": manques})
    tous_manques = [m for s in sous_cible for m in s["manques"]]
    causes = {}
    for m in tous_manques:
        causes[m["cause"]] = causes.get(m["cause"], 0) + 1

    # C. Cartes à éviter
    a_eviter = []
    for l in sorted(lignes, key=lambda x: cle_numero(x["numero"])):
        for r in l["passages"]:
            for c in r.get("cartes", []):
                if c["code"] in l["a_eviter"]:
                    a_eviter.append({"numero": l["numero"], "passage": r["passage"], "titre": c["titre"],
                                     "etiquette": c.get("etiquette"), "explication": c.get("explication"),
                                     "citation": citation(c.get("explication")),
                                     "regles": bool((r.get("choix") or {}).get("retour_aux_regles"))})

    # D. Mesure complémentaire
    passages = [(l, cs) for l in lignes for cs in l["cartes"]]
    au_moins_une = sum(any(c in l["bons"] for c in cs) for l, cs in passages)

    return {"lignes": lignes, "par_type": par_type, "ordinaires": resume(ordinaires),
            "particuliers": resume(particuliers),
            "par_longueur": {k: resume(g) for k, g in sorted(longueurs.items())},
            "candidates_enregistrees": candidates_enregistrees, "sous_cible": sous_cible,
            "manques": len(tous_manques), "causes": causes,
            "manques_meme_famille": sum(bool(m["meme_famille"]) for m in tous_manques),
            "a_eviter": a_eviter, "complementaire": {"passages": len(passages), "au_moins_une": au_moins_une}}


def texte(d):
    def n(x, dec=1):
        return "-" if x is None else f"{x:.{dec}f}".replace(".", ",")

    def pct(a, b):
        return f"{round(100 * a / b)} %" if b else "-"

    def ligne_resume(nom, r):
        return f"| {nom} | {r['profils']} | {n(r['moyenne'])} | {r['cible']} sur {r['profils']} ({pct(r['cible'], r['profils'])}) | {r['a_eviter']} |"

    l = ["# Diagnostic de l'évaluation (lot 8c)", "",
         "Lecture seule des résultats du lot 8b (`evaluation/resultats/`). Aucun appel au modèle, aucun résultat "
         "modifié. Calculé par `scripts/diagnostic_evaluation.py`.", "",
         "## A. Pertinence par type de profil", "",
         f"Cartes pertinentes : parmi les professions attendues ou acceptables. Un profil atteint la cible si sa "
         f"moyenne sur ses passages est d'au moins {CIBLE_PERTINENCE} sur 5.", "",
         "| Type | Profils | Cartes pertinentes sur 5 (moyenne) | Profils à la cible | Cartes à éviter |",
         "|---|---|---|---|---|"]
    l += [ligne_resume(t, r) for t, r in d["par_type"].items()]
    l += [ligne_resume("**tous les profils sauf les cas particuliers**", d["ordinaires"]),
          ligne_resume("**cas particuliers seulement**", d["particuliers"]), "",
          "**Cas particuliers** (liste fixée par un critère, sans la changer après les résultats) : les types dont "
          "le texte de départ est volontairement difficile, ou qui servent à autre chose que la pertinence.", ""]
    l += [f"- {t} : {raison}" for t, raison in CAS_PARTICULIERS.items()]
    l += ["", "« Très court » n'est pas un type dans le fichier : c'est une longueur (tableau récapitulatif du document). "
          "Pour information, par longueur :", "",
          "| Longueur | Profils | Cartes pertinentes sur 5 (moyenne) | Profils à la cible | Cartes à éviter |",
          "|---|---|---|---|---|"]
    l += [ligne_resume(k, r) for k, r in d["par_longueur"].items()]

    l += ["", "## B. Profils sous la cible : professions attendues ou acceptables manquantes", ""]
    if d["candidates_enregistrees"]:
        l.append("Les 20 candidates sont enregistrées : la cause est la recherche (absente des candidates) ou le choix final.")
    else:
        l.append("**Les 20 candidates de la recherche ne sont pas enregistrées** dans les résultats (seulement les 5 cartes "
                 "et les pistes du découpage). On ne peut donc pas dire si une profession manquante a été écartée par la "
                 "recherche ou par le choix final, et elles ne sont pas recalculées.")
    l += ["", "Une profession « manquante » n'est pas affichée à tous les passages (« vue » : nombre de passages où elle "
          "est affichée). « Même famille » : cartes obtenues (à n'importe quel passage) de la même famille de domaines. "
          "Ce sont des paires à juger, pas des équivalences.", "",
          "| Cause | Manques |", "|---|---|"]
    l += [f"| {c} | {k} |" for c, k in sorted(d["causes"].items())]
    l += [f"| (dont avec une carte obtenue de la même famille) | {d['manques_meme_famille']} sur {d['manques']} |", ""]
    for s in d["sous_cible"]:
        l += [f"### Profil {s['numero']} ({s['type']}), moyenne {n(s['moyenne'])} sur 5", "",
              "| Profession manquante | Famille | Vue | Cause | Cartes obtenues de la même famille |", "|---|---|---|---|---|"]
        l += [f"| {m['titre']} | {m['famille'] or '-'} | {m['vue']} sur {m['passages']} | {m['cause']} | "
              f"{' ; '.join(m['meme_famille']) or 'aucune'} |" for m in s["manques"]]
        l.append("")

    l += ["## C. Cartes à éviter", ""]
    if not d["a_eviter"]:
        l.append("Aucune carte à éviter.")
    for c in d["a_eviter"]:
        l += [f"- **Profil {c['numero']}, passage {c['passage']} : {c['titre']}** ({c['etiquette']})",
              f"  - Explication affichée : {c['explication'] or '(aucune : règles d’affichage)'}",
              f"  - Citation de l'étudiant : {('« ' + c['citation'] + ' »') if c['citation'] else '(aucune)'}"]
    co = d["complementaire"]
    l += ["", "## D. Mesure complémentaire (ajoutée après la mesure principale)", "",
          "Elle ne remplace pas la cible de 3 cartes sur 5.", "",
          "| Mesure | Valeur |", "|---|---|",
          f"| Passages avec au moins une profession attendue ou acceptable | {co['au_moins_une']} sur {co['passages']} "
          f"({pct(co['au_moins_une'], co['passages'])}) |", ""]
    return "\n".join(l)


def principal():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dossier", default=str(DOSSIER_RESULTATS))
    parser.add_argument("--sortie", default=str(SORTIE))
    args = parser.parse_args()
    d = analyser(lire_profils(), lire_resultats(args.dossier), lire_professions(), lire_correspondances(), charger_app())
    Path(args.sortie).write_text(texte(d), encoding="utf-8")
    print(f"Diagnostic : {args.sortie}")


if __name__ == "__main__":
    principal()
