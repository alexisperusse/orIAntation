"""Tests HORS LIGNE du lot 4 (formulaire, « Recommencer », textes longs). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot4.py
"""

import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import llm  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def nouvelle_page(etat=None, ecran=0):
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=180)
    at.session_state["ecran"] = ecran
    for cle, valeur in (etat or {}).items():
        at.session_state[cle] = valeur
    at.run()
    return at


def tests_b():
    # Lot 4b : « Suivant » reste toujours actif ; la vérification se fait au clic.
    print("\nB. Intérêts obligatoires (10 mots minimum), vérifiés au clic sur « Suivant »")
    court = "J'aime la musique et les jeux"  # 6 mots
    dix = "un deux trois quatre cinq six sept huit neuf dix"
    neuf = "un deux trois quatre cinq six sept huit neuf"
    for texte, assez, nom in ((court, False, "texte de 6 mots"), (neuf, False, "texte de 9 mots"),
                              (dix, True, "texte de 10 mots"), ("", False, "zone vide")):
        at = nouvelle_page({"rep_interets": texte}, ecran=2)
        verifier(f"{nom} : « Suivant » toujours actif", at.button(key="bouton_suivant").disabled is False)
        verifier(f"{nom} : aucun message avant le clic", not any("10 mots minimum" in m.value for m in at.markdown))
        at.button(key="bouton_suivant").click().run()
        if assez:
            verifier(f"{nom} : le clic mène à l'écran 3", at.session_state["ecran"] == 3)
        else:
            verifier(f"{nom} : le clic laisse sur l'écran 2", at.session_state["ecran"] == 2)
            verifier(f"{nom} : message sous la zone de texte",
                     any("10 mots minimum" in m.value and "oria-alerte" in m.value for m in at.markdown))
    at = nouvelle_page({"rep_interets": "mot  \n  espaces   multiples   et   retours " * 3}, ecran=2)
    at.button(key="bouton_suivant").click().run()
    verifier("les espaces multiples et les retours à la ligne ne comptent pas comme des mots", at.session_state["ecran"] == 3)
    for ecran in (3, 5, 6):
        at = nouvelle_page({}, ecran=ecran)
        verifier(f"écran {ecran} : reste facultatif (« Suivant » actif)", at.button(key="bouton_suivant").disabled is False)


