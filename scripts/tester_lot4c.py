"""Tests HORS LIGNE du lot 4c (page des résultats, explications, citations, textes). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot4c.py
"""

import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

import interface  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def regle(selecteur):
    """Le contenu de la règle CSS qui commence exactement par ce sélecteur."""
    m = re.search(re.escape(selecteur) + r"\s*\{([^}]*)\}", interface.CSS)
    return m.group(1) if m else ""


def tests_a():
    print("\nA. Page des résultats")
    longue = ("Les analystes étudient les marchés. Ils préparent des rapports. "
              "Ils conseillent les dirigeants. Ils suivent les tendances.")
    carte = interface.carte_profession("proche", "Proche de ce que tu as écrit", "Analyste",
                                       "« j'aime les chiffres » : ce métier étudie les marchés.", longue, ["analyste"], "Finance")
    verifier("deux premières phrases visibles",
             '<p class="oria-carte-description">Les analystes étudient les marchés. Ils préparent des rapports.</p>' in carte)
    verifier("la suite dans un <details> « Lire la suite », avec le chevron SVG",
             '<details class="oria-suite"><summary><span>Lire la suite</span>' + interface.CHEVRON in carte
             and "Ils conseillent les dirigeants. Ils suivent les tendances.</p></details>" in carte)
    verifier("le <details> est fermé au départ", '<details class="oria-suite" open' not in carte)
    courte = interface.carte_profession("proche", "Proche", "A", None, "Une phrase. Deux phrases.", [], "Finance")
    verifier("description courte (2 phrases) : pas de « Lire la suite »", "Lire la suite" not in courte)
    une = interface.carte_profession("proche", "Proche", "A", None, "Une seule longue phrase, sans point final", [], "Finance")
    verifier("une seule phrase : pas de « Lire la suite »", "Lire la suite" not in une)
    piege = interface.carte_profession("proche", "Proche", "A", None,
                                       "Phrase un. Phrase deux. Puis <script>x</script> & suite.", [], "<b>D</b>")
    verifier("la suite et le domaine sont échappés",
             "<script>" not in piege and "&lt;script&gt;" in piege and "&lt;b&gt;D&lt;/b&gt;" in piege)
    verifier("couper_description : début et reste",
             interface.couper_description("A b. C d! E f? G h.") == ("A b. C d!", "E f? G h."))

    verifier("espace d'environ 12 px sous le titre (0.75rem), qui l'emporte sur la remise à zéro",
             "margin: 0 0 0.75rem !important" in regle(".stApp .oria-carte .oria-carte-titre"))
    verifier("espace sous « Pourquoi » avant la description",
             "margin: 0 0 1rem !important" in regle(".stApp .oria-carte .oria-pourquoi"))
    details = regle(".stApp .oria-carte .oria-carte-details")
    verifier("détails sous un fin filet gris, en petit, avec un espace régulier",
             "border-top: 1px solid" in details and "gap: 0.45rem" in details and "font-size: 0.9rem" in details)
    verifier("étiquettes en gras dans les détails",
             "<strong>Exemples d'appellations d'emploi :</strong>" in carte and "<strong>Domaine :</strong>" in carte)
    verifier("section compris : espace entre l'en-tête et le texte (règle plus précise que la remise à zéro)",
             "margin: 1.1rem 0 0.8rem !important" in regle(".stApp .oria-compris .oria-compris-intro"))

    app = (RACINE / "app.py").read_text(encoding="utf-8")
    nav = app[app.index("def boutons_navigation"):app.index("def afficher_consentement")]
    verifier("boutons du formulaire dans une rangée « distribute » (Précédent à gauche, Suivant à droite)",
             'horizontal=True, horizontal_alignment="distribute"' in nav and "st.columns" not in nav)
    verifier("ancienne règle « bouton_suivant » retirée du CSS", "st-key-bouton_suivant" not in interface.CSS)

    from streamlit.testing.v1 import AppTest

    for ecran in range(1, 7):
        at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=60)
        at.session_state["ecran"] = ecran
        at.run()
        ok = not at.exception and at.button(key="bouton_precedent") and at.button(key="bouton_suivant")
        verifier(f"écran {ecran} : Précédent et Suivant présents, aucune erreur", ok)


PROFIL_B = {"interets": "J'aime travailler en équipe et créer des affiches.",
            "experiences": "Caissière dans une épicerie.", "competences": ["Rédaction"], "a_eviter": ""}
CODES_B = ["11", "22", "33", "44", "55"]


