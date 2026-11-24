"""Tests HORS LIGNE du lot 3 (choix final par le modèle). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot3.py
"""

import json
import sys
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
    decoupage = json.dumps({"pistes": [
        {"texte": "organiser des événements", "citation": "J'aime organiser des événements", "source": "intérêts"},
        {"texte": "bénévolat dans un festival", "citation": "Bénévole au festival de musique", "source": "expériences"},
    ], "a_eviter": []})
    appels = {"decoupage": 0, "choix": 0}

    def faux(choix_valide=True, decoupage_en_panne=False):
        def demander(messages, *_a, **_k):
            if messages[0]["content"] == consignes_choix:
                appels["choix"] += 1
                if not choix_valide:
                    return {"texte": '{"choix": []}', "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}
                codes = re.findall(r"^- code (\S+) \|", messages[1]["content"], flags=re.M)
                # Donnés volontairement dans le désordre : l'application doit les remettre dans l'ordre fixe.
                choix = [(codes[4], M, "Tu as écrit « Bénévole au festival »."), (codes[0], P, "Tu as écrit « organiser »."),
                         (codes[1], P, "Lien avec ta piste."), (codes[2], P, "Autre lien."), (codes[3], P, "Encore un lien.")]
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
        pourquoi = [m.value for m in at.markdown if m.value.startswith("**Pourquoi :**")]
        verifier("aucune erreur", not at.exception, [e.value for e in at.exception])
        verifier("5 cartes avec « Pourquoi : » et l'explication", len(pourquoi) == 5, pourquoi)
        etiquettes = re.findall(r"oria-pilule[^>]*>([^<]+)<", "".join(m.value for m in at.markdown))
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
                 len([s for s in at.subheader]) == 5 and not any(m.value.startswith("**Pourquoi") for m in at.markdown))

        at = page(faux(decoupage_en_panne=True))
        discrets = [c.value for e in at.expander for c in e.caption]
        verifier("service absent pour le découpage -> « Le service d'analyse ne répond pas… »",
                 llm.MESSAGE_SECOURS_SERVICE in discrets, discrets)
    finally:
        llm.demander = original
        st.cache_resource.clear()


if __name__ == "__main__":
    tests_verification()
    tests_appel()
    tests_page()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
