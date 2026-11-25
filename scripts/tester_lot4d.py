"""Tests HORS LIGNE du lot 4d (préférences de travail dans le choix final, finitions). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot4d.py
"""

import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

import interface  # noqa: E402
import llm  # noqa: E402

RESULTATS = []
RUBRIQUE = "Préférences de travail (contexte secondaire) :"
DECOUPAGE = {"pistes": [{"texte": "organiser", "citation": "J'aime organiser des événements"}], "a_eviter": []}
FICHES = [{"code": "11", "titre": "A", "domaine": "Culture", "famille": "Création et culture",
           "piste": "organiser", "description": "Ils organisent."}]


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def message(preferences):
    return llm.message_choix(DECOUPAGE, "Marketing", "Marketing et ventes", "2e année", FICHES, preferences)


def tests_a():
    print("\nA. Préférences de travail envoyées au choix final")
    complet = message({"environnement": "Hybride", "rythme": "Dynamique et rapide", "valeurs": ["Impact social", "Autonomie"]})
    verifier("rubrique présente avec les trois réponses",
             f"{RUBRIQUE}\n- Environnement : Hybride\n- Rythme : Dynamique et rapide\n"
             "- Valeurs importantes : Impact social, Autonomie\n" in complet, complet)
    verifier("rubrique placée avant les candidates", complet.index(RUBRIQUE) < complet.index("Les 20 candidates"))
    m = message({"environnement": "Bureau", "rythme": "Peu importe", "valeurs": []})
    verifier("« Peu importe » et valeurs vides omis",
             "- Environnement : Bureau" in m and "Rythme" not in m and "Valeurs" not in m, m)
    m = message({"environnement": None, "rythme": "Stable et prévisible", "valeurs": None})
    verifier("environnement vide omis", "Environnement" not in m and "- Rythme : Stable et prévisible" in m, m)
    for nom, prefs in [("rien donné", {"environnement": None, "rythme": None, "valeurs": []}),
                       ("seulement « Peu importe »", {"rythme": "Peu importe"}), ("aucun dictionnaire", None)]:
        verifier(f"rubrique absente : {nom}", RUBRIQUE not in message(prefs))
    verifier("sans préférences : même message qu'avant le lot 4d",
             message(None) == llm.message_choix(DECOUPAGE, "Marketing", "Marketing et ventes", "2e année", FICHES))
    args = (DECOUPAGE, "Marketing", "Marketing et ventes", "2e année", FICHES)
    verifier("clé du cache : changer une préférence change le texte envoyé",
             llm.texte_envoye_choix(*args, {"environnement": "Bureau"}) != llm.texte_envoye_choix(*args, {"environnement": "Télétravail"}))
    verifier("clé du cache : « Peu importe » = rien donné",
             llm.texte_envoye_choix(*args, {"rythme": "Peu importe"}) == llm.texte_envoye_choix(*args))

    # Dans l'application : un faux modèle note le message du choix final reçu.
    import streamlit as st
    from streamlit.testing.v1 import AppTest

    consignes = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")
    recus = []
    decoupage = json.dumps({"pistes": [
        {"texte": "organiser des événements", "citation": "J'aime organiser des événements", "source": "intérêts"},
        {"texte": "festival de musique", "citation": "Bénévole au festival de musique", "source": "expériences"}]})

    def faux(messages, *_a, **_k):
        if messages[0]["content"] == consignes:
            recus.append(messages[1]["content"])
            codes = re.findall(r"^- code (\S+) \|", messages[1]["content"], flags=re.M)
            choix = [{"code": c, "etiquette": llm.ETIQUETTE_PROCHE, "explication": '"J\'aime organiser" : lien.'}
                     for c in codes[:5]]
            return {"texte": json.dumps({"choix": choix}), "fournisseur": "F", "fin": "stop", "jetons_total": 0, "secondes": 0}
        return {"texte": decoupage, "fournisseur": "F", "fin": "stop", "jetons_total": 0, "secondes": 0}

    def page(extra):
        at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=180)
        at.session_state["ecran"] = 7
        for cle, valeur in {"rep_specialisation": "Je ne sais pas encore", "rep_annee": "1re année",
                            "rep_interets": "J'aime organiser des événements.",
                            "rep_experiences": "Bénévole au festival de musique.", **extra}.items():
            at.session_state[cle] = valeur
        at.run()
        return at

    original = llm.demander
    try:
        llm.demander = faux
        st.cache_resource.clear()
        at = page({"rep_environnement": "Télétravail", "rep_rythme": "Peu importe", "rep_valeurs": ["Innovation"]})
        verifier("application : préférences données envoyées, « Peu importe » omis",
                 not at.exception and recus and "- Environnement : Télétravail" in recus[-1]
                 and "Rythme" not in recus[-1] and "- Valeurs importantes : Innovation" in recus[-1], recus[-1:])
        avant = len(recus)
        page({"rep_environnement": "Télétravail", "rep_rythme": "Peu importe", "rep_valeurs": ["Innovation"]})
        verifier("application : mêmes préférences -> choix final pris dans le cache", len(recus) == avant)
        page({"rep_environnement": "Bureau", "rep_rythme": "Peu importe", "rep_valeurs": ["Innovation"]})
        verifier("application : préférence changée -> nouvel appel du choix final", len(recus) == avant + 1)
        page({})
        verifier("application : aucune préférence -> rubrique absente", RUBRIQUE not in recus[-1])
    finally:
        llm.demander = original
        st.cache_resource.clear()


