"""Rejoue les profils de développement en suivant le même parcours que l'application.

Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser
pour l'évaluation finale.

Parcours, pour chaque profil (le même que app.py, avec les fonctions existantes) :
1. découpage par llm.decouper_profil (1 vrai appel par profil et par répétition,
   SANS le cache de l'application) ; la réponse brute, le fournisseur, les pistes
   acceptées et rejetées et l'usage du plan B sont notés ;
2. les 20 candidates (recherche.analyser_profil) ;
3. le choix final des 5 professions par le modèle (llm.choisir_final, 1 vrai appel de plus,
   SANS cache), avec une explication pour chacune ; si sa réponse est inutilisable,
   les règles d'affichage (choisir_resultats, lue dans app.py sans le modifier).
   Les 5 professions des règles sont aussi notées, pour comparer.

Le rapport est écrit en Markdown dans profils_dev/ (avec un fichier .json des réponses brutes).

Utilisation, dans le dossier du projet :
    python profils_dev/rejouer.py                          -> les 10 profils, 1 fois (20 appels)
    python profils_dev/rejouer.py --profil 7 --repetitions 2   -> profil 7, 2 fois (4 appels)
    python profils_dev/rejouer.py --avec-longs --plafond 26     -> les 10 profils et les 2 longs (lot 4c)
    python profils_dev/rejouer.py --preferences --plafond 25    -> 5 profils sans et avec préférences (lot 4d)

Plafond (--plafond N) : si le plafond est trop bas pour 3 appels par profil (découpage, choix final
et 2e essai), le script refuse de démarrer. Le plafond ne bloque donc jamais un 2e essai.
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

import llm  # noqa: E402
import recherche  # noqa: E402
from tester_decoupage import charger_choix_de_app  # noqa: E402  (lit app.py sans lancer Streamlit)

APP = charger_choix_de_app()
FICHIER_CARTES = ICI / "cartes_navigateur_2026-11-23.json"


class ArretPlafond(BaseException):
    pass


COMPTEUR = {"appels": 0, "plafond": None, "bloques": 0, "reponses_choix": [], "profil": None}
_vrai_demander = llm.demander
_CONSIGNES_CHOIX = (RACINE / "prompts" / "choix_final.md").read_text(encoding="utf-8")


def demander_compte(messages, *args, **kwargs):
    """llm.demander avec un compteur. Garde chaque réponse du choix final (même refusée), pour la mesure.

    Si le plafond était atteint (il ne l'est jamais : principal() vérifie avant), l'appel est refusé
    par une exception qui arrête tout le script (BaseException : llm.py ne l'attrape pas).
    """
    if COMPTEUR["plafond"] is not None and COMPTEUR["appels"] >= COMPTEUR["plafond"]:
        COMPTEUR["bloques"] += 1
        raise ArretPlafond("plafond d'appels atteint : arrêt, aucun profil laissé sans 2e essai")
    COMPTEUR["appels"] += 1
    reponse = _vrai_demander(messages, *args, **kwargs)
    if messages[0]["content"] == _CONSIGNES_CHOIX:
        COMPTEUR["reponses_choix"].append((COMPTEUR["profil"], reponse["texte"]))
    return reponse


def profil_application(p):
    """Le profil sous la forme que construit app.py (construire_profil)."""
    return {
        "interets": (p["interets"] or "").strip(),
        "experiences": (p["experiences"] or "").strip(),
        "competences": list(p["competences"]),
        "a_eviter": (p["ne_veut_pas"] or "").strip(),
    }


def morceau_competences(profil):
    """Même texte que morceau_competences() dans app.py."""
    if not profil["competences"]:
        return ()
    return ("Mes compétences : " + ", ".join(profil["competences"]),)


def diagnostic_pistes(texte, profil):
    """Pour chaque piste de la réponse brute : citation acceptée ou non, et les mots qui manquent."""
    try:
        donnees = json.loads(texte.strip().removeprefix("```json").removesuffix("```"))
        pistes = donnees.get("pistes") or []
    except Exception:
        return None
    phrases = llm.phrases_citables(profil)
    lignes = []
    for piste in pistes:
        if not isinstance(piste, dict):
            lignes.append({"texte": str(piste), "citation": "", "acceptee": False, "manquants": []})
            continue
        citation = piste.get("citation") if isinstance(piste.get("citation"), str) else ""
        acceptee = llm.citation_trouvee(citation, profil)
        manquants = []
        if not acceptee:  # seulement pour les citations rejetées : quels mots bloquent ?
            importants = llm.mots_importants(citation)
            manquants = min((sorted(importants - ph) for ph in phrases), key=len, default=sorted(importants))
        lignes.append(
            {
                "texte": piste.get("texte", ""),
                "citation": citation,
                "source": piste.get("source", ""),
                "acceptee": acceptee,
                "manquants": manquants,
            }
        )
    return lignes


def decouper(profil):
    """Appelle directement llm.decouper_profil, SANS le cache de l'application.

    Chaque répétition fait donc un vrai appel au modèle : les mesures restent honnêtes.
    """
    d = llm.decouper_profil(profil)
    brut = None
    if d.get("brut") is not None:
        brut = {k: d.get(k) for k in ("fournisseur", "fin", "jetons_total", "secondes")}
        brut["texte"] = d["brut"]
    return {
        **d,
        "erreur": d.get("detail") if d.get("plan_b") else None,
        "brut": brut,
        "diagnostic": diagnostic_pistes(d["brut"], profil) if brut else None,
    }


def bloc_du_lien(profession, decoupage):
    """D'où vient la ligne « Liée à ce que tu as écrit » de la carte."""
    morceau = profession["morceau"]
    if morceau.startswith("Mes compétences"):
        return "bloc des compétences (sans « D'après »)"
    for piste in decoupage["pistes"]:
        if piste["texte"] == morceau:
            if decoupage["methode"] == "phrases":
                return f"phrase ({piste['source']})"
            return f"piste ({piste['source'] or '?'}) d'après « {piste['citation']} »"
    return "?"


def rejouer_un(p):
    profil = profil_application(p)
    decoupage = decouper(profil)
    morceaux = [piste["texte"] for piste in decoupage["pistes"]]
    analyse = recherche.analyser_profil(morceaux, list(morceau_competences(profil)), n=20)
    domaine = APP["SPECIALISATION_VERS_DOMAINE"].get(p["specialisation"])
    regles = APP["choisir_resultats"](analyse, domaine)
    # Choix final, comme app.resultats_finaux, mais sans le cache de l'application.
    fiches = [llm.fiche_candidate(c, APP["FAMILLES"].get(c["domaine"], "?"), APP["PREFIXE_COMPETENCES"])
              for c in analyse["candidates"]]
    choix = llm.choisir_final(decoupage, p["specialisation"], domaine, p["annee"], fiches, profil=profil)
    explications = {}
    if choix["plan_b"]:
        choisies = regles
    else:
        par_code = {c["code"]: c for c in analyse["candidates"]}
        etiquettes = {e[0]: e for e in (APP["PROCHE"], APP["SPECIALISATION"], APP["PISTE"])}
        ordre = [APP["PROCHE"], APP["SPECIALISATION"], APP["PISTE"]]
        choisies = sorted(((par_code[c["code"]], etiquettes[c["etiquette"]]) for c in choix["choix"]),
                          key=lambda x: ordre.index(x[1]))
        explications = {c["code"]: c["explication"] for c in choix["choix"]}
    return {"profil": p, "decoupage": decoupage, "analyse": analyse, "choisies": choisies,
            "choisies_regles": regles, "choix": choix, "explications": explications}


def comparer_navigateur(numero, choisies):
    if not FICHIER_CARTES.exists():
        return None
    cartes = json.loads(FICHIER_CARTES.read_text(encoding="utf-8"))["cartes"].get(str(numero))
    if not cartes:
        return None
    codes = [p["code"] for p, _ in choisies]
    return {
        "navigateur": cartes,
        "rejeu": codes,
        "meme_ordre": codes == cartes,
        "memes_professions": set(codes) == set(cartes),
        "seulement_navigateur": [c for c in cartes if c not in codes],
        "seulement_rejeu": [c for c in codes if c not in cartes],
    }


def titres_par_code():
    return {p["code"]: p["titre"] for p in recherche._lire_professions()}


def rapport(resultats, titre):
    titres = titres_par_code()
    l = [f"# {titre}", "",
         "> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**",
         "", f"Modèle demandé : `{llm.MODELE}`, température 0. Généré par `profils_dev/rejouer.py`.", ""]
    for r in resultats:
        p, d = r["profil"], r["decoupage"]
        brut = d["brut"] or {}
        l += [f"## Profil {p['numero']} : {p['nom']} (répétition {r['repetition']})", ""]
        l += [f"- Spécialisation : {p['specialisation']}",
              f"- Découpage : **{d['methode']}**" + (f" (plan B : {d['erreur']})" if d["erreur"] else ""),
              f"- Plan B utilisé : {'oui' if d.get('plan_b') else 'non'}",
              f"- Fournisseur : {brut.get('fournisseur')} ; "
              f"fin : {brut.get('fin')} ; jetons : {brut.get('jetons_total')} ; "
              f"temps : {(brut.get('secondes') or 0):.2f} s", ""]
        # Quatre accents graves : la réponse du modèle contient souvent elle-même un bloc ```json.
        l += ["**Réponse brute du modèle :**", "", "````", (brut.get("texte") or "(aucune)").strip(), "````", ""]
        if d["diagnostic"] is not None:
            l += ["**Vérification de chaque piste de la réponse brute :**", "",
                  "| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |",
                  "|---|---|---|---|---|"]
            for x in d["diagnostic"]:
                l.append(f"| {x['texte']} | {x['citation']} | {x.get('source', '')} | "
                         f"{'oui' if x['acceptee'] else '**non**'} | {', '.join(x['manquants']) or '-'} |")
            l.append("")
        l += [f"**Pistes rejetées par llm.py : {len(d['rejetees'])}**", ""]
        l += [f"- {x['texte']} : « {x.get('citation', '')} » ({x['raison']})" for x in d["rejetees"]]
        if d["rejetees"]:
            l.append("")
        l += ["**Pistes utilisées par la recherche :**", ""]
        l += [f"- {x['texte']} ({x['source']}) : « {x['citation']} »" for x in d["pistes"]] or ["- (aucune)"]
        l += ["", "**20 candidates :**", ""]
        l += [f"{i}. {c['titre']} ({c['code']}, {c['domaine']}) : {c['origine']}, « {c['morceau']} »"
              for i, c in enumerate(r["analyse"]["candidates"], 1)]
        ch = r["choix"]
        l += ["", f"**Choix final par le modèle :** {'règles d’affichage (plan B : ' + str(ch['detail']) + ')' if ch['plan_b'] else 'accepté'} ; "
              f"fournisseur : {ch.get('fournisseur')} ; jetons : {ch.get('jetons_total')} ; temps : {(ch.get('secondes') or 0):.2f} s ; "
              f"essais : {ch.get('essais')}" + (f" (1er échec : {ch.get('detail_premier_essai')})" if ch.get('deuxieme_essai') else "")
              + f" ; étiquettes « Dans ta spécialisation » changées en « Proche » : {ch.get('etiquettes_changees', 0)}",
              "", "````", (ch.get("brut") or "(aucune)").strip(), "````"]
        l += ["", "**5 professions affichées :**", "", "| # | Étiquette | Profession | Domaine | Lien | Pourquoi |", "|---|---|---|---|---|---|"]
        for i, (prof, (etiquette, _)) in enumerate(r["choisies"], 1):
            l.append(f"| {i} | {etiquette} | {prof['titre']} ({prof['code']}) | {prof['domaine']} | "
                     f"{bloc_du_lien(prof, d)} | {r['explications'].get(prof['code'], '-')} |")
        l += ["", "**Pour comparer, les 5 des règles d'affichage :** " + " ; ".join(
            f"{e[0]} : {prof['titre']}" for prof, e in r["choisies_regles"])]
        comp = comparer_navigateur(p["numero"], r["choisies"])
        if comp:
            l += ["", f"**Comparaison avec le navigateur :** mêmes 5 professions : "
                  f"{'oui' if comp['memes_professions'] else 'non'} ; même ordre : {'oui' if comp['meme_ordre'] else 'non'}."]
            if comp["seulement_navigateur"]:
                l.append("- Seulement dans le navigateur : " + " ; ".join(titres.get(c, c) for c in comp["seulement_navigateur"]))
            if comp["seulement_rejeu"]:
                l.append("- Seulement dans le rejeu : " + " ; ".join(titres.get(c, c) for c in comp["seulement_rejeu"]))
        l.append("")
    return "\n".join(l)


def mesures(resultats):
    """Les chiffres du lot 4c2 : règles, 2es essais, citations des explications, longueur, compétences."""
    regles = [r["profil"]["numero"] for r in resultats if r["choix"]["plan_b"]]
    deuxiemes = [r["profil"]["numero"] for r in resultats if r["choix"].get("deuxieme_essai")]
    pistes = [x for r in resultats for x in r["decoupage"]["pistes"]]
    coupees = [x["citation"] for x in pistes if llm.finit_par_petit_mot(x["citation"])]
    explications = [(r, x) for r in resultats for x in r["choix"]["choix"]]
    refusees_affichees = [x["explication"] for r, x in explications
                          if not llm.verifier_citation_explication(x["explication"], profil_application(r["profil"]))[0]]
    plus_35 = [x["explication"] for _r, x in explications if len(x["explication"].split()) > 35]
    plan_b_decoupage = [r["profil"]["numero"] for r in resultats if r["decoupage"].get("plan_b")]
    # Toutes les réponses brutes du choix final (essais refusés compris), classées par raison de refus.
    par_profil = {r["profil"]["numero"]: profil_application(r["profil"]) for r in resultats}
    raisons = {"sans citation": 0, "introuvable": 0, "compétence non cochée": 0}
    nombre_toutes = 0
    for numero, texte in COMPTEUR["reponses_choix"]:
        try:
            choix = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", texte.strip()))["choix"]
        except Exception:
            continue
        profil = par_profil[numero]
        for c in choix:
            nombre_toutes += 1
            ok, raison = llm.verifier_citation_explication(str(c.get("explication", "")), profil)
            if not ok:
                raisons[raison.split(" :")[0]] += 1
    l = ["## Mesures du lot 4c2", "",
         f"- Retours aux règles (choix final) : {len(regles)} sur {len(resultats)} {regles or ''}",
         f"- Deuxièmes essais : {len(deuxiemes)} {deuxiemes or ''}",
         f"- Plan B du découpage : {len(plan_b_decoupage)} {plan_b_decoupage or ''}",
         f"- Citations du découpage qui finissent par un petit mot : {len(coupees)} sur {len(pistes)} {coupees or ''}",
         f"- Explications affichées dont la citation est refusée par la vérification : {len(refusees_affichees)} sur {len(explications)}",
         f"- Sur les {nombre_toutes} explications de TOUTES les réponses reçues (essais refusés compris) :",
         f"  - sans citation : {raisons['sans citation']} ; citation introuvable : {raisons['introuvable']} ; "
         f"compétence non cochée : {raisons['compétence non cochée']}",
         f"- Explications affichées de plus de 35 mots : {len(plus_35)} sur {len(explications)}",
         f"- Appels faits : {COMPTEUR['appels']} ; appels bloqués par le plafond : {COMPTEUR['bloques']}", ""]
    return "\n".join(l)


def stabilite(profils, resultats):
    """Résumé : les répétitions d'un même profil donnent-elles la même chose ?"""
    l = ["## Stabilité entre les répétitions", "",
         "| Profil | Répétitions | Réponses brutes différentes | Découpages (pistes) différents | Jeux de 5 cartes différents | Fournisseurs | Plan B |",
         "|---|---|---|---|---|---|---|"]
    for p in profils:
        rs = [r for r in resultats if r["profil"]["numero"] == p["numero"]]
        bruts = {(r["decoupage"]["brut"] or {}).get("texte") for r in rs}
        pistes = {json.dumps(r["decoupage"]["pistes"], ensure_ascii=False, sort_keys=True) for r in rs}
        cartes = {tuple(c["code"] for c, _ in r["choisies"]) for r in rs}
        fournisseurs = [str((r["decoupage"]["brut"] or {}).get("fournisseur")) for r in rs]
        plan_b = sum(bool(r["decoupage"].get("plan_b")) for r in rs)
        l.append(f"| {p['numero']} | {len(rs)} | {len(bruts)} | {len(pistes)} | {len(cartes)} | "
                 f"{', '.join(fournisseurs)} | {plan_b} |")
    l.append("")
    return "\n".join(l)


# ---------- Lot 4d : préférences de travail (comparaison sans / avec) ----------
FICHIER_PREFERENCES = ICI / "preferences_ajoutees.json"
# Mots qui décrivent comment se déroule un travail (conditions de travail). Liste maison, approximative :
# chaque mention trouvée est listée dans le rapport pour être relue à la main.
MOTS_CONDITIONS = [
    "télétravail", "à distance", "hybride", "au bureau", "sur le terrain", "horaire", "rythme", "stress",
    "stable", "stabilité", "prévisible", "dynamique", "rapide", "flexib", "équilibre", "autonomie", "autonome",
    "déplacement", "voyag", "soir", "fin de semaine", "fins de semaine", "temps plein", "temps partiel",
    "rémunér", "salaire", "bien payé", "évolution", "carrière",
]
# Mots en « -ent » qui ne sont pas des verbes au pluriel.
PAS_DES_VERBES = {"souvent", "présent", "client", "agent", "différent", "urgent", "argent", "talent", "parent",
                  "comment", "ent", "pertinent", "permanent", "récent", "excellent", "évident", "fréquent",
                  "équivalent", "établissement", "environnement", "tient", "vient", "maintient", "obtient",
                  "soient"}  # « soient » : souvent « que les produits soient », pas le verbe de « ce métier »


def mentions_conditions(explication):
    """Mots de conditions de travail dans la partie écrite par le modèle (la citation de l'étudiant,
    au début, n'est pas comptée : « DJ pour les soirées » n'est pas une condition de travail)."""
    citation = llm.citation_explication(explication)
    texte = explication.lower()
    if citation:
        texte = texte.split(citation.lower(), 1)[-1]
    return [m for m in MOTS_CONDITIONS if m in texte]


def verbes_pluriel(explication):
    """Les mots en « -ent » (sauf « -ment » et PAS_DES_VERBES) dans la phrase qui suit « ce métier »."""
    m = re.search(r"ce métier\s+(.*)", explication, flags=re.IGNORECASE | re.DOTALL)
    if not m:
        return []
    mots = re.findall(r"[a-zàâçéèêëîïôûùüÿœ]+", m.group(1).lower())
    return [w for w in mots if w.endswith("ent") and not w.endswith("ment") and w not in PAS_DES_VERBES]


def comparer_preferences(plafond):
    """5 profils : 1 découpage (gardé), puis le choix final sans puis avec les préférences ajoutées."""
    profils = {str(p["numero"]): p for p in json.loads((ICI / "profils.json").read_text(encoding="utf-8"))["profils"]}
    ajoutees = json.loads(FICHIER_PREFERENCES.read_text(encoding="utf-8"))["preferences"]
    maximum = 5 * len(ajoutees)  # découpage + 2 choix finaux, chacun avec un 2e essai possible
    if plafond is None or plafond < maximum:
        sys.exit(f"Il faut --plafond {maximum} au moins (jusqu'à {maximum} appels). Rien n'a été envoyé.")
    COMPTEUR["plafond"] = plafond
    llm.demander = demander_compte
    print(f"{3 * len(ajoutees)} à {maximum} appel(s) au modèle de langage vont être faits.")
    recherche.charger_modele()
    lignes, changes, comparables, retours = [], 0, 0, 0
    bilan = {nom: {"explications": 0, "conditions": 0, "hors_description": 0, "pluriel": 0} for nom in ("sans", "avec")}
    details = []
    for numero, preferences in ajoutees.items():
        p = profils[numero]
        profil = profil_application(p)
        COMPTEUR["profil"] = p["numero"]
        decoupage = decouper(profil)
        analyse = recherche.analyser_profil([x["texte"] for x in decoupage["pistes"]],
                                            list(morceau_competences(profil)), n=20)
        domaine = APP["SPECIALISATION_VERS_DOMAINE"].get(p["specialisation"])
        fiches = [llm.fiche_candidate(c, APP["FAMILLES"].get(c["domaine"], "?"), APP["PREFIXE_COMPETENCES"])
                  for c in analyse["candidates"]]
        par_code = {c["code"]: c for c in analyse["candidates"]}
        tours = {}
        for nom, prefs in (("sans", None), ("avec", preferences)):
            ch = llm.choisir_final(decoupage, p["specialisation"], domaine, p["annee"], fiches,
                                   profil=profil, preferences=prefs)
            tours[nom] = ch
            retours += ch["plan_b"]
            for c in ch["choix"]:
                b = bilan[nom]
                b["explications"] += 1
                mots = mentions_conditions(c["explication"])
                enonce = (par_code[c["code"]].get("enonce") or "").lower()
                absents = [m for m in mots if m not in enonce]
                pluriel = verbes_pluriel(c["explication"])
                b["conditions"] += bool(mots)
                b["hors_description"] += bool(absents)
                b["pluriel"] += bool(pluriel)
                if mots or pluriel:
                    details.append(f"- profil {numero}, {nom} préférences, {par_code[c['code']]['titre']} : "
                                   f"« {c['explication']} »"
                                   + (f" ; conditions : {', '.join(mots)}" if mots else "")
                                   + (f" (absentes de la description : {', '.join(absents)})" if absents else "")
                                   + (f" ; pluriel : {', '.join(pluriel)}" if pluriel else ""))
        codes = {nom: [c["code"] for c in ch["choix"]] for nom, ch in tours.items()}
        comparable = not tours["sans"]["plan_b"] and not tours["avec"]["plan_b"]  # deux réponses du modèle
        change = comparable and set(codes["sans"]) != set(codes["avec"])
        changes += change
        comparables += comparable
        lignes += [f"## Profil {numero} : {p['nom']} ({p['specialisation']})", "",
                   "Préférences ajoutées : " + "; ".join(f"{a} : {b}" for a, b in llm.preferences_donnees(preferences)), ""]
        for nom, ch in tours.items():
            etat = "règles (" + str(ch["detail"]) + ")" if ch["plan_b"] else f"modèle, {ch['essais']} essai(s)"
            lignes += [f"**{nom.capitalize()} préférences** ({etat}) :", ""]
            lignes += [f"- {c['etiquette']} : {par_code[c['code']]['titre']} ({c['code']}) : {c['explication']}"
                       for c in ch["choix"]] or ["- (règles d'affichage, sans explication)"]
            lignes.append("")
        lignes += [f"**Les 5 professions changent : {'oui' if change else 'non'}**"
                   + (f" (retirées : {', '.join(par_code[c]['titre'] for c in codes['sans'] if c not in codes['avec'])} ; "
                      f"ajoutées : {', '.join(par_code[c]['titre'] for c in codes['avec'] if c not in codes['sans'])})"
                      if change else ""), ""]
        print(f"  profil {numero} : sans {'règles' if tours['sans']['plan_b'] else 'modèle'} "
              f"({tours['sans']['essais']} essai), avec {'règles' if tours['avec']['plan_b'] else 'modèle'} "
              f"({tours['avec']['essais']} essai), 5 professions changent : {change}")
    resume = ["## Mesures du lot 4d", "",
              f"- Profils dont les 5 professions changent avec les préférences : {changes} sur {comparables} "
              f"(seulement les profils où les deux choix viennent du modèle)",
              f"- Retours aux règles : {retours} sur {2 * len(ajoutees)} choix finaux",
              *[f"- {nom.capitalize()} préférences : conditions de travail dans {b['conditions']} explication(s) sur "
                f"{b['explications']}, dont {b['hors_description']} avec un mot absent de la description ; "
                f"verbe au pluriel après « ce métier » : {b['pluriel']}" for nom, b in bilan.items()],
              f"- Appels faits : {COMPTEUR['appels']} ; appels bloqués par le plafond : {COMPTEUR['bloques']}", "",
              "Comptes automatiques par mots-clés : chaque cas est listé ci-dessous pour être relu.", ""]
    jour = datetime.date.today().isoformat()
    base = ICI / f"rejeu_{jour}_preferences"
    numero_fichier = 2
    while base.with_suffix(".md").exists():
        base = ICI / f"rejeu_{jour}_preferences_{numero_fichier}"
        numero_fichier += 1
    texte = "\n".join([f"# Rejeu du {jour} : 5 profils, sans et avec préférences de travail", "",
                       "> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**",
                       "", *resume, "### Cas relevés", "", *(details or ["- (aucun)"]), "", *lignes])
    base.with_suffix(".md").write_text(texte, encoding="utf-8")
    print("\n".join(resume))
    print(f"Rapport : {base.with_suffix('.md').relative_to(RACINE)}")


def principal():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--profil", type=int, help="numéro du profil (par défaut : tous)")
    parser.add_argument("--repetitions", type=int, default=1, help="nombre de répétitions (par défaut : 1)")
    parser.add_argument("--avec-longs", action="store_true", help="ajoute les 2 profils longs (profils_longs.json)")
    parser.add_argument("--plafond", type=int, help="nombre maximal d'appels au modèle")
    parser.add_argument("--preferences", action="store_true",
                        help="lot 4d : 5 profils de preferences_ajoutees.json, choix final sans puis avec préférences")
    args = parser.parse_args()
    if args.preferences:
        comparer_preferences(args.plafond)
        return

    profils = json.loads((ICI / "profils.json").read_text(encoding="utf-8"))["profils"]
    if args.avec_longs:
        profils += json.loads((ICI / "profils_longs.json").read_text(encoding="utf-8"))["profils"]
    maximum = 3 * len(profils) * args.repetitions
    if args.plafond:
        if args.plafond < maximum:
            sys.exit(f"Plafond de {args.plafond} appels trop bas : il en faut jusqu'à {maximum} "
                     "(3 par profil). Rien n'a été envoyé.")
        COMPTEUR["plafond"] = args.plafond
    llm.demander = demander_compte
    if args.profil:
        profils = [p for p in profils if p["numero"] == args.profil]
        if not profils:
            sys.exit(f"Profil {args.profil} introuvable.")
    print(f"{2 * len(profils) * args.repetitions} à {3 * len(profils) * args.repetitions} appel(s) au modèle "
          "de langage vont être faits (découpage, choix final, et 2e essai du choix final si besoin).")

    recherche.charger_modele()
    resultats = []
    for repetition in range(1, args.repetitions + 1):
        for p in profils:
            COMPTEUR["profil"] = p["numero"]
            r = rejouer_un(p)
            r["repetition"] = repetition
            resultats.append(r)
            d = r["decoupage"]
            comp = comparer_navigateur(p["numero"], r["choisies"]) or {}
            print(f"  profil {p['numero']} (rép. {repetition}) : {d['methode']}, "
                  f"fournisseur {(d['brut'] or {}).get('fournisseur')}, "
                  f"choix final : {'RÈGLES (' + str(r['choix']['detail']) + ')' if r['choix']['plan_b'] else 'modèle'}"
                  f" en {r['choix'].get('essais')} essai(s), étiquettes changées : {r['choix'].get('etiquettes_changees', 0)}, "
                  f"mêmes 5 que le navigateur : {comp.get('memes_professions')}")

    jour = datetime.date.today().isoformat()
    cible = f"profil{args.profil}" if args.profil else ("tous_et_longs" if args.avec_longs else "tous")
    base = ICI / f"rejeu_{jour}_{cible}_x{args.repetitions}"
    numero = 2
    while base.with_suffix(".md").exists():  # ne jamais écraser un rapport déjà écrit
        base = ICI / f"rejeu_{jour}_{cible}_x{args.repetitions}_{numero}"
        numero += 1
    groupe = "10 profils et 2 profils longs" if args.avec_longs else "10 profils"
    titre = f"Rejeu du {jour} : {'profil ' + str(args.profil) if args.profil else groupe}, {args.repetitions} fois"
    texte = rapport(resultats, titre)
    texte = texte.replace("\n## Profil", "\n" + mesures(resultats) + "\n## Profil", 1)
    if args.repetitions > 1:
        texte = texte.replace("\n## Profil", "\n" + stabilite(profils, resultats) + "\n## Profil", 1)
    base.with_suffix(".md").write_text(texte, encoding="utf-8")
    brut = [{"numero": r["profil"]["numero"], "repetition": r["repetition"], "methode": r["decoupage"]["methode"],
             "erreur": r["decoupage"]["erreur"], "brut": r["decoupage"]["brut"],
             "pistes": r["decoupage"]["pistes"], "rejetees": r["decoupage"]["rejetees"],
             "cartes": [p["code"] for p, _ in r["choisies"]],
             "etiquettes": [e[0] for _, e in r["choisies"]],
             "cartes_regles": [p["code"] for p, _ in r["choisies_regles"]],
             "choix_plan_b": r["choix"]["plan_b"], "choix_detail": r["choix"]["detail"],
             "choix_brut": r["choix"]["brut"], "choix": r["choix"]["choix"],
             "choix_jetons": r["choix"]["jetons_total"], "choix_secondes": r["choix"]["secondes"],
             "choix_essais": r["choix"].get("essais"), "choix_deuxieme_essai": r["choix"].get("deuxieme_essai"),
             "choix_detail_premier_essai": r["choix"].get("detail_premier_essai"),
             "etiquettes_changees": r["choix"].get("etiquettes_changees", 0)} for r in resultats]
    base.with_suffix(".json").write_text(json.dumps(brut, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.repetitions > 1:
        print(stabilite(profils, resultats))
    print(mesures(resultats))
    print(f"Rapport : {base.with_suffix('.md').relative_to(RACINE)}")


if __name__ == "__main__":
    principal()
