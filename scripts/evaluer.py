"""Mesure de l'outil sur les profils d'évaluation (lot 8). Fait de VRAIS appels au modèle.

Pour chaque profil (evaluation/profils_evaluation.json) et chaque passage, refait le parcours de
l'application, avec les fonctions de llm.py, de recherche.py et de app.py, sans les modifier :
1. analyse de clarification (llm.analyser_clarification) ; si des questions sont posées, on simule
   « Passer » (rien n'est ajouté au profil) ; une autre langue arrête le parcours, comme dans l'application ;
2. découpage (llm.decouper_profil) ;
3. recherche (recherche.analyser_profil, 20 candidates) ;
4. choix final (llm.choisir_final), ou les règles d'affichage (choisir_resultats de app.py) si sa
   réponse est inutilisable, avec l'ordre fixe d'affichage.

Chaque passage est indépendant : ce script n'utilise jamais le cache de l'application (il appelle
llm.py directement), et vider_caches() est appelé avant chaque passage par précaution.

Un fichier JSON par passage dans evaluation/resultats/ : profil_<numéro>_passage_<n>.json.
Un passage déjà enregistré n'est jamais refait : on peut relancer le script après un arrêt.
Le plafond d'appels arrête tout net, avant l'appel qui le dépasserait ; le passage en cours n'est
pas enregistré et sera refait à la relance.

Utilisation, dans le dossier du projet :
    python scripts/evaluer.py                          -> les 30 profils, 3 passages (environ 270 appels)
    python scripts/evaluer.py --profils 7,2 --passages 1
    python scripts/evaluer.py --plafond 100
"""

import argparse
import datetime
import json
import sys
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

import llm  # noqa: E402
import recherche  # noqa: E402
from evaluation_commune import charger_app, formulaire, lire_profils  # noqa: E402

DOSSIER_RESULTATS = RACINE / "evaluation" / "resultats"
PLAFOND_PAR_DEFAUT = 400
PASSAGES_PAR_DEFAUT = 3
APP = charger_app()


class PlafondAtteint(BaseException):
    """BaseException : llm.py attrape les Exception (plan B) ; le plafond doit tout arrêter."""


COMPTEUR = {"appels": 0, "plafond": PLAFOND_PAR_DEFAUT}
_vrai_demander = llm.demander


def demander_compte(*args, **kwargs):
    if COMPTEUR["appels"] >= COMPTEUR["plafond"]:
        raise PlafondAtteint(f"plafond de {COMPTEUR['plafond']} appels atteint")
    COMPTEUR["appels"] += 1
    return _vrai_demander(*args, **kwargs)


def vider_caches():
    """Ce script n'utilise pas les caches de l'application (st.cache_resource, st.cache_data) : il appelle
    llm.py directement. Par précaution, s'ils sont chargés dans ce processus, on les vide quand même."""
    streamlit = sys.modules.get("streamlit")
    if streamlit is not None:
        streamlit.cache_resource.clear()
        streamlit.cache_data.clear()


def fichier_passage(numero, passage, dossier=DOSSIER_RESULTATS):
    return Path(dossier) / f"profil_{numero}_passage_{passage}.json"