def reponse_choix(explications):
    import llm

    return json.dumps({"choix": [{"code": c, "etiquette": llm.ETIQUETTE_PROCHE, "explication": x}
                                 for c, x in zip(CODES_B, explications)]}, ensure_ascii=False)


def tests_b():
    import llm

    print("\nB. Citation au début de l'explication")
    bonnes = ["« créer des affiches » : ce métier conçoit des affiches.",
              "Tu as écrit « caissiere dans une epicerie » : ce métier sert la clientèle.",  # sans accents : toléré
              "« J’aime travailler en équipe » : ce métier travaille en équipe.",           # apostrophe courbe
              "« redaction » : ce métier rédige des textes.",                              # une compétence cochée
              "« travailler en équipe et créer » : ce métier crée."]
    verifier("5 explications avec une citation du profil : acceptées",
             len(llm.lire_json_choix(reponse_choix(bonnes), CODES_B, True, PROFIL_B)) == 5)
    verifier("citation_explication lit la citation après « Tu as écrit »",
             llm.citation_explication(bonnes[1]) == "caissiere dans une epicerie")

    def rejetee(explication):
        try:
            llm.lire_json_choix(reponse_choix([explication] + bonnes[1:]), CODES_B, True, PROFIL_B)
            return False
        except ValueError:
            return True

    verifier("citation introuvable dans le profil : refusée", rejetee("« j'adore la finance » : ce métier gère des budgets."))
    verifier("pas de citation entre « » : refusée", rejetee("Tu aimes créer : ce métier conçoit des affiches."))
    verifier("citation entre « » pas au début : refusée", rejetee("Ce métier conçoit des affiches, comme « créer des affiches »."))
    verifier("sans profil (anciens appels) : pas de vérification de la citation",
             len(llm.lire_json_choix(reponse_choix(["Lien avec ta piste."] * 5), CODES_B)) == 5)

    print("\nB. Deuxième essai, puis règles")
    fiches = [{"code": c, "titre": f"P{c}", "domaine": "Finance", "famille": "x", "description": "", "piste": ""} for c in CODES_B]
    decoupage = {"pistes": [{"texte": "créer", "citation": "créer des affiches"}], "a_eviter": []}
    original = llm.demander
    try:
        reponses = iter([reponse_choix(["« j'adore la finance » : non."] + bonnes[1:]), reponse_choix(bonnes)])
        llm.demander = lambda *_a, **_k: {"texte": next(reponses), "fournisseur": "F", "fin": "stop",
                                          "jetons_total": 0, "secondes": 0}
        r = llm.choisir_final(decoupage, "Finance", "Finance", "1re année", fiches, profil=PROFIL_B)
        verifier("citation introuvable au 1er essai -> 2e essai, accepté", not r["plan_b"] and r["essais"] == 2
                 and "introuvable" in (r["detail_premier_essai"] or ""), r.get("detail_premier_essai"))
        llm.demander = lambda *_a, **_k: {"texte": reponse_choix(["sans citation"] * 5), "fournisseur": "F",
                                          "fin": "stop", "jetons_total": 0, "secondes": 0}
        r = llm.choisir_final(decoupage, "Finance", "Finance", "1re année", fiches, profil=PROFIL_B)
        verifier("deux essais sans citation -> règles d'affichage", r["plan_b"] and r["essais"] == 2
                 and r["message"] == llm.MESSAGE_CHOIX_SECOURS)
    finally:
        llm.demander = original
    consignes = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")
    verifier("consignes : deux parties, mots de CETTE profession, bon et mauvais exemple",
             "deux parties" in consignes and "**cette** profession" in consignes
             and "- Bien, pour" in consignes and "- Mauvais, pour" in consignes)


