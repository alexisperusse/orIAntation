"""Échantillon pour le juge humain (lot 8e) : evaluation/jugement_humain.xlsx.

50 paires (profil, profession) tirées au hasard, avec une graine fixe, parmi les paires déjà jugées
par Claude pour la pertinence, dans un ordre mélangé. Pour chaque paire : le profil complet (champs
du formulaire), le titre et la description de la profession, une colonne « Note » (liste déroulante :
pertinente, acceptable, non pertinente) et une colonne « Commentaire ».

Le fichier ne contient jamais les notes de Claude, la liste des professions attendues, acceptables ou
à éviter, la justification de l'annotateur ni l'explication de l'outil. L'onglet « Consignes » reprend
la partie pertinence de la grille (evaluation/grille_jugement.md).

Un fichier déjà commencé (au moins une note) n'est jamais écrasé, sauf avec --forcer.

Utilisation, dans le dossier du projet :
    python scripts/preparer_jugement_humain.py
"""

import argparse
import csv
import io
import random
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

import xlsx_simple  # noqa: E402
from juger_cartes import (DOSSIER_JUGEMENTS, GRILLE, NOTES_PERTINENCE, PROFESSIONS, PROFILS,  # noqa: E402
                          extrait_grille, lire_jsonl, lire_professions, lire_profils, texte_profil)

SORTIE = RACINE / "evaluation" / "jugement_humain.xlsx"
TAILLE = 50
GRAINE = 2026
ONGLET = "Jugement"
COLONNES = ("N°", "Profil", "Code", "Profil de l'étudiant", "Profession", "Description", "Note", "Commentaire")
COL_PROFIL, COL_CODE, COL_NOTE, COL_COMMENTAIRE = 2, 3, 7, 8


def tirer(cles, taille=TAILLE, graine=GRAINE):
    """Tirage reproductible : mêmes paires jugées, même graine, même échantillon et même ordre."""
    cles = sorted(cles)
    return random.Random(graine).sample(cles, min(taille, len(cles)))


def consignes(grille=GRILLE):
    lignes = [
        ["Consignes du jugement humain (lot 8e)"],
        ["Pour chaque ligne de l'onglet « Jugement », lisez le profil de l'étudiant (tous les champs du formulaire), "
         "puis le titre et la description de la profession. Choisissez une note dans la colonne « Note » "
         "(liste déroulante). La colonne « Commentaire » est facultative."],
        ["Jugez seulement à partir du profil et de la profession. Il n'y a pas de bonne réponse cachée : "
         "le fichier ne contient ni la liste de l'annotateur, ni les notes d'un autre juge, ni l'explication de l'outil."],
        ["Pertinence d'une carte (grille du lot 8e, mot pour mot) :"],
    ]
    lignes += [[ligne.lstrip("- ")] for ligne in extrait_grille("pertinence", grille).splitlines()]
    lignes.append(["Ne modifiez pas les colonnes « N° », « Profil » et « Code » : elles servent à comparer les jugements."])
    return lignes


def preparer(dossier_jugements=DOSSIER_JUGEMENTS, sortie=SORTIE, profils_chemin=PROFILS,
             professions_chemin=PROFESSIONS, grille=GRILLE, forcer=False):
    sortie = Path(sortie)
    if sortie.exists() and not forcer and any(n for n in lire_notes(sortie).values()):
        raise FileExistsError(f"{sortie.name} contient déjà des notes : il n'est pas écrasé (option --forcer).")
    jugees = lire_jsonl(Path(dossier_jugements) / "pertinence.jsonl")
    profils, professions = lire_profils(profils_chemin), lire_professions(professions_chemin)
    lignes = [list(COLONNES)]
    for i, cle in enumerate(tirer(jugees), start=1):
        numero, code = cle.split("|")
        profession = professions[code]
        lignes.append([str(i), numero, code, texte_profil(profils[numero]), profession["titre"],
                       profession["enonce"].strip(), "", ""])
    dernier = len(lignes)
    xlsx_simple.ecrire(sortie, [
        {"nom": "Consignes", "lignes": consignes(grille), "largeurs": [110], "entete": True},
        {"nom": ONGLET, "lignes": lignes, "largeurs": [5, 7, 10, 70, 32, 60, 16, 40], "figer_entete": True,
         "listes": [(f"{xlsx_simple.lettre(COL_NOTE)}2:{xlsx_simple.lettre(COL_NOTE)}{max(dernier, 2)}",
                     list(NOTES_PERTINENCE))]},
    ])
    return dernier - 1


def lire_lignes(chemin):
    """Lignes du fichier humain : Excel (onglet « Jugement ») ou CSV (cp1252 de Windows, sinon UTF-8). Lecture seule."""
    chemin = Path(chemin)
    if chemin.suffix.lower() != ".csv":
        return xlsx_simple.lire(chemin, ONGLET)
    brut = chemin.read_bytes()
    try:
        texte = brut.decode("utf-8-sig")
    except UnicodeDecodeError:
        texte = brut.decode("cp1252")
    return list(csv.reader(io.StringIO(texte, newline="")))


def lire_notes(chemin=SORTIE):
    """{(numéro, code): note} du fichier humain ; note "" si la case est vide, telle quelle sinon."""
    notes = {}
    for ligne in lire_lignes(chemin)[1:]:
        ligne = ligne + [""] * (len(COLONNES) - len(ligne))
        numero, code = ligne[COL_PROFIL - 1].strip(), ligne[COL_CODE - 1].strip()
        if numero and code:
            notes[(numero, code)] = " ".join(ligne[COL_NOTE - 1].lower().split())
    return notes


def lire_commentaires(chemin=SORTIE):
    """{(numéro, code): commentaire} du fichier humain (lecture seule)."""
    sortie = {}
    for ligne in lire_lignes(chemin)[1:]:
        ligne = ligne + [""] * (len(COLONNES) - len(ligne))
        if ligne[COL_PROFIL - 1].strip() and ligne[COL_CODE - 1].strip():
            sortie[(ligne[COL_PROFIL - 1].strip(), ligne[COL_CODE - 1].strip())] = " ".join(ligne[COL_COMMENTAIRE - 1].split())
    return sortie


def principal():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--forcer", action="store_true", help="écrase un fichier déjà commencé")
    args = parser.parse_args()
    n = preparer(forcer=args.forcer)
    print(f"{n} paires écrites dans {SORTIE.relative_to(RACINE)} (graine {GRAINE}).")


if __name__ == "__main__":
    principal()
