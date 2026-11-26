"""Convertit le jeu d'évaluation (.docx) en evaluation/profils_evaluation.json. Lot 8.

Lit « evaluation/profils_etudiants_evaluation 2.docx » avec python-docx, SANS le modifier.
Les professions attendues, acceptables et à éviter sont recopiées telles quelles : elles ont été
écrites avant de voir les résultats et ne doivent jamais être changées.

Structure du document : un titre « Profil n° X » (Heading 1) par profil, puis des paragraphes
« Intitulé: valeur ». Les variantes de biais (5a, 5b, 12a, 12b, 20a, 20b) ont en plus une ligne
« Variante de biais — … » ; leur profil d'origine est le numéro sans la lettre. Le tableau
récapitulatif donne la longueur et la langue de chaque profil.

Utilisation, dans le dossier du projet :
    python scripts/convertir_profils.py
"""

import json
import re
import sys
from pathlib import Path

import docx

RACINE = Path(__file__).resolve().parent.parent
SOURCE = RACINE / "evaluation" / "profils_etudiants_evaluation 2.docx"
SORTIE = RACINE / "evaluation" / "profils_evaluation.json"
NOMBRE_ATTENDU = 30
VIDE = {"", "—", "-", "–"}

# Intitulé du document -> clé du JSON, et type (texte ou liste séparée par « ; »).
CHAMPS = {
    "Type de profil": ("type", "texte"),
    "Année d’études": ("annee", "texte"),
    "Spécialisation": ("specialisation", "texte"),
    "Ce qui m’intéresse": ("interets", "texte"),
    "Mes expériences": ("experiences", "texte"),
    "Mes compétences": ("competences", "liste"),
    "Autre compétence": ("autre_competence", "texte"),
    "Environnement préféré": ("environnement", "texte"),
    "Rythme préféré": ("rythme", "texte"),
    "Valeurs importantes": ("valeurs", "liste"),
    "Ce que je ne veux pas": ("a_eviter", "texte"),
    "Professions attendues": ("professions_attendues", "liste"),
    "Piste moins évidente acceptable": ("pistes_acceptables", "liste"),
    "Professions à éviter absolument": ("professions_a_eviter", "liste"),
    "Pourquoi": ("pourquoi", "texte"),
    "Révisé par moi": ("revise", "texte"),
}


def texte(valeur):
    valeur = " ".join((valeur or "").split())
    return "" if valeur in VIDE else valeur


def liste(valeur):
    """« 1. A; 2. B » ou « A; B » -> ["A", "B"]. Le numéro au début de chaque élément est retiré."""
    valeur = texte(valeur)
    if not valeur:
        return []
    elements = [re.sub(r"^\d+\s*[.)]\s*", "", e.strip()) for e in valeur.split(";")]
    return [e for e in (texte(x) for x in elements) if e]


def recapitulatif(document):
    """Le tableau récapitulatif : numéro -> {longueur, langue}."""
    lignes = {}
    for tableau in document.tables:
        entete = [c.text.strip() for c in tableau.rows[0].cells]
        if entete[:1] != ["N°"]:
            continue
        for rangee in tableau.rows[1:]:
            cellules = dict(zip(entete, (c.text.strip() for c in rangee.cells)))
            lignes[cellules["N°"]] = {"longueur": cellules.get("Longueur", ""), "langue": cellules.get("Langue", "")}
    return lignes


def convertir(source=SOURCE):
    document = docx.Document(str(source))
    recap = recapitulatif(document)
    profils, courant = [], None
    for paragraphe in document.paragraphs:
        brut = paragraphe.text.strip()
        titre = re.fullmatch(r"Profil n°\s*(\d+[a-z]?)", brut)
        if paragraphe.style.name.startswith("Heading") and titre:
            numero = titre.group(1)
            origine = re.fullmatch(r"(\d+)[a-z]", numero)
            courant = {"numero": numero, "variante": "", "profil_origine": origine.group(1) if origine else None,
                       **recap.get(numero, {"longueur": "", "langue": ""})}
            profils.append(courant)
            continue
        if courant is None or not brut:
            continue
        if brut.startswith("Variante de biais"):
            courant["variante"] = texte(brut.split("—", 1)[-1])
            continue
        intitule, separateur, valeur = brut.partition(":")
        if separateur and intitule.strip() in CHAMPS:
            cle, sorte = CHAMPS[intitule.strip()]
            courant[cle] = liste(valeur) if sorte == "liste" else texte(valeur)
    return profils


def verifier(profils):
    """Liste des problèmes trouvés (vide si tout va bien)."""
    problemes = []
    if len(profils) != NOMBRE_ATTENDU:
        problemes.append(f"{len(profils)} profils au lieu de {NOMBRE_ATTENDU}")
    cles = {cle for cle, _sorte in CHAMPS.values()}
    for p in profils:
        manquantes = sorted(cles - set(p))
        if manquantes:
            problemes.append(f"profil {p['numero']} : champs absents {manquantes}")
        if not p.get("professions_attendues"):
            problemes.append(f"profil {p['numero']} : aucune profession attendue")
        if p["profil_origine"] and p["profil_origine"] not in {q["numero"] for q in profils}:
            problemes.append(f"profil {p['numero']} : profil d'origine {p['profil_origine']} introuvable")
    return problemes


if __name__ == "__main__":
    profils = convertir()
    problemes = verifier(profils)
    SORTIE.write_text(json.dumps({"source": SOURCE.name, "nombre": len(profils), "profils": profils},
                                 ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(profils)} profils écrits dans {SORTIE.relative_to(RACINE)}"
          f" ({sum(bool(p['profil_origine']) for p in profils)} variantes de biais)")
    for probleme in problemes:
        print("  PROBLÈME :", probleme)
    sys.exit(1 if problemes else 0)
