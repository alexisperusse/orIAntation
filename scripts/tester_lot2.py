"""Tests HORS LIGNE du lot 2 (règles et textes d'affichage). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot2.py
"""

import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

from tester_decoupage import charger_choix_de_app  # noqa: E402  (lit app.py sans lancer Streamlit)

APP = charger_choix_de_app()
choisir = APP["choisir_resultats"]
PROCHE, SPECIALISATION, PISTE = APP["PROCHE"][0], APP["SPECIALISATION"][0], APP["PISTE"][0]
COMP = APP["PREFIXE_COMPETENCES"] + "Leadership"
RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def prof(code, domaine, morceau="une piste"):
    return {"code": code, "titre": f"Profession {code}", "domaine": domaine, "morceau": morceau}


def resume(choisies):
    return [(p["code"], etiquette) for p, (etiquette, _style) in choisies]


def tests_regles():
    print("\nC1. Piste moins évidente reliée à une vraie piste")
    candidates = [
        prof("A", "Finance"), prof("B", "Finance"),
        prof("C", "Comptabilité"), prof("D", "Comptabilité"),
        prof("HUB", "Technologies de l'information", COMP),  # reliée au bloc des compétences
        prof("CULT", "Culture", "j'aime le théâtre"),
    ]
    classement = [candidates[i] for i in (4, 0, 1, 2, 3, 5)]  # le hub est 1er de la fusion
    choisies = choisir({"candidates": candidates, "classement": classement}, "Finance")
    verifier("le hub du bloc des compétences est écarté", resume(choisies)[-1] == ("CULT", PISTE), resume(choisies))
    verifier("pas de règle de secours", not choisies[-1][0].get("piste_secours"))

    print("\nC1 bis. Aucune candidate reliée à une piste dans une famille absente : règle de secours")
    candidates = [prof("A", "Finance"), prof("B", "Finance"), prof("C", "Finance"), prof("D", "Finance"),
                  prof("HUB", "Technologies de l'information", COMP)]
    autre = prof("ENV", "Environnement")  # hors des 20 candidates
    classement = candidates + [autre]
    choisies = choisir({"candidates": candidates, "classement": classement}, None)
    verifier("la règle actuelle reprend la main", resume(choisies)[-1][1] == PISTE, resume(choisies))
    verifier("la piste est marquée « piste_secours »", choisies[-1][0].get("piste_secours") is True)

    print("\nC2. Places « Dans ta spécialisation » limitées aux 20 candidates")
    candidates = [prof("A", "Culture"), prof("B", "Culture"), prof("FIN1", "Finance"),
                  prof("C", "Communications"), prof("D", "Design"), prof("E", "Éducation")]
    hors = prof("FIN2", "Finance")  # du bon domaine, mais pas parmi les candidates
    classement = [hors] + candidates
    choisies = choisir({"candidates": candidates, "classement": classement}, "Finance")
    r = resume(choisies)
    verifier("une seule profession du domaine dans les candidates -> 1 place « Spécialisation »",
             r[2] == ("FIN1", SPECIALISATION), r)
    verifier("la profession hors des candidates n'est pas affichée", "FIN2" not in [c for c, _ in r], r)
    verifier("la place libre revient à la candidate suivante, étiquette « Proche »", r[3] == ("C", PROCHE), r)
    verifier("toujours 5 professions", len(r) == 5, r)

    print("\nC2 bis. Aucune profession du domaine dans les candidates")
    candidates = [prof(c, "Culture") for c in "ABCDEF"] + [prof("G", "Environnement")]
    choisies = choisir({"candidates": candidates, "classement": candidates + [prof("FIN", "Finance")]}, "Finance")
    r = resume(choisies)
    verifier("4 « Proche » puis la piste", [e for _, e in r] == [PROCHE] * 4 + [PISTE], r)


def tests_affichage():
    import streamlit as st
    from streamlit.testing.v1 import AppTest

    import llm

    def page(etat, reponse):
        llm.demander = lambda *_a, **_k: {"texte": reponse, "fournisseur": "Faux", "fin": "stop",
                                          "jetons_total": 0, "secondes": 0.0}
        st.cache_resource.clear()
        at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=180)
        at.session_state["ecran"] = 7
        for cle, valeur in etat.items():
            at.session_state[cle] = valeur
        at.run()
        return at

    base = {"rep_specialisation": "Je ne sais pas encore",
            "rep_interets": "J'aime organiser des événements.",
            "rep_experiences": "Bénévole au festival de musique.",
            "rep_competence_4": True, "rep_competence_5": True}
    # La 2e piste reprend sa citation mot pour mot (cas d'Inès).
    valide = json.dumps({"pistes": [
        {"texte": "planifier des événements culturels", "citation": "J'aime organiser des événements", "source": "intérêts"},
        {"texte": "Bénévole au festival de musique", "citation": "Bénévole au festival de musique", "source": "expériences"},
    ], "a_eviter": []})
    original = llm.demander
    try:
        # Lot 4b : la section est un <details> HTML ouvert, et les cartes n'ont plus les lignes
        # « Liée à ce que tu as écrit », « D'après » ni « Liée aux compétences ».
        print("\nD1 et D3. Section « Ce que nous avons compris » (HTML depuis le lot 4b)")
        at = page(base, valide)
        verifier("aucune erreur", not at.exception, [e.value for e in at.exception])
        compris = [m.value for m in at.markdown if 'class="oria-compris"' in m.value]
        verifier("section ouverte par défaut", len(compris) == 1 and '<details class="oria-compris" open>' in compris[0])
        verifier("« D'après » affiché même quand la citation est identique à la piste",
                 compris and 'Bénévole au festival de musique</span><span class="oria-compris-citation">'
                 "D'après : « Bénévole au festival de musique »" in compris[0], compris)
        cartes = [m.value for m in at.markdown if 'class="oria-carte"' in m.value]
        verifier("5 cartes", len(cartes) == 5, len(cartes))
        verifier("plus de « Liée à ce que tu as écrit » ni de « D'après » sur les cartes",
                 not any("Liée à ce que tu as écrit" in c or "D'après" in c or "D&#x27;après" in c for c in cartes))

        print("\nD2. Cartes reliées au bloc des compétences")
        at = page({**base, "rep_interets": "", "rep_experiences": ""}, valide)
        textes = [m.value for m in at.markdown]
        verifier("5 cartes", sum('class="oria-carte"' in m for m in textes) == 5)
        verifier("plus de ligne « Liée aux compétences que tu as cochées »",
                 not any("Liée aux compétences que tu as cochées" in m for m in textes))
        verifier("plus aucun « Mes compétences : » à l'écran", not any("Mes compétences" in m for m in textes))

        print("\nD4. Message du plan B")
        at = page(base, "pas du JSON")
        compris = " ".join(m.value for m in at.markdown if 'class="oria-compris"' in m.value)
        verifier("nouveau message affiché dans la section",
                 "Ton texte est court : nous avons utilisé tes phrases telles quelles." in compris, compris[-300:])
    finally:
        llm.demander = original
        st.cache_resource.clear()


if __name__ == "__main__":
    tests_regles()
    tests_affichage()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
