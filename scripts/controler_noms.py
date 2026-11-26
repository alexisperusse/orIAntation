"""Contrôle des noms de professions du jeu d'évaluation (lot 8, partie B).

Pour chaque profession nommée dans evaluation/profils_evaluation.json (attendue, acceptable ou à
éviter), cherche la profession correspondante dans data_prototype/professions.csv : titre exact,
puis titre sans accents ni majuscules. Les noms qui restent sont listés.

La seule correspondance ajoutée automatiquement est une différence d'apostrophe (courbe « ’ » dans
le document, droite « ' » dans professions.csv), avec tout le reste identique, caractère pour
caractère. Elle est écrite dans evaluation/correspondances.json avec sa justification. Aucune autre
correspondance n'est inventée : un nom différent pour une autre raison reste non trouvé.

Utilisation, dans le dossier du projet :
    python scripts/controler_noms.py
"""

import json
import sys

from evaluation_commune import (CORRESPONDANCES, RACINE, lire_professions, lire_profils, noms_du_jeu,
                                resoudre)

JUSTIFICATION_APOSTROPHE = ("Même titre, caractère pour caractère, sauf l'apostrophe : courbe (’) dans le "
                            "document d'évaluation, droite (') dans data_prototype/professions.csv.")
SEUIL_ARRET = 5


def controler():
    professions = lire_professions()
    titres = {p["titre"] for p in professions}
    noms = noms_du_jeu(lire_profils())
    correspondances, non_trouves, methodes = [], [], {}
    for nom in sorted(noms):
        code, titre, methode = resoudre(nom, professions, {})
        if code is None and nom.replace("’", "'") in titres:
            titre = nom.replace("’", "'")
            correspondances.append({"nom": nom, "titre": titre, "justification": JUSTIFICATION_APOSTROPHE})
            methode = "correspondance justifiée"
        elif code is None:
            non_trouves.append((nom, sorted(noms[nom])))
        methodes[methode] = methodes.get(methode, 0) + 1
    return noms, correspondances, non_trouves, methodes


if __name__ == "__main__":
    noms, correspondances, non_trouves, methodes = controler()
    CORRESPONDANCES.write_text(json.dumps({
        "explication": "Correspondances évidentes entre un nom du jeu d'évaluation et un titre de "
                       "data_prototype/professions.csv. Les professions du jeu ne sont jamais modifiées.",
        "correspondances": correspondances}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(noms)} noms de professions différents dans le jeu d'évaluation.")
    for methode, n in sorted(methodes.items()):
        print(f"  {methode} : {n}")
    print(f"Correspondances écrites dans {CORRESPONDANCES.relative_to(RACINE)} : {len(correspondances)}")
    print(f"Non trouvés : {len(non_trouves)}")
    for nom, profils in non_trouves:
        print(f"  - {nom} (profils {', '.join(profils)})")
    if len(non_trouves) > SEUIL_ARRET:
        print(f"Plus de {SEUIL_ARRET} noms non trouvés : arrêt demandé après cette partie.")
    sys.exit(1 if len(non_trouves) > SEUIL_ARRET else 0)