def tests_b():
    print("\nB. Consignes du choix final")
    c = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")
    verifier("préférences : seulement pour départager, n'écartent jamais une profession",
             "servent seulement à départager" in c and "n'écarte **jamais** une profession à elle seule" in c)
    verifier("pas de conditions de travail inventées, avec un bon et un mauvais exemple",
             "Ne dis jamais comment se déroule un métier" in c and "- Mauvais : « « je donne des cours de natation" in c)
    verifier("une valeur en une demi-phrase, sans inventer", "en une demi-phrase" in c)
    verifier("verbes au singulier après « ce métier »", "conjugue au singulier" in c and "ce métier commentent" in c)
    verifier("limite de 35 mots inchangée", "35 mots au plus" in c)


def tests_c():
    from streamlit.testing.v1 import AppTest

    print("\nC. Consentement")
    at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=60)
    at.run()
    texte = " ".join(m.value for m in at.markdown)
    verifier("« tes préférences de travail » dans la liste de ce qui est envoyé",
             "tes intérêts, tes expériences, tes compétences, ce que tu ne veux pas, tes préférences de travail, "
             "ta spécialisation et ton année sont envoyés à un modèle de langage" in texte)


def tests_d():
    print("\nD. Guillemets à l'affichage et en-tête de la section")
    nb = "\u00a0"
    cas = [('"créer des affiches" : ce métier conçoit.', f"«{nb}créer des affiches{nb}» : ce métier conçoit.", "guillemets droits"),
           ("“créer des affiches” : x", f"«{nb}créer des affiches{nb}» : x", "guillemets courbes"),
           ("« créer » : x", f"«{nb}créer{nb}» : x", "guillemets français : espaces rendues insécables"),
           ('Tu as écrit "créer" : x', f"Tu as écrit «{nb}créer{nb}» : x", "après « Tu as écrit »"),
           ('Ce métier conçoit, comme "créer".', 'Ce métier conçoit, comme "créer".', "citation pas au début : inchangée"),
           ("sans citation", "sans citation", "sans citation : inchangée")]
    for avant, attendu, nom in cas:
        verifier(f"conversion : {nom}", interface.guillemets_francais(avant) == attendu, interface.guillemets_francais(avant))
    carte = interface.carte_profession("proche", "Proche", "A", '"J\'aime <créer>" : ce métier conçoit.', "D.", [], "Culture")
    verifier("carte : « » insécables, citation échappée",
             f"<strong>Pourquoi :</strong> «{nb}J&#x27;aime &lt;créer&gt;{nb}» : ce métier conçoit." in carte, carte)
    profil = {"interets": "J'aime créer des affiches.", "experiences": "", "competences": [], "a_eviter": ""}
    verifier("la vérification ne change pas (guillemets droits toujours acceptés)",
             llm.verifier_citation_explication('"créer des affiches" : x', profil)[0])
    verifier("l'échappement garde les espaces insécables et réduit les autres", interface._e(f"a{nb}b \n\n c") == f"a{nb}b c")
    css = interface.CSS
    verifier("en-tête : titre et chevron centrés, hauteur de ligne fixe",
             re.search(r"\.oria-compris summary \{[^}]*align-items: center;[^}]*line-height: 1\.3;", css)
             and ".stApp .oria-compris .oria-chevron { display: block; }" in css)
    verifier("aucune marge de Streamlit autour de la section",
             '.st-key-carte_compris [data-testid="stMarkdownContainer"] { margin: 0 !important; padding: 0 !important; }' in css)


if __name__ == "__main__":
    tests_a()
    tests_b()
    tests_c()
    tests_d()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
