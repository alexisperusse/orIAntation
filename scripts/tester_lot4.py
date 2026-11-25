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
    print("\nB. Intérêts obligatoires (10 mots minimum)")
    court = "J'aime la musique et les jeux"  # 6 mots
    dix = "un deux trois quatre cinq six sept huit neuf dix"
    neuf = "un deux trois quatre cinq six sept huit neuf"
    for texte, attendu, nom in ((court, True, "texte de 6 mots"), (neuf, True, "texte de 9 mots"),
                                (dix, False, "texte de 10 mots"), ("", True, "zone vide")):
        at = nouvelle_page({"rep_interets": texte}, ecran=2)
        suivant = at.button(key="bouton_suivant")
        verifier(f"{nom} : « Suivant » {'grisé' if attendu else 'actif'}", suivant.disabled is attendu, suivant.disabled)
        message_visible = any("10 mots minimum" in c.value for c in at.caption)
        verifier(f"{nom} : message {'affiché' if attendu else 'absent'}", message_visible is attendu)
    at = nouvelle_page({"rep_interets": "mot  \n  espaces   multiples   et   retours " * 3}, ecran=2)
    verifier("les espaces multiples et les retours à la ligne ne comptent pas comme des mots",
             at.button(key="bouton_suivant").disabled is False)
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
            choix = [{"code": c, "etiquette": llm.ETIQUETTE_PROCHE, "explication": "Lien avec ta piste."} for c in codes[:5]]
            return {"texte": json.dumps({"choix": choix}), "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}
        return {"texte": decoupage_json, "fournisseur": "Faux", "fin": "stop", "jetons_total": 0, "secondes": 0}

    return demander


DECOUPAGE_COURT = json.dumps({"pistes": [
    {"texte": "organiser des événements", "citation": "J'aime organiser des événements", "source": "intérêts"},
    {"texte": "festival de musique", "citation": "Bénévole au festival de musique", "source": "expériences"},
], "a_eviter": []})
ETAT_RESULTATS = {"rep_interets": "J'aime organiser des événements.", "rep_experiences": "Bénévole au festival de musique."}


def tests_c():
    print("\nC. Un seul bloc d'avancement")
    original = llm.demander
    try:
        llm.demander = faux_modele(DECOUPAGE_COURT)
        at = nouvelle_page(ETAT_RESULTATS, ecran=7)
        verifier("aucune erreur", not at.exception, [e.value for e in at.exception])
        verifier("un seul bloc d'avancement", len(at.status) == 1, len(at.status))
        statut = at.status[0]
        etapes = [m.value for m in statut.markdown]
        verifier("les trois étapes sont affichées et cochées", etapes == [
            "✅ Lecture de ton profil", "✅ Recherche parmi 118 professions", "✅ Choix de tes cinq pistes"], etapes)
        verifier("le bloc est terminé et fermé", statut.state == "complete" and statut.proto.expanded is False)
        verifier("les 5 cartes s'affichent après le bloc", len(at.subheader) == 5)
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
                 and at.button(key="bouton_suivant_recommencer").label == "Recommencer à zéro")
        verifier("un découpage est gardé dans la session avant", "memo_decoupage" in at.session_state)

        at.button(key="bouton_modifier").click().run()
        verifier("« Modifier mes réponses » -> écran 1", at.session_state["ecran"] == 1)
        verifier("… toutes les réponses sont gardées",
                 all(at.session_state[c] == v for c, v in etat.items() if c.startswith("rep_")),
                 {c: at.session_state[c] if c in at.session_state else None for c in etat})

        at = nouvelle_page(etat, ecran=7)
        at.button(key="bouton_suivant_recommencer").click().run()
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


if __name__ == "__main__":
    tests_b()
    tests_c()
    tests_d()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
