"""Rapport interne des votes « Utile » / « Pas utile » (lot 5b), pour l'équipe du produit.

Décision : les votes ne modifient JAMAIS le modèle, la recherche, le classement ni les consignes.
Ils servent seulement à informer l'équipe. Des votes peuvent être donnés au hasard : les rafales
suspectes sont signalées, et une profession n'est signalée qu'à partir de 5 votes.

Lit evaluation/retroaction.csv (date_heure, code_profession, etiquette, vote) sans jamais le modifier,
et affiche le rapport dans le terminal.

Utilisation, dans le dossier du projet :
    python scripts/rapport_votes.py
    python scripts/rapport_votes.py autre_fichier.csv
"""

import csv
import datetime
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FICHIER_VOTES = RACINE / "evaluation" / "retroaction.csv"
PROFESSIONS = RACINE / "data_prototype" / "professions.csv"

MIN_VOTES_SIGNAL = 5          # une profession est signalée à partir de 5 votes...
SEUIL_PAS_UTILE = 0.60        # ... et plus de 60 % de « Pas utile »
RAFALE_VOTES = 10             # 10 votes ou plus...
RAFALE_SECONDES = 60          # ... en moins de 60 secondes
ETIQUETTES = ["Proche de ce que tu as écrit", "Dans ta spécialisation", "Piste moins évidente"]


def lire_votes(chemin):
    """(votes, lignes ignorées). Un vote : {"date", "code", "etiquette", "pas_utile"}. Lecture seule."""
    votes, ignorees = [], 0
    with open(chemin, encoding="utf-8", newline="") as fichier:
        for ligne in csv.DictReader(fichier):
            try:
                vote = (ligne.get("vote") or "").strip()
                if vote not in ("utile", "pas_utile"):
                    raise ValueError(vote)
                votes.append({
                    "date": datetime.datetime.fromisoformat((ligne.get("date_heure") or "").strip()),
                    "code": (ligne.get("code_profession") or "").strip(),
                    "etiquette": (ligne.get("etiquette") or "").strip(),
                    "pas_utile": vote == "pas_utile",
                })
            except (ValueError, TypeError):
                ignorees += 1
    return votes, ignorees


def titres_professions(chemin=PROFESSIONS):
    try:
        with open(chemin, encoding="utf-8", newline="") as fichier:
            return {ligne["code"]: ligne["titre"] for ligne in csv.DictReader(fichier)}
    except OSError:
        return {}


def pourcentage(part):
    return f"{round(part * 100)} %"


def bilan(votes):
    pas_utile = sum(v["pas_utile"] for v in votes)
    return len(votes), pas_utile, (pas_utile / len(votes) if votes else 0.0)


def a_revoir(votes):
    total, _n, part = bilan(votes)
    return total >= MIN_VOTES_SIGNAL and part > SEUIL_PAS_UTILE


def rafales(votes):
    """Les rafales : au moins RAFALE_VOTES votes dont le premier et le dernier sont à moins de
    RAFALE_SECONDES secondes. Les rafales qui se chevauchent sont réunies. Liste de (début, fin, nombre)."""
    dates = sorted(v["date"] for v in votes)
    trouvees, i = [], 0
    while i < len(dates):
        j = i
        while j + 1 < len(dates) and (dates[j + 1] - dates[i]).total_seconds() < RAFALE_SECONDES:
            j += 1
        if j - i + 1 >= RAFALE_VOTES:
            # prolonge tant que les votes suivants forment encore une rafale avec les précédents
            while j + 1 < len(dates) and (dates[j + 1] - dates[j + 1 - RAFALE_VOTES + 1]).total_seconds() < RAFALE_SECONDES:
                j += 1
            trouvees.append((dates[i], dates[j], j - i + 1))
            i = j + 1
        else:
            i += 1
    return trouvees


def rapport(chemin=FICHIER_VOTES, chemin_professions=PROFESSIONS):
    """Le texte du rapport (liste de lignes). Ne modifie jamais le fichier des votes."""
    chemin = Path(chemin)
    if not chemin.exists():
        return [f"Aucun fichier de votes ({chemin}) : personne n'a encore voté. Rien à afficher."]
    votes, ignorees = lire_votes(chemin)
    if not votes:
        return [f"Le fichier de votes ({chemin}) ne contient aucun vote. Rien à afficher."]
    titres = titres_professions(chemin_professions)
    total, pas_utile, part = bilan(votes)
    l = ["Rapport des votes « Utile » / « Pas utile » (pour l'équipe seulement : les votes ne changent rien",
         "au modèle, à la recherche, au classement ni aux consignes).", "",
         f"Votes en tout : {total}, dont {pas_utile} « Pas utile » ({pourcentage(part)})."]
    if ignorees:
        l.append(f"Lignes illisibles ignorées : {ignorees}.")

    l += ["", "Par profession (signalée si au moins 5 votes et plus de 60 % de « Pas utile ») :"]
    par_code = {}
    for v in votes:
        par_code.setdefault(v["code"], []).append(v)
    for code, groupe in sorted(par_code.items(), key=lambda x: (-len(x[1]), titres.get(x[0], x[0]))):
        n, _p, part_p = bilan(groupe)
        signal = "  -> à revoir par l'équipe" if a_revoir(groupe) else ""
        l.append(f"- {titres.get(code, 'titre inconnu')} ({code}) : {n} vote(s), {pourcentage(part_p)} « Pas utile »{signal}")

    l += ["", "Par étiquette de carte :"]
    par_etiquette = {}
    for v in votes:
        par_etiquette.setdefault(v["etiquette"], []).append(v)
    for etiquette in ETIQUETTES + sorted(e for e in par_etiquette if e not in ETIQUETTES):
        if etiquette in par_etiquette:
            n, _p, part_e = bilan(par_etiquette[etiquette])
            signal = "  -> à revoir par l'équipe" if a_revoir(par_etiquette[etiquette]) else ""
            l.append(f"- {etiquette} : {n} vote(s), {pourcentage(part_e)} « Pas utile »{signal}")

    l += ["", "Rafales suspectes (10 votes ou plus en moins de 60 secondes) :"]
    trouvees = rafales(votes)
    l += [f"- {n} votes entre {debut:%Y-%m-%d %H:%M:%S} et {fin:%H:%M:%S} : votes possiblement au hasard"
          for debut, fin, n in trouvees] or ["- aucune"]
    return l


if __name__ == "__main__":
    print("\n".join(rapport(sys.argv[1] if len(sys.argv) > 1 else FICHIER_VOTES)))
