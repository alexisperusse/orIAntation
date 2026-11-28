"""Rapport de la pertinence jugée (lot 8e). Aucun appel au modèle.

Lit les résultats (evaluation/resultats/), les jugements de Claude (evaluation/jugements/) et, s'il
est rempli, le jugement humain (evaluation/jugement_humain.xlsx). Produit evaluation/rapport_jugement.md.

Définitions (grille evaluation/grille_jugement.md, fixée avant tout jugement) :
- les parts de cartes sont calculées sur les cartes affichées (une paire vue à 3 passages compte 3 fois) ;
- cible par passage : au moins 3 cartes sur 5 pertinentes ou acceptables ;
- cible par profil : moyenne des passages d'au moins 3 (même règle que l'ancienne mesure) ;
- fidélité : part des « oui » parmi les cartes qui ont une explication ;
- accord humain et Claude : accord exact et kappa de Cohen non pondéré, sur les trois notes.
Une carte sans jugement est signalée et exclue des calculs.

Utilisation, dans le dossier du projet :
    python scripts/rapport_jugement.py
"""

import json
import sys
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

import preparer_jugement_humain as humain  # noqa: E402
from evaluation_commune import codes_du_profil, lire_correspondances  # noqa: E402
from juger_cartes import (DOSSIER_JUGEMENTS, DOSSIER_RESULTATS, MODELE_JUGE, NOTES_PERTINENCE, PROFESSIONS,  # noqa: E402
                          PROFILS, cle_fidelite, cle_pertinence, lire_compteur, lire_jsonl, lire_professions,
                          lire_profils, lire_resultats)

SORTIE = RACINE / "evaluation" / "rapport_jugement.md"
CSV_HUMAIN = RACINE / "evaluation" / "jugement_humain_complete.csv"
CIBLE = 3
BONNES = ("pertinente", "acceptable")


def kappa(paires, categories=NOTES_PERTINENCE):
    """Kappa de Cohen non pondéré. None si l'accord dû au hasard vaut 1 (une seule note partout)."""
    n = len(paires)
    if not n:
        return None
    po = sum(a == b for a, b in paires) / n
    ca, cb = Counter(a for a, _ in paires), Counter(b for _, b in paires)
    pe = sum(ca[c] * cb[c] for c in categories) / n ** 2
    return None if pe == 1 else (po - pe) / (1 - pe)


def resume(groupe):
    """groupe : liste de profils, chacun {"passages": [{"notes": [...], "fidelite": [...]}]}."""
    notes = [n for p in groupe for r in p["passages"] for n in r["notes"] if n]
    passages = [sum(n in BONNES for n in r["notes"]) for p in groupe for r in p["passages"]]
    fid = [f for p in groupe for r in p["passages"] for f in r["fidelite"] if f]
    return {
        "profils": len(groupe), "cartes": len(notes),
        "pertinentes": sum(n == "pertinente" for n in notes),
        "bonnes": sum(n in BONNES for n in notes),
        "non_pertinentes": sum(n == "non pertinente" for n in notes),
        "passages": len(passages), "passages_cible": sum(x >= CIBLE for x in passages),
        "passages_une": sum(x >= 1 for x in passages),
        "profils_cible": sum(
            sum(sum(n in BONNES for n in r["notes"]) for r in p["passages"]) / len(p["passages"]) >= CIBLE
            for p in groupe if p["passages"]),
        "moyenne": sum(passages) / len(passages) if passages else None,
        "explications": len(fid), "fideles": sum(f == "oui" for f in fid),
    }


def ancienne_mesure(par_profil, professions_liste, correspondances):
    """Accord exact avec l'annotateur (lot 8b), recalculé ici sans rien changer à la règle."""
    profils_cible = passages_cible = passages_une = cartes = bonnes = 0
    for p in par_profil.values():
        attendus, _ = codes_du_profil(p["profil"], professions_liste, correspondances)
        ok = set(attendus["professions_attendues"]) | set(attendus["pistes_acceptables"])
        comptes = [sum(c in ok for c in r["codes"]) for r in p["passages"]]
        profils_cible += sum(comptes) / len(comptes) >= CIBLE
        passages_cible += sum(x >= CIBLE for x in comptes)
        passages_une += sum(x >= 1 for x in comptes)
        cartes += sum(len(r["codes"]) for r in p["passages"])
        bonnes += sum(comptes)
    return {"profils": len(par_profil), "profils_cible": profils_cible, "passages_cible": passages_cible,
            "passages_une": passages_une, "passages": sum(len(p["passages"]) for p in par_profil.values()),
            "cartes": cartes, "bonnes": bonnes}