def parcours(profil_doc):
    """Un passage complet. Renvoie le dictionnaire enregistré (sans les champs d'identification)."""
    profil, preferences, ecarts = formulaire(profil_doc, APP)
    appels_avant = COMPTEUR["appels"]
    debut = time.perf_counter()
    temps = {}

    # 1. Clarification (comme app.etape_clarification ; rien d'écrit -> pas d'analyse).
    t = time.perf_counter()
    clarification = None
    if llm.mots_de_l_etudiant(profil) > 0:
        clarification = llm.analyser_clarification(profil)
    temps["clarification"] = time.perf_counter() - t
    sortie = {
        "ecarts_formulaire": ecarts,
        "clarification": None if clarification is None else {
            "statut": clarification["statut"], "questions": clarification["questions"],
            "questions_posees": bool(clarification["questions"]), "plan_b": clarification["plan_b"],
            "secours": clarification.get("secours", False), "reponse_simulee": "Passer" if clarification["questions"] else None},
    }
    if clarification and clarification["statut"] == "autre_langue":
        sortie.update({"arret": "autre_langue", "cartes": [], "decoupage": None, "choix": None,
                       "temps": {**temps, "total": time.perf_counter() - debut},
                       "appels": COMPTEUR["appels"] - appels_avant})
        return sortie

    # 2. Découpage (comme app.decouper : rien dans intérêts ni expériences -> pas d'appel).
    t = time.perf_counter()
    if not profil["interets"] and not profil["experiences"]:
        decoupage = {"pistes": [], "rejetees": [], "a_eviter": [], "methode": "aucune", "plan_b": False, "message": None}
    else:
        decoupage = llm.decouper_profil(profil)
    temps["decoupage"] = time.perf_counter() - t

    # 3. Recherche.
    t = time.perf_counter()
    fusion = ((APP["PREFIXE_COMPETENCES"] + ", ".join(profil["competences"]),) if profil["competences"] else ())
    analyse = recherche.analyser_profil([p["texte"] for p in decoupage["pistes"]], list(fusion),
                                        n=APP["NOMBRE_CANDIDATES"])
    temps["recherche"] = time.perf_counter() - t

    # 4. Choix final (comme app.resultats_finaux).
    t = time.perf_counter()
    domaine = APP["SPECIALISATION_VERS_DOMAINE"].get(profil["specialisation"])
    candidates = analyse["candidates"]
    fiches = [llm.fiche_candidate(c, APP["FAMILLES"].get(c["domaine"], "?"), APP["PREFIXE_COMPETENCES"])
              for c in candidates]
    choix = llm.choisir_final(decoupage, profil["specialisation"], domaine, profil["annee"], fiches,
                              profil=profil, preferences=preferences)
    temps["choix_final"] = time.perf_counter() - t
    par_code = {c["code"]: c for c in candidates}
    etiquettes = {e[0]: e for e in (APP["PROCHE"], APP["SPECIALISATION"], APP["PISTE"])}
    ordre = [APP["PROCHE"], APP["SPECIALISATION"], APP["PISTE"]]
    if choix["plan_b"]:
        cinq = [(p, e, None) for p, e in APP["choisir_resultats"](analyse, domaine)]
    else:
        cinq = sorted(((par_code[c["code"]], etiquettes[c["etiquette"]], c["explication"]) for c in choix["choix"]),
                      key=lambda r: ordre.index(r[1]))
    temps["total"] = time.perf_counter() - debut

    sortie.update({
        "arret": None,
        "decoupage": {"methode": decoupage["methode"], "plan_b": decoupage.get("plan_b", False),
                      "detail": decoupage.get("detail"),
                      "pistes": [{"texte": p["texte"], "citation": p.get("citation")} for p in decoupage["pistes"]]},
        "choix": {"retour_aux_regles": choix["plan_b"], "essais": choix.get("essais"),
                  "deuxieme_essai": choix.get("deuxieme_essai"), "detail": choix.get("detail"),
                  "etiquettes_changees": choix.get("etiquettes_changees", 0)},
        "cartes": [{"code": p["code"], "titre": p["titre"], "domaine": p["domaine"],
                    "famille": APP["FAMILLES"].get(p["domaine"]), "etiquette": e[0], "explication": x}
                   for p, e, x in cinq],
        "specialisation_formulaire": profil["specialisation"],
        "domaine_specialisation": domaine,
        "temps": temps,
        "appels": COMPTEUR["appels"] - appels_avant,
    })
    return sortie


def evaluer(profils, passages, dossier=DOSSIER_RESULTATS):
    """Fait les passages manquants. Renvoie (faits, déjà là, arrêt ou None)."""
    Path(dossier).mkdir(parents=True, exist_ok=True)
    faits, deja = 0, 0
    for profil_doc in profils:
        for passage in range(1, passages + 1):
            chemin = fichier_passage(profil_doc["numero"], passage, dossier)
            if chemin.exists():
                deja += 1
                continue
            vider_caches()
            try:
                resultat = parcours(profil_doc)
            except PlafondAtteint as arret:
                return faits, deja, f"{arret} : arrêt avant le profil {profil_doc['numero']}, passage {passage}"
            resultat = {"numero": profil_doc["numero"], "passage": passage,
                        "date": datetime.datetime.now().isoformat(timespec="seconds"),
                        "modele": llm.MODELE, **resultat}
            chemin.write_text(json.dumps(resultat, ensure_ascii=False, indent=2), encoding="utf-8")
            faits += 1
            cartes = ", ".join(c["titre"] for c in resultat["cartes"]) or "(aucune)"
            print(f"  profil {profil_doc['numero']}, passage {passage} : {resultat['appels']} appel(s), "
                  f"{resultat['temps']['total']:.1f} s, "
                  f"clarification {(resultat['clarification'] or {}).get('statut')}, "
                  f"{'RÈGLES' if (resultat['choix'] or {}).get('retour_aux_regles') else 'modèle'} : {cartes}")
    return faits, deja, None


def principal():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--profils", help="numéros séparés par des virgules (par défaut : les 30)")
    parser.add_argument("--passages", type=int, default=PASSAGES_PAR_DEFAUT)
    parser.add_argument("--plafond", type=int, default=PLAFOND_PAR_DEFAUT, help="nombre maximal d'appels au modèle")
    parser.add_argument("--dossier", default=str(DOSSIER_RESULTATS))
    args = parser.parse_args()
    profils = lire_profils()
    if args.profils:
        voulus = [n.strip() for n in args.profils.split(",")]
        inconnus = [n for n in voulus if n not in {p["numero"] for p in profils}]
        if inconnus:
            sys.exit(f"Profils inconnus : {', '.join(inconnus)}")
        profils = sorted((p for p in profils if p["numero"] in voulus), key=lambda p: voulus.index(p["numero"]))
    COMPTEUR["plafond"] = args.plafond
    llm.demander = demander_compte
    print(f"{len(profils)} profil(s), {args.passages} passage(s) chacun ; plafond : {args.plafond} appels. "
          "Environ 3 appels par passage (clarification, découpage, choix final ; 4 avec un 2e essai).")
    recherche.charger_modele()  # avant les mesures de temps : le premier chargement est long
    faits, deja, arret = evaluer(profils, args.passages, args.dossier)
    print(f"Passages faits : {faits} ; déjà enregistrés (non refaits) : {deja} ; appels : {COMPTEUR['appels']}.")
    if arret:
        print(f"ARRÊT : {arret}. Relancer la même commande pour reprendre.")
        sys.exit(2)


if __name__ == "__main__":
    principal()