def faux_modele(decoupage_json):
    """Faux modèle : répond au découpage avec decoupage_json, et au choix final avec les 5 premiers codes."""
    import re

    consignes_choix = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")

    def demander(messages, *_a, **_k):
        if messages[0]["content"] == consignes_choix:
            codes = re.findall(r"^- code (\S+) \|", messages[1]["content"], flags=re.M)
            # Lot 4c : chaque explication commence par une citation du profil (la 1re piste reçue).
            cites = re.findall(r"\(d'après : « (.+?) »\)", messages[1]["content"]) or ["?"]
            choix = [{"code": c, "etiquette": llm.ETIQUETTE_PROCHE, "explication": f"« {cites[0]} » : lien avec ta piste."}
                     for c in codes[:5]]
            return {"texte": json.dumps({"choix": choix}), "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}
        return {"texte": decoupage_json, "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}

    return demander


DECOUPAGE_COURT = json.dumps({"pistes": [
    {"texte": "organiser des événements", "citation": "J'aime organiser des événements", "source": "intérêts"},
    {"texte": "festival de musique", "citation": "Bénévole au festival de musique", "source": "expériences"},
], "a_eviter": []})
ETAT_RESULTATS = {"rep_interets": "J'aime organiser des événements.", "rep_experiences": "Bénévole au festival de musique."}


def tests_c():
    # Lot 4b : le bloc st.status est remplacé par une boîte faite sur mesure (voir tester_lot4b.py).
    print("\nC. Avancement pendant l'analyse (boîte sur mesure depuis le lot 4b)")
    import interface

    original = llm.demander
    try:
        llm.demander = faux_modele(DECOUPAGE_COURT)
        at = nouvelle_page(ETAT_RESULTATS, ecran=7)
        verifier("aucune erreur", not at.exception, [e.value for e in at.exception])
        verifier("plus de bloc st.status", len(at.status) == 0, len(at.status))
        textes = [m.value for m in at.markdown]
        verifier("une seule ligne « Analyse terminée » à la fin", textes.count(interface.analyse_terminee()) == 1)
        verifier("la boîte des étapes a disparu à la fin", not any('<ol class="oria-etapes">' in m for m in textes))
    finally:
        llm.demander = original


def tests_d():
    print("\nD. « Modifier mes réponses » et « Recommencer à zéro »")
    original = llm.demander
    try:
        llm.demander = faux_modele(DECOUPAGE_COURT)
        etat = {**ETAT_RESULTATS, "rep_annee": "2e année", "rep_specialisation": "Finance", "rep_competence_1": True,
                "rep_autre_competence": "Photographie", "rep_a_eviter": "vente à froid", "consentement": True}
        at = nouvelle_page(etat, ecran=7)
        verifier("les deux boutons sont présents",
                 at.button(key="bouton_modifier").label == "Modifier mes réponses"
                 and at.button(key="bouton_recommencer").label == "Recommencer à zéro")
        verifier("un découpage est gardé dans la session avant", "memo_decoupage" in at.session_state)

        at.button(key="bouton_modifier").click().run()
        verifier("« Modifier mes réponses » -> écran 1", at.session_state["ecran"] == 1)
        verifier("… toutes les réponses sont gardées",
                 all(at.session_state[c] == v for c, v in etat.items() if c.startswith("rep_")),
                 {c: at.session_state[c] if c in at.session_state else None for c in etat})

        at = nouvelle_page(etat, ecran=7)
        at.button(key="bouton_recommencer").click().run()
        cles = list(at.session_state.keys())
        verifier("« Recommencer à zéro » -> écran du consentement", at.session_state["ecran"] == 0)
        verifier("… aucune réponse n'est gardée", not [c for c in cles if str(c).startswith("rep_")], cles)
        verifier("… le découpage mémorisé est vidé", "memo_decoupage" not in cles, cles)
        verifier("… le consentement est décoché", at.checkbox[0].value is False and at.button[0].disabled is True)
        visible = " ".join([m.value for m in at.markdown] + [c.value for c in at.caption])
        verifier("… rien de la personne d'avant n'est visible",
                 not any(mot in visible for mot in ("festival de musique", "Photographie", "vente à froid")))
        autres = [c for c in cles if c not in ("ecran", "consentement") and not str(c).startswith("$$")]
        verifier("… plus rien d'autre dans la session", autres == [], autres)
    finally:
        llm.demander = original


def tests_e():
    print("\nE. Textes longs")
    for ecran, cle in ((2, "rep_interets"), (3, "rep_experiences"), (6, "rep_a_eviter")):
        at = nouvelle_page({}, ecran=ecran)
        verifier(f"écran {ecran} : zone de texte limitée à 1 500 caractères (compteur Streamlit)",
                 len(at.text_area) == 1 and at.text_area[0].proto.max_chars == 1500, at.text_area[0].proto.max_chars)

    print("  (E2) max_tokens du découpage")
    verifier("MAX_TOKENS_DECOUPAGE = 1000", llm.MAX_TOKENS_DECOUPAGE == 1000)
    envoyes = []
    original = llm.demander

    def espion(messages, temperature=0.2, max_tokens=500):
        envoyes.append(max_tokens)
        return {"texte": DECOUPAGE_COURT, "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}

    try:
        llm.demander = espion
        llm.decouper_profil({"interets": "J'aime organiser des événements.", "experiences": "", "competences": [], "a_eviter": ""})
    finally:
        llm.demander = original
    verifier("le découpage demande max_tokens = 1000", envoyes == [1000], envoyes)

    print("  (E3) plan B : au plus 6 pistes")
    interets = ". ".join(f"Phrase numéro {n} de mes intérêts" for n in range(1, 5))  # 4 phrases de 6 mots
    experiences = ". ".join(f"Expérience numéro {n} dans mon parcours" for n in range(1, 5))  # 4 phrases
    d = llm.decoupage_par_phrases({"interets": interets + ".", "experiences": experiences + ".", "competences": [], "a_eviter": ""})
    textes = [p["texte"] for p in d["pistes"]]
    verifier("10 phrases au total -> 6 pistes", len(textes) == 6, len(textes))
    verifier("les 6 premières phrases, intérêts d'abord",
             textes == [f"Phrase numéro {n} de mes intérêts" for n in range(1, 5)] + ["Expérience numéro 1 dans mon parcours",
                                                                                     "Expérience numéro 2 dans mon parcours"], textes)
    court = llm.decoupage_par_phrases({"interets": "Oui. Pas du tout. Je joue au hockey avec mes amis.",
                                       "experiences": "Livreur.", "competences": [], "a_eviter": ""})
    verifier("une phrase de moins de 3 mots est ignorée",
             [p["texte"] for p in court["pistes"]] == ["Pas du tout", "Je joue au hockey avec mes amis"],
             [p["texte"] for p in court["pistes"]])
    sept = llm.decoupage_par_phrases({"interets": ". ".join(f"Idée numéro {n} ici" for n in range(1, 8)) + ".",
                                      "experiences": "", "competences": [], "a_eviter": ""})
    verifier("7 phrases d'intérêts -> 6 pistes", len(sept["pistes"]) == 6, len(sept["pistes"]))
    verifier("le plan B garde « ce que tu ne veux pas » en mots clés (inchangé)",
             llm.decoupage_par_phrases({"interets": "", "experiences": "", "competences": [],
                                        "a_eviter": "Pas de vente à froid"})["a_eviter"] == ["Pas de vente à froid"])


if __name__ == "__main__":
    tests_b()
    tests_c()
    tests_d()
    tests_e()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