def accord_humain(chemin, pertinence):
    if not Path(chemin).exists():
        return None
    notes = humain.lire_notes(chemin)
    valides = {k: v for k, v in notes.items() if v in NOTES_PERTINENCE}
    if not valides:
        return None
    paires = [(v, pertinence[cle_pertinence(*k)]["note"]) for k, v in valides.items()
              if cle_pertinence(*k) in pertinence]
    commentaires = humain.lire_commentaires(chemin)
    desaccords = [{"numero": k[0], "code": k[1], "humain": v, "claude": pertinence[cle_pertinence(*k)]["note"],
                   "raison": pertinence[cle_pertinence(*k)]["raison"], "commentaire": commentaires.get(k, "")}
                  for k, v in valides.items()
                  if cle_pertinence(*k) in pertinence and pertinence[cle_pertinence(*k)]["note"] != v]
    return {"desaccords": desaccords, "humain_repartition": Counter(valides.values()),
            "claude_repartition": Counter(b for _, b in paires),
            "lignes": len(notes), "remplies": len(valides), "comparees": len(paires),
            "hors_liste": sum(bool(v) and v not in NOTES_PERTINENCE for v in notes.values()),
            "accord": sum(a == b for a, b in paires) / len(paires) if paires else None,
            "kappa": kappa(paires),
            "matrice": Counter(paires)}


def calculer(dossier_resultats=DOSSIER_RESULTATS, dossier_jugements=DOSSIER_JUGEMENTS, profils_chemin=PROFILS,
             professions_chemin=PROFESSIONS, chemin_humain=None, correspondances=None):
    if chemin_humain is None:  # le CSV rempli par le collègue passe avant l'Excel vide
        chemin_humain = CSV_HUMAIN if CSV_HUMAIN.exists() else humain.SORTIE
    profils = lire_profils(profils_chemin)
    professions = lire_professions(professions_chemin)
    pertinence = lire_jsonl(Path(dossier_jugements) / "pertinence.jsonl")
    fidelite = lire_jsonl(Path(dossier_jugements) / "fidelite.jsonl")
    par_profil, sans_jugement, sans_explication = {}, 0, 0
    for r in sorted(lire_resultats(dossier_resultats), key=lambda r: r["passage"]):
        if r["numero"] not in profils:
            continue
        p = par_profil.setdefault(r["numero"], {"profil": profils[r["numero"]], "passages": []})
        notes, fid = [], []
        for position, carte in enumerate(r.get("cartes") or [], start=1):
            jugement = pertinence.get(cle_pertinence(r["numero"], carte["code"]))
            notes.append(jugement["note"] if jugement else None)
            sans_jugement += jugement is None
            if (carte.get("explication") or "").strip():
                f = fidelite.get(cle_fidelite(r["numero"], r["passage"], position))
                fid.append(f["note"] if f else None)
                sans_jugement += f is None
            else:
                sans_explication += 1
        p["passages"].append({"passage": r["passage"], "codes": [c["code"] for c in r.get("cartes") or []],
                              "notes": notes, "fidelite": fid})
    types = {}
    for p in par_profil.values():
        types.setdefault(p["profil"].get("type") or "(sans type)", []).append(p)
    non_pertinentes = []
    for cle, j in pertinence.items():
        if j["note"] != "non pertinente" or j["numero"] not in par_profil:
            continue
        vus = [r["passage"] for r in par_profil[j["numero"]]["passages"] if j["code"] in r["codes"]]
        non_pertinentes.append({"numero": j["numero"], "code": j["code"], "passages": vus,
                                "titre": professions.get(j["code"], {}).get("titre", j["code"]),
                                "raison": j["raison"]})
    if correspondances is None:
        correspondances = lire_correspondances()
    return {
        "global": resume(list(par_profil.values())),
        "types": {t: resume(g) for t, g in sorted(types.items())},
        "ancienne": ancienne_mesure(par_profil, list(professions.values()), correspondances),
        "non_pertinentes": sorted(non_pertinentes, key=lambda x: (cle_numero(x["numero"]), x["titre"])),
        "humain": accord_humain(chemin_humain, pertinence),
        "sans_jugement": sans_jugement, "sans_explication": sans_explication,
        "compteur": lire_compteur(dossier_jugements),
    }