def tests_c():
    import llm

    print("\nC. Citations coupées")
    p = {"interets": "J'aime travailler en équipe et créer. Je fais partie d'une ligue de soccer, le dimanche.",
         "experiences": "Commis chez un fleuriste\nlivraisons en vélo", "competences": [], "a_eviter": ""}
    cas = [
        ("j'aime travailler en", "j'aime travailler en équipe et créer", "exemple de la consigne"),
        ("Je fais partie d'", "Je fais partie d'une ligue de soccer", "finit par d' (s'arrête à la virgule)"),
        ("jaime travailler en", "jaime travailler en équipe et créer", "citation tolérée (apostrophe absente)"),
        ("partie d'une ligue de", "partie d'une ligue de soccer", "finit par de"),
        ("Commis chez un", "Commis chez un fleuriste", "s'arrête au retour à la ligne"),
        ("créer des affiches", "créer des affiches", "ne finit pas par un petit mot : inchangée"),
        ("le dimanche", "le dimanche", "petit mot au début seulement : inchangée"),
    ]
    for avant, attendu, nom in cas:
        obtenu = llm.prolonger_citation(avant, p)
        verifier(f"{nom} : « {avant} » -> « {attendu} »", obtenu == attendu, obtenu)
    long = {"interets": "J'aime le " + " ".join(f"mot{i}" for i in range(20)) + ".", "experiences": ""}
    obtenu = llm.prolonger_citation("J'aime le", long)
    verifier("12 mots ajoutés au plus", obtenu == "J'aime le " + " ".join(f"mot{i}" for i in range(12)), obtenu)
    fin = {"interets": "Je cherche un emploi dans.", "experiences": ""}
    verifier("rien après le petit mot (ponctuation) : inchangée", llm.prolonger_citation("un emploi dans", fin) == "un emploi dans")
    verifier("finit_par_petit_mot reconnaît « aux », « l' » et « à »",
             all(llm.finit_par_petit_mot(c) for c in ("grâce aux", "j'aime l'", "je pense à")))

    reponse = json.dumps({"pistes": [
        {"texte": "travail d'équipe", "citation": "j'aime travailler en", "source": "intérêts"},
        {"texte": "soccer", "citation": "Je fais partie d'une ligue de soccer", "source": "intérêts"}]})
    d = llm.lire_json_decoupage(reponse, p)
    verifier("le découpage prolonge les citations validées",
             [x["citation"] for x in d["pistes"]] == ["j'aime travailler en équipe et créer", "Je fais partie d'une ligue de soccer"],
             d["pistes"])
    verifier("aucune citation finale ne finit par un petit mot", not any(llm.finit_par_petit_mot(x["citation"]) for x in d["pistes"]))


def tests_d():
    import llm
    from streamlit.testing.v1 import AppTest

    print("\nD. Corrections de textes")

    def page(ecran, etat=None):
        at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=60)
        at.session_state["ecran"] = ecran
        for cle, valeur in (etat or {}).items():
            at.session_state[cle] = valeur
        at.run()
        return at

    at = page(0)
    texte = " ".join(m.value for m in at.markdown)
    verifier("consentement : nouveau point sur la mémoire",
             "- Rien de ce que tu écris n'est sauvegardé dans un compte ni sur un disque. Seuls tes votes « Utile » ou "
             "« Pas utile », anonymes, sont gardés pour évaluer le prototype. Pour aller plus vite, les résultats "
             "restent en mémoire jusqu'à l'arrêt de l'application." in texte
             and "restent seulement dans cette session" not in texte)
    at = page(2, {"rep_interets": "trop court"})
    at.button(key="bouton_suivant").click().run()
    verifier("intérêts : nouveau message",
             any("Écris au moins une phrase complète sur ce qui t&#x27;intéresse (10 mots minimum)." in m.value
                 or "Écris au moins une phrase complète sur ce qui t'intéresse (10 mots minimum)." in m.value
                 for m in at.markdown))
    attendus = {3: "Cette question est facultative. Tu peux la laisser vide.",
                4: "Cet écran est facultatif. Tu peux passer directement à la suite.",
                5: "Cet écran est facultatif. Tu peux passer directement à la suite.",
                6: "Cette question est facultative. Tu peux la laisser vide."}
    for ecran, attendu in attendus.items():
        infos = [i.value for i in page(ecran).info]
        verifier(f"écran {ecran} : encadré « {attendu[:28]}… »", infos == [attendu], infos)
    verifier("section des résultats : nouvelle phrase d'introduction",
             "Voici les idées que nous avons retenues dans tes réponses :" in interface.section_compris(
                 [{"texte": "t", "citation": "c"}]))
    app = (RACINE / "app.py").read_text(encoding="utf-8")
    verifier("note de bas de page", "Descriptions et appellations : SIPeC 2022, gouvernement du Canada. '\n"
             '            "Les domaines et les titres au singulier ont été ajoutés pour ce prototype.' in app)

    print("\nD5. Messages du plan B")
    court = {"interets": "J'aime la logistique et les camions de livraison.", "experiences": "Livreur.",
             "competences": ["Leadership"], "a_eviter": ""}
    long = {**court, "experiences": "Livreur pendant deux ans dans une entreprise de transport de "
            "meubles, puis commis à l'entrepôt où je préparais les commandes."}
    verifier("comptage des mots envoyés", llm.mots_envoyes(court) == 10 and llm.mots_envoyes(long) >= 25,
             (llm.mots_envoyes(court), llm.mots_envoyes(long)))
    original = llm.demander
    try:
        llm.demander = lambda *_a, **_k: {"texte": "pas du JSON", "fournisseur": "F", "fin": "stop",
                                          "jetons_total": 0, "secondes": 0}
        verifier("moins de 25 mots, réponse inutilisable -> « Ton texte est court… »",
                 llm.decouper_profil(court)["message"] == "Ton texte est court : nous avons utilisé tes phrases telles quelles.")
        verifier("25 mots ou plus, réponse inutilisable -> « Nous n'avons pas réussi… »",
                 llm.decouper_profil(long)["message"] == "Nous n'avons pas réussi à analyser ton texte en détail : "
                 "nous avons utilisé tes phrases telles quelles.")

        def panne(*_a, **_k):
            raise RuntimeError("service absent")

        llm.demander = panne
        verifier("service absent : message inchangé, même avec un long texte",
                 llm.decouper_profil(long)["message"] == llm.MESSAGE_SECOURS_SERVICE)
    finally:
        llm.demander = original


