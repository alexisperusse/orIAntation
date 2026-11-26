"""Outils communs à l'évaluation (lot 8) : noms des professions du jeu d'évaluation, et formulaire.

Les professions attendues, acceptables et à éviter viennent de evaluation/profils_evaluation.json,
recopiées du .docx sans aucun changement. Ce module retrouve seulement le code de chacune dans
data_prototype/professions.csv, dans cet ordre :
1. titre exact ;
2. titre sans accents ni majuscules ;
3. correspondance écrite et justifiée dans evaluation/correspondances.json.
Un nom qui ne correspond à rien reste non trouvé : aucune correspondance n'est inventée.
"""

import ast
import csv
import json
import re
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PROFILS = RACINE / "evaluation" / "profils_evaluation.json"
CORRESPONDANCES = RACINE / "evaluation" / "correspondances.json"
PROFESSIONS = RACINE / "data_prototype" / "professions.csv"
CHAMPS_PROFESSIONS = ("professions_attendues", "pistes_acceptables", "professions_a_eviter")


def sans_accents_ni_majuscules(texte):
    texte = unicodedata.normalize("NFD", (texte or "").lower())
    return " ".join("".join(c for c in texte if unicodedata.category(c) != "Mn").split())


def lire_professions(chemin=PROFESSIONS):
    with open(chemin, encoding="utf-8", newline="") as fichier:
        return list(csv.DictReader(fichier))


def lire_profils(chemin=PROFILS):
    return json.loads(Path(chemin).read_text(encoding="utf-8"))["profils"]


def lire_correspondances(chemin=CORRESPONDANCES):
    try:
        return {c["nom"]: c["titre"] for c in json.loads(Path(chemin).read_text(encoding="utf-8"))["correspondances"]}
    except OSError:
        return {}


def noms_du_jeu(profils):
    """Tous les noms de professions du jeu, avec les profils où ils apparaissent."""
    noms = {}
    for p in profils:
        for champ in CHAMPS_PROFESSIONS:
            for nom in p.get(champ, []):
                noms.setdefault(nom, set()).add(p["numero"])
    return noms


def resoudre(nom, professions, correspondances):
    """(code, titre, méthode) ou (None, None, "non trouvé")."""
    par_titre = {p["titre"]: p["code"] for p in professions}
    if nom in par_titre:
        return par_titre[nom], nom, "titre exact"
    par_norme = {sans_accents_ni_majuscules(t): t for t in par_titre}
    titre = par_norme.get(sans_accents_ni_majuscules(nom))
    if titre:
        return par_titre[titre], titre, "sans accents ni majuscules"
    titre = correspondances.get(nom)
    if titre in par_titre:
        return par_titre[titre], titre, "correspondance justifiée"
    return None, None, "non trouvé"


def codes_du_profil(profil, professions, correspondances):
    """{champ: [codes]} pour un profil (les noms non trouvés sont ignorés et listés à part)."""
    resultat, non_trouves = {}, []
    for champ in CHAMPS_PROFESSIONS:
        resultat[champ] = []
        for nom in profil.get(champ, []):
            code, _titre, _methode = resoudre(nom, professions, correspondances)
            if code:
                resultat[champ].append(code)
            else:
                non_trouves.append(nom)
    return resultat, non_trouves


# ---------- Constantes de app.py, lues sans lancer Streamlit ----------
NOMS_APP = {"SPECIALISATIONS", "COMPETENCES", "ENVIRONNEMENTS", "RYTHMES", "VALEURS", "ANNEES",
            "SPECIALISATION_VERS_DOMAINE", "FAMILLES", "PROCHE", "SPECIALISATION", "PISTE",
            "PREFIXE_COMPETENCES", "NOMBRE_CANDIDATES"}


def charger_app():
    """Les constantes du formulaire et des règles, et la fonction choisir_resultats, prises dans app.py."""
    source = (RACINE / "app.py").read_text(encoding="utf-8")
    gardes = [n for n in ast.parse(source).body
              if (isinstance(n, ast.Assign) and any(getattr(c, "id", None) in NOMS_APP for c in n.targets))
              or (isinstance(n, ast.FunctionDef) and n.name == "choisir_resultats")]
    espace = {"re": re}
    exec(compile(ast.Module(body=gardes, type_ignores=[]), "app.py", "exec"), espace)
    return espace