def cle_numero(numero):
    chiffres = "".join(c for c in numero if c.isdigit())
    return (int(chiffres or 0), numero)


def pct(a, b):
    return "-" if not b else f"{100 * a / b:.0f} %"


def texte(m, professions_titres=None):
    professions_titres = professions_titres or {}
    g, a = m["global"], m["ancienne"]
    c = m["compteur"]
    moyenne_texte = "-" if g["moyenne"] is None else f"{g['moyenne']:.1f}".replace(".", ",")
    lignes = [
        "# Rapport de la pertinence jugée (lot 8e)", "",
        f"Juge : Claude (`{MODELE_JUGE}`, température 0, sans collecte de données). Appels comptés dans le "
        f"plafond de 700 (réponses du modèle) : {c['appels']} ; tentatives : {c.get('tentatives', c['appels'])} ; "
        f"erreurs sans réponse : {c['erreurs']} ; réponses illisibles : {c['illisibles']}. Grille : "
        "`evaluation/grille_jugement.md`, fixée avant tout jugement.", "",
        "**Compte des appels :** des appels ont échoué sans réponse du modèle (veille de l'ordinateur pendant le "
        "premier lancement, puis limite de débit, code 429). Sur décision de l'utilisateur, ces erreurs ne sont pas "
        "comptées dans le plafond ; elles restent comptées dans les tentatives. Chaque jugement manquant a été "
        "redemandé à une relance, sans refaire les jugements déjà enregistrés.", "",
        "**Écart à la grille :** la grille demandait le Sonnet le plus récent offert sur OpenRouter. Celui-ci "
        "(`anthropic/claude-sonnet-5.5`) n'accepte pas la température ; l'utilisateur a choisi le Sonnet le plus "
        "récent qui l'accepte.", "",
        f"Cartes affichées : {g['cartes']} jugées pour la pertinence ; "
        f"cartes ou explications sans jugement : {m['sans_jugement']} ; cartes sans explication (règles) : "
        f"{m['sans_explication']}.", "",
        "## 1 à 3. Chiffres principaux", "",
        "| Mesure | Valeur |", "|---|---|",
        f"| Cartes pertinentes | {g['pertinentes']} sur {g['cartes']} ({pct(g['pertinentes'], g['cartes'])}) |",
        f"| Cartes pertinentes ou acceptables | {g['bonnes']} sur {g['cartes']} ({pct(g['bonnes'], g['cartes'])}) |",
        f"| Passages à la cible (3 sur 5) | {g['passages_cible']} sur {g['passages']} "
        f"({pct(g['passages_cible'], g['passages'])}) |",
        f"| Profils à la cible (moyenne d'au moins 3) | {g['profils_cible']} sur {g['profils']} "
        f"({pct(g['profils_cible'], g['profils'])}) |",
        f"| Explications fidèles | {g['fideles']} sur {g['explications']} ({pct(g['fideles'], g['explications'])}) |",
        f"| Cartes pertinentes ou acceptables par passage (moyenne) | "
        f"{moyenne_texte} sur 5 |",
        "", "## 4. Par type de profil", "",
        "| Type | Profils | Pertinentes | Pertinentes ou acceptables | Passages à la cible | Profils à la cible "
        "| Explications fidèles |", "|---|---|---|---|---|---|---|",
    ]
    for t, r in m["types"].items():
        lignes.append(f"| {t} | {r['profils']} | {pct(r['pertinentes'], r['cartes'])} | {pct(r['bonnes'], r['cartes'])} "
                      f"| {r['passages_cible']} sur {r['passages']} | {r['profils_cible']} sur {r['profils']} "
                      f"| {pct(r['fideles'], r['explications'])} |")
    lignes += [
        "", "## 5. Ancienne et nouvelle mesure, côte à côte", "",
        "L'ancienne mesure (lot 8b) compte une carte comme bonne seulement si elle est dans la liste de "
        "l'annotateur (attendue ou acceptable). Elle est recalculée ici avec la même règle, sans changement.", "",
        "| Mesure | Ancienne : accord exact avec l'annotateur | Nouvelle : pertinence jugée |", "|---|---|---|",
        f"| Profils à la cible (3 sur 5) | {a['profils_cible']} sur {a['profils']} ({pct(a['profils_cible'], a['profils'])}) "
        f"| {g['profils_cible']} sur {g['profils']} ({pct(g['profils_cible'], g['profils'])}) |",
        f"| Passages à la cible (3 sur 5) | {a['passages_cible']} sur {a['passages']} "
        f"({pct(a['passages_cible'], a['passages'])}) | {g['passages_cible']} sur {g['passages']} "
        f"({pct(g['passages_cible'], g['passages'])}) |",
        f"| Passages avec au moins une bonne piste | {a['passages_une']} sur {a['passages']} "
        f"({pct(a['passages_une'], a['passages'])}) | {g['passages_une']} sur {g['passages']} "
        f"({pct(g['passages_une'], g['passages'])}) |",
        f"| Cartes bonnes | {a['bonnes']} sur {a['cartes']} ({pct(a['bonnes'], a['cartes'])}) "
        f"| {g['bonnes']} sur {g['cartes']} ({pct(g['bonnes'], g['cartes'])}) |",
        "", f"## 6. Cartes jugées non pertinentes ({g['non_pertinentes']} cartes, "
        f"{len(m['non_pertinentes'])} paires distinctes)", "",
        "| Profil | Profession | Passages | Raison donnée par le juge |", "|---|---|---|---|",
    ]
    for x in m["non_pertinentes"]:
        raison = x["raison"].replace("|", "/")
        lignes.append(f"| {x['numero']} | {x['titre']} | {', '.join(map(str, x['passages']))} | {raison} |")
    lignes += ["", "## 7. Accord entre l'humain et Claude", ""]
    h = m["humain"]
    if h is None:
        lignes.append("En attente du jugement humain (`evaluation/jugement_humain.xlsx`).")
    else:
        k = "non calculable" if h["kappa"] is None else f"{h['kappa']:.2f}".replace(".", ",")
        lignes += [
            f"Notes remplies : {h['remplies']} sur {h['lignes']} ; comparées : {h['comparees']} ; "
            f"notes hors de la liste ignorées : {h['hors_liste']}.", "",
            f"- Accord exact : {pct(h['accord'] * h['comparees'], h['comparees']) if h['comparees'] else '-'}",
            f"- Kappa de Cohen : {k}", "",
            "| Humain \\ Claude | " + " | ".join(NOTES_PERTINENCE) + " |", "|---|---|---|---|",
        ]
        for a_ in NOTES_PERTINENCE:
            lignes.append(f"| {a_} | " + " | ".join(str(h["matrice"].get((a_, b), 0)) for b in NOTES_PERTINENCE) + " |")
        lignes += ["", f"Répartition des notes : humain {dict(h['humain_repartition'])} ; "
                   f"Claude (mêmes {h['comparees']} paires) {dict(h['claude_repartition'])}.", "",
                   f"## 8. Désaccords ({len(h['desaccords'])} paires)", "",
                   "| Profil | Profession (code) | Humain | Claude | Commentaire humain | Raison de Claude |",
                   "|---|---|---|---|---|---|"]
        for d in h["desaccords"]:
            titre = professions_titres.get(d["code"], d["code"])
            lignes.append(f"| {d['numero']} | {titre} ({d['code']}) | {d['humain']} | {d['claude']} | "
                          f"{d['commentaire'].replace('|', '/')} | {d['raison'].replace('|', '/')} |")
        lignes += ["", "## 9. Fiabilité du juge automatique", "",
                   "Sur 50 paires seulement et un seul juge humain, Claude s'accorde avec l'humain 2 fois sur 3 "
                   "(kappa 0,49, accord modéré) et est plus sévère que l'humain dans 14 des 17 désaccords "
                   "(souvent « acceptable » là où l'humain note « pertinente ») ; le juge est donc utilisable comme indication, pas comme mesure précise."]
    return "\n".join(lignes) + "\n"


def principal():
    m = calculer()
    SORTIE.write_text(texte(m, {c: p['titre'] for c, p in lire_professions(PROFESSIONS).items()}), encoding="utf-8")
    g = m["global"]
    print(f"Rapport écrit : {SORTIE.relative_to(RACINE)}")
    print(f"Pertinentes : {pct(g['pertinentes'], g['cartes'])} ; pertinentes ou acceptables : "
          f"{pct(g['bonnes'], g['cartes'])} ; passages à la cible : {g['passages_cible']} sur {g['passages']} ; "
          f"profils à la cible : {g['profils_cible']} sur {g['profils']} ; explications fidèles : "
          f"{pct(g['fideles'], g['explications'])}.")


if __name__ == "__main__":
    principal()