def tests_c2():
    import llm

    print("\nLot 4c2. Guillemets et compétences cochées dans l'explication")
    profil = {"interets": "J'aime travailler en équipe et créer des affiches.", "experiences": "Caissière dans une épicerie.",
              "competences": ["Leadership", "Organisation et gestion du temps", "Camping et plein air"], "a_eviter": ""}

    def ok(e):
        return llm.verifier_citation_explication(e, profil)

    verifier("guillemets français acceptés", ok("« créer des affiches » : ce métier conçoit.")[0])
    verifier("guillemets droits acceptés", ok('"créer des affiches" : ce métier conçoit.')[0])
    verifier("guillemets courbes acceptés", ok("“créer des affiches” : ce métier conçoit.")[0])
    verifier("« Tu as écrit » devant des guillemets droits", ok('Tu as écrit "caissiere dans une epicerie" : ce métier sert.')[0])
    verifier("les guillemets sont retirés avant la vérification",
             llm.citation_explication('"créer des affiches" : x') == "créer des affiches")
    verifier("compétences cochées citées : acceptées",
             ok('"compétences cochées : Leadership, Organisation et gestion du temps" : ce métier dirige.')[0])
    verifier("majuscules et accents ignorés pour les compétences",
             ok('"compétences cochées : leadership, ORGANISATION et gestion du temps" : ce métier dirige.')[0])
    verifier("« Autre compétence » (dans la liste du profil) acceptée",
             ok('"compétences cochées : Camping et plein air" : ce métier guide.')[0])
    refus = ok('"compétences cochées : Leadership, Négociation et vente" : ce métier négocie.')
    verifier("une compétence non cochée rend l'explication invalide", not refus[0] and "non cochée" in refus[1], refus)
    verifier("citation inventée : invalide", ok('"j\'adore la finance" : ce métier gère.') == (False, "introuvable"))
    verifier("sans aucune citation : invalide", ok("Tu aimes créer : ce métier conçoit.") == (False, "sans citation"))
    verifier("citation pas au début : invalide", not ok('Ce métier conçoit, comme "créer des affiches".')[0])
    codes = ["11", "22", "33", "44", "55"]
    bon = [{"code": c, "etiquette": llm.ETIQUETTE_PROCHE, "explication": e} for c, e in zip(codes, [
        '"créer des affiches" : a', '"caissière dans une épicerie" : b', '"compétences cochées : Leadership" : c',
        "« travailler en équipe » : d", '"travailler en équipe et créer" : e'])]
    verifier("lire_json_choix accepte les guillemets droits et les compétences cochées",
             len(llm.lire_json_choix(json.dumps({"choix": bon}), codes, True, profil)) == 5)
    bon[2]["explication"] = '"compétences cochées : Leadership, Rédaction" : c'
    try:
        llm.lire_json_choix(json.dumps({"choix": bon}), codes, True, profil)
        verifier("lire_json_choix refuse une compétence non cochée", False)
    except ValueError as e:
        verifier("lire_json_choix refuse une compétence non cochée", "non cochée" in str(e), str(e))
    consignes = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")
    verifier("consigne : 35 mots, et le code ne fait pas respecter la limite",
             "35 mots au plus" in consignes and "25 mots au plus" not in consignes)


if __name__ == "__main__":
    tests_a()
    tests_b()
    tests_c()
    tests_d()
    tests_c2()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