# ---------- Du document au formulaire de l'application ----------
# Les profils en anglais (4, 13, 18) donnent les options du formulaire en anglais. Dans l'application,
# les options sont en français : l'étudiant aurait coché l'option française correspondante.
# Table fixe, une traduction par option ; une option inconnue n'est pas cochée (et elle est signalée).
OPTIONS_ANGLAISES = {
    "Creativity": "Créativité",
    "Teamwork": "Travail d'équipe",
    "Programming or digital tools": "Programmation ou outils numériques",
    "Writing": "Rédaction",
    "Organization and time management": "Organisation et gestion du temps",
    "Problem solving": "Résolution de problèmes",
    "Hybrid": "Hybride",
    "Remote work": "Télétravail",
    "Fast-paced": "Dynamique et rapide",
    "Stable and predictable": "Stable et prévisible",
    "Work-life balance": "Équilibre vie travail",
    "Career growth": "Évolution rapide de carrière",
    "Stability": "Stabilité d'emploi",
}


def _cle_option(texte):
    return " ".join((texte or "").replace("’", "'").split())


def option(valeur, options):
    """L'option de la liste de l'application qui correspond à la valeur du document, ou None.
    Apostrophes courbes et droites confondues ; options anglaises traduites (OPTIONS_ANGLAISES)."""
    cle = _cle_option(OPTIONS_ANGLAISES.get(_cle_option(valeur), valeur))
    return next((o for o in options if _cle_option(o) == cle), None)


def specialisation(valeur, options):
    """Comme option(), et pour « Transition durable, combinée à Finance » : le formulaire ne permet
    qu'un seul choix ; on prend l'option nommée en premier (« Transition durable »), notée dans le rapport."""
    trouvee = option(valeur, options)
    if trouvee:
        return trouvee
    debut = _cle_option(valeur).split(",")[0]
    return next((o for o in options if _cle_option(o) == debut), None)


def formulaire(profil, app):
    """Le profil du document, tel que l'application le construirait (app.construire_profil), plus les
    préférences (app.preferences_travail). Renvoie (profil_app, preferences, ecarts)."""
    ecarts = []
    cochees = []
    for c in profil.get("competences", []):
        o = option(c, app["COMPETENCES"])
        (cochees.append(o) if o else ecarts.append(f"compétence inconnue : {c}"))
    autre = (profil.get("autre_competence") or "").strip()
    competences = [c for c in app["COMPETENCES"] if c in cochees] + ([autre] if autre else [])
    spec = specialisation(profil.get("specialisation"), app["SPECIALISATIONS"])
    if spec is None:
        ecarts.append(f"spécialisation inconnue : {profil.get('specialisation')}")
    elif _cle_option(spec) != _cle_option(profil.get("specialisation")):
        ecarts.append(f"spécialisation « {profil.get('specialisation')} » -> « {spec} »")
    annee = option(profil.get("annee"), app["ANNEES"])
    environnement = option(profil.get("environnement"), app["ENVIRONNEMENTS"]) if profil.get("environnement") else None
    rythme = option(profil.get("rythme"), app["RYTHMES"]) if profil.get("rythme") else None
    valeurs = [option(v, app["VALEURS"]) for v in profil.get("valeurs", [])]
    ecarts += [f"valeur inconnue : {v}" for v, o in zip(profil.get("valeurs", []), valeurs) if o is None]
    profil_app = {
        "interets": (profil.get("interets") or "").strip(),
        "experiences": (profil.get("experiences") or "").strip(),
        "competences": competences,
        "a_eviter": (profil.get("a_eviter") or "").strip(),
        "autre_competence": autre,
        "specialisation": spec,
        "annee": annee,
    }
    preferences = {"environnement": environnement, "rythme": rythme, "valeurs": [v for v in valeurs if v]}
    return profil_app, preferences, ecarts
