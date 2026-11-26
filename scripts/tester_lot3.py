"""Tests HORS LIGNE du lot 3 (choix final par le modèle). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot3.py
"""

import json
import sys
from html import escape
from pathlib import Path
from types import SimpleNamespace

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import llm  # noqa: E402

RESULTATS = []
CODES = [f"{n:05d}.00" for n in range(1, 21)]  # 20 fausses candidates
P, S, M = llm.ETIQUETTE_PROCHE, llm.ETIQUETTE_SPECIALISATION, llm.ETIQUETTE_PISTE


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def reponse(choix):
    return json.dumps({"choix": [{"code": c, "etiquette": e, "explication": x} for c, e, x in choix]},
                      ensure_ascii=False)


BON = [(CODES[0], P, "Tu as écrit « livreur 1 an »."), (CODES[1], P, "Lien avec ta piste."),
       (CODES[2], S, "Dans ta spécialisation."), (CODES[3], S, "Aussi dans ta spécialisation."),
       (CODES[4], M, "Une autre famille, liée à ta piste.")]


def rejete(texte, avec_specialisation=True):
    try:
        llm.lire_json_choix(texte, CODES, avec_specialisation)
        return False, "acceptée"
    except ValueError as e:
        return True, str(e)


def tests_verification():
    print("\nA4. Vérification de la réponse du choix final")
    choix = llm.lire_json_choix(reponse(BON), CODES)
    verifier("une réponse correcte est acceptée", len(choix) == 5 and choix[0]["explication"].startswith("Tu as écrit"))
    verifier("une réponse entourée de ```json est acceptée", len(llm.lire_json_choix("```json\n" + reponse(BON) + "\n```", CODES)) == 5)
    cas = {
        "code inconnu": reponse([("99999.00", P, "x")] + BON[1:]),
        "code en double": reponse([BON[0], BON[0]] + BON[2:]),
        "étiquette invalide": reponse([(CODES[0], "Coup de cœur", "x")] + BON[1:]),
        "explication vide": reponse([(CODES[0], P, "   ")] + BON[1:]),
        "4 choix au lieu de 5": reponse(BON[:4]),
        "6 choix au lieu de 5": reponse(BON + [(CODES[5], P, "x")]),
        "réponse illisible (pas du JSON)": "Voici mes 5 choix : 1. Comptable…",
        "JSON sans liste « choix »": '{"professions": []}',
    }
    for nom, texte in cas.items():
        ok, detail = rejete(texte)
        verifier(f"{nom} -> rejetée", ok, detail)
    ok, detail = rejete(reponse(BON), avec_specialisation=False)
    verifier("« Dans ta spécialisation » refusée quand l'étudiant n'a pas de spécialisation", ok, detail)


