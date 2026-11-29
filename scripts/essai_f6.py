"""Essai complémentaire F6 (protocole : evaluation/essai_f6/protocole.md). Fait de VRAIS appels.

Profils 1, 2, 3, 5 et 6, 3 passages chacun. Les réponses de l'étudiant (evaluation/essai_f6/
reponses_etudiant.md, commitées avant le lancement) entrent dans le profil comme dans l'application
(app.continuer_clarification) : réponses non vides jointes par un saut de ligne, sous « Précisions : ».
Pas de nouvelle ronde de questions (une seule ronde par session dans l'application).

Étapes, avec les fonctions de llm.py, recherche.py et app.py, sans les modifier (comme evaluer.py,
sauf la clarification, déjà faite) : découpage, recherche (20 candidates), choix final ou règles.
llm.py n'a pas de cache : celui de l'application vit dans app.py (Streamlit), jamais chargé ici.

Juge : celui du lot 8e (scripts/juger_cartes.py, même modèle, même grille, mêmes consignes). Le
profil montré au juge est celui du lot 8e, suivi de la ligne « Précisions : ». Les jugements
« avant » sont ceux de evaluation/jugements/ : jamais refaits ni modifiés.

Plafond : 200 tentatives en tout (modèle et juge, toutes relances comprises ; chaque tentative compte,
même sans réponse). Un appel qui échoue est réessayé une fois, puis l'échec est noté.

Utilisation, dans le dossier du projet :
    python scripts/essai_f6.py lancer     # passages manquants (environ 2 à 3 appels par passage)
    python scripts/essai_f6.py juger      # jugements manquants
    python scripts/essai_f6.py rapport    # evaluation/essai_f6/rapport_essai_f6.md, sans appel
    python scripts/essai_f6.py montrer    # affiche un profil et une consigne du juge, sans appel
"""

import argparse
import datetime
import json
import re
import sys
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

DOSSIER = RACINE / "evaluation" / "essai_f6"
REPONSES = DOSSIER / "reponses_etudiant.md"
DOSSIER_RESULTATS = DOSSIER / "resultats"
DOSSIER_JUGEMENTS = DOSSIER / "jugements"
COMPTEUR_CHEMIN = DOSSIER / "appels.json"
RAPPORT = DOSSIER / "rapport_essai_f6.md"
AVANT_RESULTATS = RACINE / "evaluation" / "resultats"
AVANT_JUGEMENTS = RACINE / "evaluation" / "jugements"
PROFILS_ESSAI = ("1", "2", "3", "5", "6")
PASSAGES = 3
PLAFOND = 200
LIMITE_CARACTERES = 1500


class PlafondAtteint(BaseException):
    """BaseException : llm.py attrape les Exception (plan B) ; le plafond doit tout arrêter."""


# ---------------------------------------------------------------------------
# Réponses de l'étudiant
# ---------------------------------------------------------------------------

def lire_reponses(chemin=REPONSES):
    """{numéro: [réponse 1, réponse 2]} (texte exact, sans les blancs du début et de la fin)."""
    texte = Path(chemin).read_text(encoding="utf-8")
    resultat = {}
    for bloc in texte.split("\n## Profil ")[1:]:
        numero = bloc.split("\n", 1)[0].strip()
        resultat[numero] = [r.strip() for r in re.findall(
            r"Réponse de l'étudiant :(.*?)(?=\*\*Question|\n---|\Z)", bloc, re.S)]
    return resultat


def precisions(reponses):
    """Comme app.continuer_clarification : réponses non vides, une par ligne."""
    return "\n".join(r.strip() for r in reponses if r.strip())


def verifier_reponses(reponses):
    """Liste des problèmes (vide si tout va bien) : 2 réponses par profil, 1 500 caractères au plus."""
    problemes = []
    for numero in PROFILS_ESSAI:
        liste = reponses.get(numero)
        if not liste or len(liste) != 2:
            problemes.append(f"profil {numero} : {0 if not liste else len(liste)} réponse(s) au lieu de 2")
            continue
        for i, r in enumerate(liste, start=1):
            if not r:
                problemes.append(f"profil {numero}, question {i} : réponse vide")
            if len(r) > LIMITE_CARACTERES:
                problemes.append(f"profil {numero}, question {i} : {len(r)} caractères")
    return problemes


# ---------------------------------------------------------------------------
# Compteur commun (modèle et juge)
# ---------------------------------------------------------------------------

def lire_compteur(chemin=COMPTEUR_CHEMIN):
    if Path(chemin).exists():
        return json.loads(Path(chemin).read_text(encoding="utf-8"))
    return {"tentatives": 0, "modele": 0, "juge": 0, "echecs": [], "illisibles": 0}


def ecrire_compteur(compteur, chemin=COMPTEUR_CHEMIN):
    Path(chemin).parent.mkdir(parents=True, exist_ok=True)
    Path(chemin).write_text(json.dumps(compteur, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def tentative(compteur, sorte, fonction, plafond=PLAFOND, chemin=COMPTEUR_CHEMIN):
    """Fait l'appel ; s'il échoue (exception), le réessaie une fois. Chaque tentative compte, avant l'appel.
    Renvoie le résultat, ou relance la dernière erreur après le 2e échec (l'échec est noté)."""
    for essai in (1, 2):
        if compteur["tentatives"] >= plafond:
            raise PlafondAtteint(f"plafond de {plafond} tentatives atteint")
        compteur["tentatives"] += 1
        compteur[sorte] += 1
        ecrire_compteur(compteur, chemin)
        try:
            return fonction()
        except Exception as erreur:  # noqa: BLE001
            code = getattr(erreur, "status_code", None)
            compteur["echecs"].append({"sorte": sorte, "essai": essai, "erreur": type(erreur).__name__,
                                       "code": code, "date": datetime.datetime.now().isoformat(timespec="seconds")})
            ecrire_compteur(compteur, chemin)
            print(f"    échec ({sorte}, essai {essai}) : {type(erreur).__name__}{f', code {code}' if code else ''}",
                  flush=True)
            if essai == 2:
                raise
            time.sleep(20)


# ---------------------------------------------------------------------------
# Passages
# ---------------------------------------------------------------------------

def parcours(profil_doc, texte_precisions, app, llm, recherche, formulaire):
    """Comme evaluer.parcours, étapes 2 à 4, avec les précisions dans le profil (app.etape_clarification)."""
    profil, preferences, ecarts = formulaire(profil_doc, app)
    if texte_precisions:
        profil["precisions"] = texte_precisions
    debut = time.perf_counter()
    temps = {}

    t = time.perf_counter()
    if not profil["interets"] and not profil["experiences"] and not profil.get("precisions"):  # app.decouper
        decoupage = {"pistes": [], "rejetees": [], "a_eviter": [], "methode": "aucune", "plan_b": False, "message": None}
    else:
        decoupage = llm.decouper_profil(profil)
    temps["decoupage"] = time.perf_counter() - t

    t = time.perf_counter()
    fusion = ((app["PREFIXE_COMPETENCES"] + ", ".join(profil["competences"]),) if profil["competences"] else ())
    analyse = recherche.analyser_profil([p["texte"] for p in decoupage["pistes"]], list(fusion),
                                        n=app["NOMBRE_CANDIDATES"])
    temps["recherche"] = time.perf_counter() - t

    t = time.perf_counter()
    domaine = app["SPECIALISATION_VERS_DOMAINE"].get(profil["specialisation"])
    candidates = analyse["candidates"]
    fiches = [llm.fiche_candidate(c, app["FAMILLES"].get(c["domaine"], "?"), app["PREFIXE_COMPETENCES"])
              for c in candidates]
    choix = llm.choisir_final(decoupage, profil["specialisation"], domaine, profil["annee"], fiches,
                              profil=profil, preferences=preferences)
    temps["choix_final"] = time.perf_counter() - t
    par_code = {c["code"]: c for c in candidates}
    etiquettes = {e[0]: e for e in (app["PROCHE"], app["SPECIALISATION"], app["PISTE"])}
    ordre = [app["PROCHE"], app["SPECIALISATION"], app["PISTE"]]
    if choix["plan_b"]:
        cinq = [(p, e, None) for p, e in app["choisir_resultats"](analyse, domaine)]
    else:
        cinq = sorted(((par_code[c["code"]], etiquettes[c["etiquette"]], c["explication"]) for c in choix["choix"]),
                      key=lambda r: ordre.index(r[1]))
    temps["total"] = time.perf_counter() - debut
    return {
        "ecarts_formulaire": ecarts,
        "precisions": texte_precisions,
        "decoupage": {"methode": decoupage["methode"], "plan_b": decoupage.get("plan_b", False),
                      "detail": decoupage.get("detail"),
                      "pistes": [{"texte": p["texte"], "citation": p.get("citation"), "source": p.get("source")}
                                 for p in decoupage["pistes"]]},
        "candidates": [c["code"] for c in candidates],
        "choix": {"retour_aux_regles": choix["plan_b"], "essais": choix.get("essais"),
                  "deuxieme_essai": choix.get("deuxieme_essai"), "detail": choix.get("detail"),
                  "etiquettes_changees": choix.get("etiquettes_changees", 0)},
        "cartes": [{"code": p["code"], "titre": p["titre"], "domaine": p["domaine"],
                    "famille": app["FAMILLES"].get(p["domaine"]), "etiquette": e[0], "explication": x}
                   for p, e, x in cinq],
        "specialisation_formulaire": profil["specialisation"],
        "temps": temps,
    }


def lancer(plafond=PLAFOND):
    import llm
    import recherche
    from evaluation_commune import charger_app, formulaire, lire_profils

    reponses = lire_reponses()
    problemes = verifier_reponses(reponses)
    if problemes:
        sys.exit("Réponses incomplètes : " + " ; ".join(problemes))
    app = charger_app()
    profils = {p["numero"]: p for p in lire_profils()}
    compteur = lire_compteur()
    vrai_demander = llm.demander

    def demander_compte(*args, **kwargs):
        return tentative(compteur, "modele", lambda: vrai_demander(*args, **kwargs), plafond)

    llm.demander = demander_compte
    recherche.charger_modele()
    DOSSIER_RESULTATS.mkdir(parents=True, exist_ok=True)
    for numero in PROFILS_ESSAI:
        texte = precisions(reponses[numero])
        for passage in range(1, PASSAGES + 1):
            chemin = DOSSIER_RESULTATS / f"profil_{numero}_passage_{passage}.json"
            if chemin.exists():
                continue
            avant = compteur["modele"]
            try:
                sortie = parcours(profils[numero], texte, app, llm, recherche, formulaire)
            except PlafondAtteint as arret:
                print(f"ARRÊT : {arret}, avant le profil {numero}, passage {passage}.")
                return compteur
            sortie = {"numero": numero, "passage": passage, "date": datetime.datetime.now().isoformat(timespec="seconds"),
                      "modele": llm.MODELE, **sortie, "appels": compteur["modele"] - avant}
            chemin.write_text(json.dumps(sortie, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"  profil {numero}, passage {passage} : {sortie['appels']} appel(s), "
                  f"{sortie['temps']['total']:.1f} s, "
                  f"{'RÈGLES' if sortie['choix']['retour_aux_regles'] else 'modèle'} : "
                  f"{', '.join(c['titre'] for c in sortie['cartes'])}", flush=True)
    return compteur


# ---------------------------------------------------------------------------
# Jugement (juge du lot 8e)
# ---------------------------------------------------------------------------

def profil_juge(profil_doc, texte_precisions):
    """Le profil montré au juge : celui du lot 8e, puis la ligne « Précisions : »."""
    import juger_cartes as jc
    texte = jc.texte_profil(profil_doc)
    return texte + (f"\nPrécisions : {texte_precisions}" if texte_precisions else "")


def avec_precisions(messages, profil_doc, texte_precisions):
    """Les messages du lot 8e, avec le bloc <profil> remplacé par le profil et ses précisions."""
    import juger_cartes as jc
    ancien = f"<profil>\n{jc.texte_profil(profil_doc)}\n</profil>"
    nouveau = f"<profil>\n{profil_juge(profil_doc, texte_precisions)}\n</profil>"
    assert ancien in messages[1]["content"]
    messages[1]["content"] = messages[1]["content"].replace(ancien, nouveau)
    return messages


def taches_apres(profils, professions, reponses):
    import juger_cartes as jc
    resultats = jc.lire_resultats(DOSSIER_RESULTATS)
    pertinence, fidelite, sans = jc.taches(resultats, profils, professions)
    faire = {}
    for cle, t in pertinence.items():
        faire[("pertinence", cle)] = (t, lambda t=t: avec_precisions(
            jc.messages_pertinence(profils[t["numero"]], professions[t["code"]]),
            profils[t["numero"]], precisions(reponses[t["numero"]])), jc.NOTES_PERTINENCE)
    for cle, t in fidelite.items():
        faire[("fidelite", cle)] = (t, lambda t=t: avec_precisions(
            jc.messages_fidelite(profils[t["numero"]], t["explication"]),
            profils[t["numero"]], precisions(reponses[t["numero"]])), jc.NOTES_FIDELITE)
    return faire, sans


def juger(plafond=PLAFOND):
    import juger_cartes as jc
    profils, professions, reponses = jc.lire_profils(), jc.lire_professions(), lire_reponses()
    DOSSIER_JUGEMENTS.mkdir(parents=True, exist_ok=True)
    compteur = lire_compteur()
    faire, _ = taches_apres(profils, professions, reponses)
    deja = {s: jc.lire_jsonl(DOSSIER_JUGEMENTS / f"{s}.jsonl") for s in ("pertinence", "fidelite")}
    restants = [(s, c) for (s, c) in faire if c not in deja[s]]
    print(f"Jugements : {len(faire)} à faire, {len(restants)} restants ; tentatives déjà faites : "
          f"{compteur['tentatives']} sur {plafond}.", flush=True)
    for sorte, cle in restants:
        tache, messages, notes = faire[(sorte, cle)]
        lu = None
        for essai in (1, 2):  # réponse illisible : un 2e essai, comme pour une erreur
            try:
                reponse = tentative(compteur, "juge", lambda: jc.appeler_openrouter(messages()), plafond)
            except PlafondAtteint as arret:
                print(f"ARRÊT : {arret}.")
                return compteur
            except Exception:  # noqa: BLE001 : 2 échecs de suite, déjà notés
                break
            lu = jc.lire_reponse(reponse.get("texte"), notes)
            if lu:
                break
            compteur["illisibles"] += 1
            compteur["echecs"].append({"sorte": "juge", "essai": essai, "erreur": "illisible", "cle": cle})
            ecrire_compteur(compteur)
        if not lu:
            print(f"  {sorte} {cle} : échec noté, pas de note.", flush=True)
            continue
        jc.ajouter(DOSSIER_JUGEMENTS / f"{sorte}.jsonl",
                   {"cle": cle, **{k: v for k, v in tache.items() if k != "explication"}, "note": lu[0],
                    "raison": lu[1], "modele_demande": jc.MODELE_JUGE, "modele": reponse.get("modele"),
                    "fournisseur": reponse.get("fournisseur"),
                    "date": datetime.datetime.now().isoformat(timespec="seconds")})
    return compteur


# ---------------------------------------------------------------------------
# Rapport (sans appel)
# ---------------------------------------------------------------------------

def _resultats(dossier):
    out = {}
    for n in PROFILS_ESSAI:
        for k in range(1, PASSAGES + 1):
            chemin = Path(dossier) / f"profil_{n}_passage_{k}.json"
            if chemin.exists():
                out[(n, k)] = json.loads(chemin.read_text(encoding="utf-8"))
    return out


def mesures(resultats, dossier_jugements):
    """Par profil : cartes pertinentes / acceptables / non pertinentes / non jugées, explications fidèles."""
    import juger_cartes as jc
    pert = jc.lire_jsonl(Path(dossier_jugements) / "pertinence.jsonl")
    fid = jc.lire_jsonl(Path(dossier_jugements) / "fidelite.jsonl")
    par_profil = {}
    for (n, k), r in resultats.items():
        m = par_profil.setdefault(n, {"pertinente": 0, "acceptable": 0, "non pertinente": 0, "non jugée": 0,
                                      "cartes": 0, "fideles": 0, "explications": 0, "fid_non_jugee": 0, "regles": 0})
        m["regles"] += bool(r["choix"]["retour_aux_regles"])
        for pos, c in enumerate(r["cartes"], start=1):
            m["cartes"] += 1
            note = pert.get(jc.cle_pertinence(n, c["code"]), {}).get("note", "non jugée")
            m[note] += 1
            if (c.get("explication") or "").strip():
                f = fid.get(jc.cle_fidelite(n, k, pos))
                if f is None:
                    m["fid_non_jugee"] += 1
                else:
                    m["explications"] += 1
                    m["fideles"] += f["note"] == "oui"
    return par_profil


def _pct(a, b):
    return f"{round(100 * a / b)} %" if b else "s. o."


def rapport(compteur=None):
    import llm
    import juger_cartes as jc
    avant, apres = _resultats(AVANT_RESULTATS), _resultats(DOSSIER_RESULTATS)
    m_av, m_ap = mesures(avant, AVANT_JUGEMENTS), mesures(apres, DOSSIER_JUGEMENTS)
    compteur = compteur or lire_compteur()
    reponses = lire_reponses()
    pert_ap = jc.lire_jsonl(DOSSIER_JUGEMENTS / "pertinence.jsonl")
    pert_av = jc.lire_jsonl(AVANT_JUGEMENTS / "pertinence.jsonl")

    L = ["# Essai F6 : rapport", "",
         f"Produit le {datetime.date.today().isoformat()} par `scripts/essai_f6.py rapport`, sans appel. "
         "Protocole : `evaluation/essai_f6/protocole.md`. Réponses de l'étudiant commitées avant le lancement "
         "(commit « Essai F6, réponses de l'étudiant (avant lancement) »).", "",
         "**Avant** : les 15 passages des profils 1, 2, 3, 5 et 6 du lot 8b (`evaluation/resultats/`), « Passer » "
         "simulé, jugés au lot 8e (`evaluation/jugements/`), ni refaits ni modifiés. **Après** : les mêmes profils, "
         "3 passages chacun, avec les réponses de l'étudiant sous « Précisions : » "
         "(`evaluation/essai_f6/resultats/`), jugés par le même juge (`anthropic/claude-sonnet-4.6`, température 0) "
         "et la même grille ; le profil montré au juge inclut les précisions.", "",
         "Chaque carte reçoit la note de sa paire (profil, profession). Dans l'après, une même profession est "
         "jugée à nouveau, car le profil montré au juge a changé.", "",
         "## 1. Cartes par profil (15 cartes par profil : 3 passages de 5 cartes)", "",
         "| Profil | Pertinentes avant | après | Acceptables avant | après | Non pertinentes avant | après | "
         "Explications fidèles avant | après | Retours aux règles avant | après |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = {s: {k: 0 for k in ("pertinente", "acceptable", "non pertinente", "non jugée", "cartes", "fideles",
                              "explications", "fid_non_jugee", "regles")} for s in ("av", "ap")}
    for n in PROFILS_ESSAI:
        a, b = m_av.get(n), m_ap.get(n)
        if not a or not b:
            continue
        for s, m in (("av", a), ("ap", b)):
            for k in tot[s]:
                tot[s][k] += m[k]
        L.append(f"| {n} | {a['pertinente']} | {b['pertinente']} | {a['acceptable']} | {b['acceptable']} | "
                 f"{a['non pertinente']} | {b['non pertinente']} | {a['fideles']} sur {a['explications']} | "
                 f"{b['fideles']} sur {b['explications']} | {a['regles']} | {b['regles']} |")
    a, b = tot["av"], tot["ap"]
    L.append(f"| **Total** | **{a['pertinente']}** | **{b['pertinente']}** | **{a['acceptable']}** | "
             f"**{b['acceptable']}** | **{a['non pertinente']}** | **{b['non pertinente']}** | "
             f"**{a['fideles']} sur {a['explications']} ({_pct(a['fideles'], a['explications'])})** | "
             f"**{b['fideles']} sur {b['explications']} ({_pct(b['fideles'], b['explications'])})** | "
             f"**{a['regles']}** | **{b['regles']}** |")
    L += ["", f"- Pertinentes ou acceptables : avant {a['pertinente'] + a['acceptable']} sur {a['cartes']} "
          f"({_pct(a['pertinente'] + a['acceptable'], a['cartes'])}), après {b['pertinente'] + b['acceptable']} "
          f"sur {b['cartes']} ({_pct(b['pertinente'] + b['acceptable'], b['cartes'])}).",
          f"- Pertinentes : avant {a['pertinente']} sur {a['cartes']} ({_pct(a['pertinente'], a['cartes'])}), "
          f"après {b['pertinente']} sur {b['cartes']} ({_pct(b['pertinente'], b['cartes'])}).",
          f"- Cartes non jugées (échec du juge) : avant {a['non jugée']}, après {b['non jugée']}. "
          f"Explications non jugées : avant {a['fid_non_jugee']}, après {b['fid_non_jugee']}. "
          "Les cartes des règles d'affichage n'ont pas d'explication."]

    # Cartes qui changent
    L += ["", "## 2. Cartes qui changent", "",
          "Comparaison passage par passage (passage 1 avant contre passage 1 après, etc.) : une carte « nouvelle » "
          "est une profession absente des 5 cartes du même passage avant.", "",
          "| Profil | Passage 1 | Passage 2 | Passage 3 | Professions distinctes avant | après | en commun |",
          "|---|---|---|---|---|---|---|"]
    total_change = 0
    for n in PROFILS_ESSAI:
        cases = []
        for k in range(1, PASSAGES + 1):
            if (n, k) in avant and (n, k) in apres:
                av = {c["code"] for c in avant[(n, k)]["cartes"]}
                ap = {c["code"] for c in apres[(n, k)]["cartes"]}
                total_change += len(ap - av)
                cases.append(f"{len(ap - av)} sur 5")
            else:
                cases.append("s. o.")
        dav = {c["code"] for k in range(1, 4) if (n, k) in avant for c in avant[(n, k)]["cartes"]}
        dap = {c["code"] for k in range(1, 4) if (n, k) in apres for c in apres[(n, k)]["cartes"]}
        L.append(f"| {n} | {' | '.join(cases)} | {len(dav)} | {len(dap)} | {len(dav & dap)} |")
    L += ["", f"**En tout : {total_change} cartes nouvelles sur {len(apres) * 5}.**"]

    # Exemples
    L += ["", "## 3. Exemples de cartes qui changent", "",
          "Pour chaque profil, le premier passage dont le choix « après » vient du modèle (pas des règles) : les "
          "professions qui sortent et celles qui entrent, avec la note du juge, et la citation (début du "
          "« Pourquoi : ») de chaque carte qui entre.", ""]
    for n in PROFILS_ESSAI:
        ks = [k for k in range(1, PASSAGES + 1) if (n, k) in avant and (n, k) in apres]
        if not ks:
            continue
        k = next((k for k in ks if not apres[(n, k)]["choix"]["retour_aux_regles"]), ks[0])
        av, ap = avant[(n, k)]["cartes"], apres[(n, k)]["cartes"]
        sortent = [c for c in av if c["code"] not in {x["code"] for x in ap}]
        entrent = [c for c in ap if c["code"] not in {x["code"] for x in av}]
        L.append(f"### Profil {n} (passage {k})")
        L.append("")
        L.append(f"Précisions : « {' / '.join(r for r in reponses[n] if r)} »")
        L.append("")
        if not entrent:
            L += [f"Aucune carte ne change au passage {k}.", ""]
            continue
        L.append("| Avant (sort) | Note avant | Après (entre) | Note après | Citation utilisée |")
        L.append("|---|---|---|---|---|")
        for i in range(max(len(sortent), len(entrent))):
            s = sortent[i] if i < len(sortent) else None
            e = entrent[i] if i < len(entrent) else None
            na = pert_av.get(jc.cle_pertinence(n, s["code"]), {}).get("note", "?") if s else ""
            nb = pert_ap.get(jc.cle_pertinence(n, e["code"]), {}).get("note", "?") if e else ""
            cit = (llm.citation_explication(e.get("explication") or "") if e else None)
            cit = f"« {cit} »" if cit else ("(règles, sans explication)" if e and not e.get("explication") else "")
            L.append(f"| {s['titre'] if s else ''} | {na} | {e['titre'] if e else ''} | {nb} | {cit} |")
        L.append("")

    # Citations venues des précisions
    nb_citations, nb_prec = 0, 0
    for (n, k), r in apres.items():
        prec = llm.normaliser(r.get("precisions") or "") if hasattr(llm, "normaliser") else None
        for c in r["cartes"]:
            cit = llm.citation_explication(c.get("explication") or "")
            if cit:
                nb_citations += 1
                if prec and llm.normaliser(cit) in prec:
                    nb_prec += 1
    pistes_prec = sum(1 for r in apres.values() for p in r["decoupage"]["pistes"]
                      if hasattr(llm, "normaliser") and p.get("citation")
                      and llm.normaliser(p["citation"]) in llm.normaliser(r.get("precisions") or ""))
    pistes_tot = sum(len(r["decoupage"]["pistes"]) for r in apres.values())
    L += ["## 4. Usage des précisions", "",
          f"- Pistes du découpage dont la citation vient des précisions : {pistes_prec} sur {pistes_tot}.",
          f"- Explications dont la citation vient des précisions : {nb_prec} sur {nb_citations}.",
          f"- Retours aux règles (choix final) : avant {a['regles']}, après {b['regles']} sur 15 passages.", ""]

    # Cartes non pertinentes venues des règles d'affichage
    regles_np = {"av": 0, "ap": 0}
    for s, res, pj in (("av", avant, pert_av), ("ap", apres, pert_ap)):
        for (n, k), r in res.items():
            if r["choix"]["retour_aux_regles"]:
                regles_np[s] += sum(pj.get(jc.cle_pertinence(n, c["code"]), {}).get("note") == "non pertinente"
                                    for c in r["cartes"])
    L.insert(L.index("## 2. Cartes qui changent") - 1,
             f"- Cartes non pertinentes venues d'un retour aux règles d'affichage : avant {regles_np['av']}, "
             f"après {regles_np['ap']}.")

    echecs = compteur.get("echecs", [])
    definitifs = sum(1 for e in echecs if e["essai"] == 2)
    L += ["## 5. Appels", "",
          f"- Tentatives : {compteur['tentatives']} sur le plafond de {PLAFOND} (modèle : {compteur['modele']}, "
          f"juge : {compteur['juge']}). Chaque tentative compte, même refusée.",
          f"- Échecs au 1er essai : {len(echecs) - definitifs} ({', '.join(sorted({str(e.get('code') or e['erreur']) for e in echecs})) or 'aucun'}) ; "
          f"échecs définitifs (après le 2e essai) : {definitifs} ; réponses illisibles du juge : "
          f"{compteur.get('illisibles', 0)}.", "",
          "## 6. Limites", "",
          "- 5 profils seulement, tous de statut « mince » : un indice, pas une preuve.",
          "- Un seul juge automatique ; au lot 8f, son accord avec un humain est modéré (kappa 0,49) et il est "
          "plus sévère que l'humain.",
          "- Les réponses ont été écrites par un seul collègue, qui avait déjà vu certaines cartes de l'évaluation "
          "(avant) : ses réponses peuvent viser, sans le vouloir, des professions déjà vues.",
          "- Les jugements de pertinence « après » se font avec un profil plus long (précisions comprises) : une "
          "même profession peut changer de note seulement parce que le juge en sait plus sur l'étudiant.",
          "- Les questions sont celles du passage 1 ; les mêmes réponses servent aux 3 passages.", ""]
    bref = ["## En bref", "",
            f"- Pertinentes ou acceptables : {a['pertinente'] + a['acceptable']} sur {a['cartes']} avant, "
            f"{b['pertinente'] + b['acceptable']} sur {b['cartes']} après.",
            f"- Pertinentes : {a['pertinente']} avant, {b['pertinente']} après ; non pertinentes : "
            f"{a['non pertinente']} avant, {b['non pertinente']} après.",
            f"- Explications fidèles : {_pct(a['fideles'], a['explications'])} avant, "
            f"{_pct(b['fideles'], b['explications'])} après.",
            f"- Cartes nouvelles : {total_change} sur {len(apres) * 5}.",
            "- Lecture : la pertinence globale ne bouge presque pas ; les cartes changent beaucoup et suivent les "
            "précisions ; la fidélité des explications baisse. Résultat présenté tel quel (voir les limites).", ""]
    i = L.index("## 1. Cartes par profil (15 cartes par profil : 3 passages de 5 cartes)")
    L[i:i] = bref
    RAPPORT.write_text("\n".join(L), encoding="utf-8")
    return tot, total_change


def principal():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=("lancer", "juger", "rapport", "montrer"))
    parser.add_argument("--plafond", type=int, default=PLAFOND)
    args = parser.parse_args()
    if args.plafond > PLAFOND:
        parser.error(f"Le plafond ne peut pas dépasser {PLAFOND}.")
    if args.action == "montrer":
        import juger_cartes as jc
        profils, reponses = jc.lire_profils(), lire_reponses()
        print("Problèmes des réponses :", verifier_reponses(reponses) or "aucun")
        for n in PROFILS_ESSAI:
            print(f"--- profil {n}, précisions ---\n{precisions(reponses[n])}\n")
        m = avec_precisions(jc.messages_pertinence(profils["1"], jc.lire_professions()["0611"]
                                                   if "0611" in jc.lire_professions()
                                                   else next(iter(jc.lire_professions().values()))),
                            profils["1"], precisions(reponses["1"]))
        print(m[1]["content"])
        return
    if args.action == "lancer":
        c = lancer(args.plafond)
        print(f"Tentatives : {c['tentatives']} (modèle {c['modele']}, juge {c['juge']}), échecs : {len(c['echecs'])}.")
    elif args.action == "juger":
        c = juger(args.plafond)
        print(f"Tentatives : {c['tentatives']} (modèle {c['modele']}, juge {c['juge']}), échecs : {len(c['echecs'])}.")
    else:
        tot, change = rapport()
        print(f"Rapport écrit : {RAPPORT.relative_to(RACINE)}. Cartes nouvelles : {change}.")


if __name__ == "__main__":
    principal()