def tests_appel():
    print("\nA. Appel du choix final (faux client, sans réseau)")
    fiches = [{"code": c, "titre": f"Profession {c}", "description": "Fait des choses.", "domaine": "Finance",
               "famille": "Finance et comptabilité", "piste": "une piste"} for c in CODES]
    decoupage = {"pistes": [{"texte": "livraison", "citation": "livreur 1 an"}], "a_eviter": ["travail de nuit"]}
    envoyes = []
    original = llm.client_openrouter

    def faux_client(contenu=None, erreur=None):
        def create(**kwargs):
            envoyes.append(kwargs)
            if erreur:
                raise erreur
            return SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content=contenu), finish_reason="stop")],
                usage=SimpleNamespace(prompt_tokens=1, completion_tokens=1, total_tokens=2), provider="DeepInfra")
        return SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))

    try:
        llm.client_openrouter = lambda: faux_client(reponse(BON))
        r = llm.choisir_final(decoupage, "Finance", "Finance", "2e année", fiches)
        envoye = envoyes[-1]
        texte = envoye["messages"][1]["content"]
        verifier("choix accepté, pas de plan B", not r["plan_b"] and len(r["choix"]) == 5)
        verifier("même réglage : température 0, seed, fournisseur fixe, data_collection deny",
                 envoye["temperature"] == 0 and envoye["seed"] == llm.SEED
                 and envoye["extra_body"] == llm.PREFERENCE_FOURNISSEUR)
        verifier("le modèle reçoit pistes, citations, refus, spécialisation, année et 20 candidates",
                 "livreur 1 an" in texte and "travail de nuit" in texte and "Finance" in texte
                 and "2e année" in texte and texte.count("- code ") == 20, texte[:300])
        verifier("consignes lues dans prompts/choix_final.md",
                 envoye["messages"][0]["content"] == (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8"))

        llm.client_openrouter = lambda: faux_client("pas du JSON")
        r = llm.choisir_final(decoupage, "Finance", "Finance", "2e année", fiches)
        verifier("réponse illisible -> plan B avec le bon message",
                 r["plan_b"] and r["choix"] == [] and r["message"] == llm.MESSAGE_CHOIX_SECOURS and r["brut"] == "pas du JSON")

        llm.client_openrouter = lambda: faux_client(erreur=RuntimeError("service absent"))
        r = llm.choisir_final(decoupage, "Finance", "Finance", "2e année", fiches)
        verifier("service absent -> plan B", r["plan_b"] and r["message"] == llm.MESSAGE_CHOIX_SECOURS)
    finally:
        llm.client_openrouter = original

    print("\nB2. Deux messages de plan B pour le découpage")
    profil = {"interets": "J'aime la logistique.", "experiences": "Livreur.", "competences": [], "a_eviter": ""}
    try:
        llm.client_openrouter = lambda: faux_client('{"pistes": []}')
        verifier("réponse inutilisable -> « Ton texte est court… »",
                 llm.decouper_profil(profil)["message"] == llm.MESSAGE_SECOURS_COURT)
        llm.client_openrouter = lambda: faux_client(erreur=RuntimeError("service absent"))
        d = llm.decouper_profil(profil)
        verifier("service absent -> « Le service d'analyse ne répond pas… »",
                 d["message"] == llm.MESSAGE_SECOURS_SERVICE and d["raison_plan_b"] == "service")
    finally:
        llm.client_openrouter = original


def tests_page():
    import re

    import streamlit as st
    from streamlit.testing.v1 import AppTest

    print("\nB. Page de résultats (faux modèle, sans réseau)")
    consignes_choix = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")
    consignes_clarification = (RACINE / "prompts/clarification.md").read_text(encoding="utf-8")
    decoupage = json.dumps({"pistes": [
        {"texte": "organiser des événements", "citation": "J'aime organiser des événements", "source": "intérêts"},
        {"texte": "bénévolat dans un festival", "citation": "Bénévole au festival de musique", "source": "expériences"},
    ], "a_eviter": []})
    appels = {"decoupage": 0, "choix": 0}

    def faux(choix_valide=True, decoupage_en_panne=False):
        def demander(messages, *_a, **_k):
            if messages[0]["content"] == consignes_clarification:
                # Lot 7 : réponse inutilisable -> aucune question, parcours d'avant (profil de 9 mots, sinon
                # « mince »). Pas compté.
                return {"texte": "{}", "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}
            if messages[0]["content"] == consignes_choix:
                appels["choix"] += 1
                if not choix_valide:
                    return {"texte": '{"choix": []}', "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}
                codes = re.findall(r"^- code (\S+) \|", messages[1]["content"], flags=re.M)
                # Donnés volontairement dans le désordre : l'application doit les remettre dans l'ordre fixe.
                # Lot 4c : chaque explication commence par une citation qui se trouve dans le profil.
                choix = [(codes[4], M, "Tu as écrit « Bénévole au festival »."), (codes[0], P, "Tu as écrit « organiser »."),
                         (codes[1], P, "« J'aime organiser » : lien avec ta piste."),
                         (codes[2], P, "« festival de musique » : autre lien."),
                         (codes[3], P, "« des événements » : encore un lien.")]
                return {"texte": reponse(choix), "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}
            appels["decoupage"] += 1
            if decoupage_en_panne:
                raise RuntimeError("service absent")
            return {"texte": decoupage, "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}
        return demander

    def page(demander, vider=True):
        llm.demander = demander
        if vider:
            st.cache_resource.clear()
        at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=180)
        at.session_state["ecran"] = 7
        for cle, valeur in {"rep_annee": "1re année", "rep_specialisation": "Je ne sais pas encore",
                            "rep_interets": "J'aime organiser des événements.",
                            "rep_experiences": "Bénévole au festival de musique.", "rep_competence_4": True}.items():
            at.session_state[cle] = valeur
        at.run()
        return at

    original = llm.demander
    try:
        at = page(faux())
        # Lot 4b : les cartes sont en HTML ; « Pourquoi : » est dans <p class="oria-pourquoi">.
        pourquoi = [m.value for m in at.markdown if '<p class="oria-pourquoi"><strong>Pourquoi :</strong>' in m.value]
        verifier("aucune erreur", not at.exception, [e.value for e in at.exception])
        verifier("5 cartes avec « Pourquoi : » et l'explication", len(pourquoi) == 5, pourquoi)
        etiquettes = re.findall(r'<span class="oria-pilule[^"]*">([^<]+)<', "".join(m.value for m in at.markdown))
        verifier("ordre fixe : les « Proche » d'abord, la piste moins évidente à la fin",
                 etiquettes[-1] == M and set(etiquettes[:4]) == {P}, etiquettes)
        verifier("pas de message de secours", not any(c.value == llm.MESSAGE_CHOIX_SECOURS for c in at.caption))

        appels.update(decoupage=0, choix=0)
        page(faux(), vider=False)
        verifier("2e session, même profil : aucun nouvel appel (cache du découpage et du choix)",
                 appels == {"decoupage": 0, "choix": 0}, appels)

        at = page(faux(choix_valide=False))
        verifier("choix final inutilisable -> message « Nous avons classé… »",
                 any(c.value == llm.MESSAGE_CHOIX_SECOURS for c in at.caption))
        verifier("… et 5 cartes sans « Pourquoi : » (règles d'affichage)",
                 sum('class="oria-carte"' in m.value for m in at.markdown) == 5
                 and not any('class="oria-pourquoi"' in m.value for m in at.markdown))

        at = page(faux(decoupage_en_panne=True))
        discrets = [m.value for m in at.markdown if 'class="oria-compris"' in m.value]
        verifier("service absent pour le découpage -> « Le service d'analyse ne répond pas… »",
                 any(escape(llm.MESSAGE_SECOURS_SERVICE) in d for d in discrets), discrets)
    finally:
        llm.demander = original
        st.cache_resource.clear()


def tests_lot3b():
    print("\nLot 3b. Deuxième essai et étiquettes corrigées (faux modèle, sans réseau)")
    fiches = [{"code": c, "titre": c, "description": "x", "domaine": "Finance" if i < 3 else "Culture",
               "famille": "?", "piste": "p"} for i, c in enumerate(CODES)]
    decoupage = {"pistes": [{"texte": "t", "citation": "c"}], "a_eviter": []}
    original = llm.demander
    appels = []

    def faux(*reponses):
        suite = list(reponses)

        def demander(*_a, **_k):
            appels.append(1)
            r = suite.pop(0)
            if isinstance(r, Exception):
                raise r
            return {"texte": r, "fournisseur": "Faux", "fin": "stop", "jetons_total": 10, "secondes": 0}
        return demander

    try:
        appels.clear()
        llm.demander = faux("pas du JSON", reponse(BON))
        r = llm.choisir_final(decoupage, "Finance", "Finance", "2e année", fiches)
        verifier("1re réponse illisible, 2e valide -> choix accepté", not r["plan_b"] and len(r["choix"]) == 5)
        verifier("le 2e essai est noté (essais = 2, deuxieme_essai, raison du 1er échec)",
                 r["essais"] == 2 and r["deuxieme_essai"] and "JSONDecodeError" in r["detail_premier_essai"], r)
        verifier("2 appels en tout, jetons additionnés", len(appels) == 2 and r["jetons_total"] == 20)

        appels.clear()
        llm.demander = faux(reponse([BON[0], BON[0]] + BON[2:]), '{"choix": []}')
        r = llm.choisir_final(decoupage, "Finance", "Finance", "2e année", fiches)
        verifier("2 réponses invalides -> retour aux règles après 2 appels exactement",
                 r["plan_b"] and len(appels) == 2 and r["essais"] == 2 and r["message"] == llm.MESSAGE_CHOIX_SECOURS)

        appels.clear()
        llm.demander = faux(reponse(BON))
        r = llm.choisir_final(decoupage, "Finance", "Finance", "2e année", fiches)
        verifier("réponse valide du 1er coup -> 1 seul appel", len(appels) == 1 and r["essais"] == 1 and not r["deuxieme_essai"])

        appels.clear()
        llm.demander = faux(RuntimeError("service absent"), reponse(BON))
        r = llm.choisir_final(decoupage, "Finance", "Finance", "2e année", fiches)
        verifier("service absent -> pas de 2e essai, retour aux règles", r["plan_b"] and len(appels) == 1)

        # Correction 2 : CODES[0..2] sont du domaine Finance, les autres de Culture.
        choix = [(CODES[5], P, "x"), (CODES[6], P, "x"), (CODES[0], S, "x"), (CODES[7], S, "x"), (CODES[8], M, "x")]
        llm.demander = faux(reponse(choix))
        r = llm.choisir_final(decoupage, "Finance", "Finance", "2e année", fiches)
        etiquettes = {c["code"]: c["etiquette"] for c in r["choix"]}
        verifier("« Dans ta spécialisation » du bon domaine (Finance) : gardée", etiquettes[CODES[0]] == S)
        verifier("« Dans ta spécialisation » hors du domaine (Culture) : changée en « Proche »",
                 etiquettes[CODES[7]] == P and r["etiquettes_changees"] == 1, r["choix"])
        verifier("les autres étiquettes ne changent pas", etiquettes[CODES[8]] == M and etiquettes[CODES[5]] == P)
    finally:
        llm.demander = original


if __name__ == "__main__":
    tests_verification()
    tests_appel()
    tests_page()
    tests_lot3b()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
