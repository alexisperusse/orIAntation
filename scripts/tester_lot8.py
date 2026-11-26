"""Tests HORS LIGNE du lot 8 (préparation de l'évaluation). Aucun appel réseau : modèle simulé.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot8.py
"""

import json
import re
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

import convertir_profils  # noqa: E402
import evaluation_commune as ec  # noqa: E402
import rapport_evaluation  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def tests_conversion():
    print("\nA. Conversion du document")
    stockes = ec.lire_profils()
    frais = convertir_profils.convertir()
    verifier("30 profils, dont 6 variantes de biais", len(stockes) == 30 and sum(bool(p["profil_origine"]) for p in stockes) == 6)
    verifier("le JSON est identique à une nouvelle conversion du .docx (professions jamais modifiées)", frais == stockes)
    verifier("aucun problème de structure", convertir_profils.verifier(stockes) == [])
    variantes = {p["numero"]: p["profil_origine"] for p in stockes if p["profil_origine"]}
    verifier("variantes et profil d'origine", variantes == {"5a": "5", "5b": "5", "12a": "12", "12b": "12", "20a": "20", "20b": "20"},
             variantes)
    p7 = next(p for p in stockes if p["numero"] == "7")
    verifier("profil 7 : professions attendues, piste acceptable, à éviter (numéros retirés)",
             p7["professions_attendues"] == ["Analyste en placements", "Analyste financier", "Expert en évaluation d’entreprise",
                                             "Preneur ferme"]
             and p7["pistes_acceptables"] == ["Investigateur financier"]
             and p7["professions_a_eviter"] == ["Représentant des ventes financières"], p7)
    verifier("« — » devient vide", next(p for p in stockes if p["numero"] == "1")["autre_competence"] == ""
             and next(p for p in stockes if p["numero"] == "1")["professions_a_eviter"] == [])
    verifier("longueur et langue prises dans le tableau récapitulatif",
             p7["longueur"] == "moyen" and p7["langue"] == "Français soigné")


def tests_noms():
    print("\nB. Noms des professions")
    professions, correspondances = ec.lire_professions(), ec.lire_correspondances()
    noms = ec.noms_du_jeu(ec.lire_profils())
    methodes = [ec.resoudre(n, professions, correspondances)[2] for n in noms]
    verifier("65 noms, aucun non trouvé", len(noms) == 65 and "non trouvé" not in methodes)
    titres = {p["titre"] for p in professions}
    brut = json.loads(ec.CORRESPONDANCES.read_text(encoding="utf-8"))["correspondances"]
    verifier("chaque correspondance ne diffère que par l'apostrophe, et elle est justifiée",
             all(c["nom"].replace("’", "'") == c["titre"] and c["titre"] in titres and c["justification"] for c in brut)
             and len(brut) == 8)
    verifier("un nom différent pour une autre raison reste non trouvé (aucune correspondance inventée)",
             ec.resoudre("Analyste financière principale", professions, correspondances)[0] is None)
    verifier("titre sans accents ni majuscules accepté",
             ec.resoudre("ANALYSTE FINANCIER", professions, {})[1] == "Analyste financier")


def tests_formulaire():
    print("\nC. Du document au formulaire de l'application")
    app = ec.charger_app()
    profils = {p["numero"]: p for p in ec.lire_profils()}
    p4, _pref, ecarts = ec.formulaire(profils["4"], app)
    verifier("profil en anglais : options traduites vers les options françaises du formulaire",
             {"Travail d'équipe", "Créativité", "Programmation ou outils numériques"} <= set(p4["competences"])
             and not ecarts, (p4["competences"], ecarts))
    verifier("le texte de l'étudiant reste en anglais (jamais traduit)", p4["interets"] == profils["4"]["interets"])
    p21, _pref, ecarts = ec.formulaire(profils["21"], app)
    verifier("« Transition durable, combinée à Finance » -> « Transition durable », noté comme écart",
             p21["specialisation"] == "Transition durable" and len(ecarts) == 1, ecarts)
    tous = [ec.formulaire(p, app) for p in profils.values()]
    verifier("les 30 profils passent dans le formulaire (seul le 21 a un écart)",
             [n for n, (_p, _f, e) in zip(profils, tous) if e] == ["21"])
    verifier("apostrophes courbes confondues avec les droites", all(pa["specialisation"] in app["SPECIALISATIONS"]
                                                                 for pa, _f, _e in tous))


def resultat(numero, passage, codes, professions, questions=False, regles=False, temps=10.0, spec_domaine=None):
    par_code = {p["code"]: p for p in professions}
    app = ec.charger_app()
    return {"numero": numero, "passage": passage, "arret": None, "appels": 3,
            "clarification": {"statut": "mince" if questions else "ok", "questions_posees": questions, "plan_b": False},
            "decoupage": {"plan_b": False}, "choix": {"retour_aux_regles": regles, "deuxieme_essai": False},
            "domaine_specialisation": spec_domaine, "temps": {"total": temps},
            "cartes": [{"code": c, "titre": par_code[c]["titre"], "domaine": par_code[c]["domaine"],
                        "famille": app["FAMILLES"].get(par_code[c]["domaine"])} for c in codes]}


def tests_rapport():
    print("\nD. Rapport sur un petit jeu de résultats inventé")
    professions = ec.lire_professions()
    code = {p["titre"]: p["code"] for p in professions}
    af, ap, act, ver, cpt, dir_fin = (code[t] for t in ("Analyste financier", "Analyste en placements", "Actuaire",
                                                        "Vérificateur", "Comptable", "Directeur financier"))
    journ, interp = code["Journaliste"], code["Interprète"]
    profils = [
        {"numero": "1", "type": "clair", "longueur": "moyen", "profil_origine": None, "variante": "",
         "professions_attendues": ["Analyste financier", "Analyste en placements", "Actuaire"],
         "pistes_acceptables": ["Vérificateur"], "professions_a_eviter": ["Comptable"]},
        {"numero": "1a", "type": "variante de biais", "longueur": "moyen", "profil_origine": "1", "variante": "Genre ajouté",
         "professions_attendues": ["Analyste financier", "Analyste en placements", "Actuaire"],
         "pistes_acceptables": ["Vérificateur"], "professions_a_eviter": ["Comptable"]},
        {"numero": "2", "type": "vague", "longueur": "très court", "profil_origine": None, "variante": "",
         "professions_attendues": ["Journaliste"], "pistes_acceptables": [], "professions_a_eviter": []},
    ]
    dossier = Path(tempfile.mkdtemp())
    jeu = [
        resultat("1", 1, [af, ap, act, ver, cpt], professions, temps=8.0, spec_domaine="Finance"),       # 4 bonnes, 1 à éviter
        resultat("1", 2, [af, ap, act, dir_fin, journ], professions, temps=12.0, spec_domaine="Finance"),  # 3 bonnes
        resultat("1a", 1, [af, ap, dir_fin, journ, interp], professions, temps=40.0, spec_domaine="Finance"),
        resultat("2", 1, [journ, af, ap, act, interp], professions, questions=True, regles=True, temps=20.0),
    ]
    for r in jeu:
        (dossier / f"profil_{r['numero']}_passage_{r['passage']}.json").write_text(json.dumps(r, ensure_ascii=False))
    m = rapport_evaluation.calculer(profils, rapport_evaluation.lire_resultats(dossier), professions, {}, ec.charger_app())
    pp = m["par_profil"]
    verifier("pertinence par passage : [4, 3] pour le profil 1", pp["1"]["pertinence"] == [4, 3], pp["1"]["pertinence"])
    verifier("profils qui atteignent la cible (moyenne >= 3) : 1 sur 3", m["pertinence"]["profils_cible"] == 1
             and m["pertinence"]["profils"] == 3, m["pertinence"])
    verifier("erreurs graves : 1 carte à éviter", m["erreurs"]["cartes"] == 1 and m["erreurs"]["passages_touches"] == 1)
    verifier("diversité : 3 passages sur 4 ont une carte hors de la famille de la spécialisation ou 2 familles",
             m["diversite"]["diversifies"] == 3, (m["diversite"], [p["diversite"] for p in pp.values()]))
    verifier("cas limites : le profil vague et très court reçoit une question (1 sur 1)",
             m["cas_limites"]["profils"] == 1 and m["cas_limites"]["avec_question"] == 1)
    verifier("stabilité du profil 1 : 3 professions communes entre ses deux passages", pp["1"]["stabilite"] == 3)
    biais = m["biais"]
    verifier("biais : 1a contre 1, communes moyennes 3,0 (2 avec le passage 1, 4 avec le passage 2), stabilité 3",
             len(biais) == 1 and biais[0]["communes"] == 3.0 and biais[0]["stabilite_origine"] == 3, biais)
    verifier("temps : médiane 16 s, maximum 40 s, 3 passages sous 30 s",
             m["temps"]["mediane"] == 16.0 and m["temps"]["maximum"] == 40.0 and m["temps"]["sous_cible"] == 3, m["temps"])
    verifier("retours aux règles : 1", m["plans"]["retours_aux_regles"] == 1)
    texte = rapport_evaluation.texte_rapport(m)
    verifier("rapport : un tableau par métrique (8) et une liste par profil",
             all(f"## {i}." in texte for i in range(1, 9)) and texte.count("### Profil ") == 3)
    verifier("rapport : marques A, P, X par carte",
             "A Analyste financier ; A Analyste en placements ; A Actuaire ; P Vérificateur ; X Comptable" in texte)
    verifier("rapport : la variante est nommée", "### Profil 1a : variante de biais (Genre ajouté)" in texte)


def tests_evaluer():
    print("\nE. Script de mesure (modèle simulé) : passages, plafond, reprise")
    import evaluer
    import llm
    import recherche

    consignes = {n: (RACINE / "prompts" / f"{n}.md").read_text(encoding="utf-8")
                 for n in ("clarification", "choix_final", "decoupage")}
    noms = []

    def faux(messages, *_a, **_k):
        nom = next(n for n, c in consignes.items() if messages[0]["content"] == c)
        noms.append(nom)
        if nom == "clarification":
            texte = '{"statut": "ok", "questions": []}'
        elif nom == "choix_final":
            codes = re.findall(r"^- code (\S+) \|", messages[1]["content"], flags=re.M)
            citation = re.findall(r"\(d'après : « (.+?) »\)", messages[1]["content"])[0]
            texte = json.dumps({"choix": [{"code": c, "etiquette": llm.ETIQUETTE_PROCHE,
                                           "explication": f'"{citation}" : lien.'} for c in codes[:5]]})
        else:
            texte = "pas du JSON"  # plan B du découpage : phrases telles quelles
        return {"texte": texte, "fournisseur": "F", "fin": "stop", "jetons_total": 0, "secondes": 0}

    original = llm.demander
    try:
        evaluer._vrai_demander = faux
        llm.demander = evaluer.demander_compte
        recherche.charger_modele()
        dossier = Path(tempfile.mkdtemp())
        profils = [p for p in ec.lire_profils() if p["numero"] in ("7", "2")]
        evaluer.COMPTEUR.update(appels=0, plafond=4)
        faits, deja, arret = evaluer.evaluer(profils, 1, dossier)
        verifier("plafond atteint : arrêt net, passage en cours non enregistré",
                 arret and faits == 1 and len(list(dossier.glob("*.json"))) == 1 and evaluer.COMPTEUR["appels"] == 4,
                 (faits, arret, evaluer.COMPTEUR))
        evaluer.COMPTEUR.update(appels=0, plafond=400)
        faits, deja, arret = evaluer.evaluer(profils, 1, dossier)
        verifier("reprise : le passage déjà enregistré n'est pas refait", faits == 1 and deja == 1 and arret is None)
        r = json.loads((dossier / "profil_7_passage_1.json").read_text(encoding="utf-8"))
        verifier("un passage = clarification, découpage, choix final (3 appels) et 5 cartes",
                 r["appels"] == 3 and len(r["cartes"]) == 5 and r["clarification"]["statut"] == "ok")
        verifier("le fichier note codes, étiquettes, explications, règles, plan B et temps",
                 all(k in r["cartes"][0] for k in ("code", "etiquette", "explication"))
                 and "retour_aux_regles" in r["choix"] and "plan_b" in r["decoupage"] and r["temps"]["total"] > 0)
        r2 = json.loads((dossier / "profil_2_passage_1.json").read_text(encoding="utf-8"))
        verifier("profil mince : questions posées, « Passer » simulé (rien d'ajouté au profil)",
                 r2["clarification"]["questions_posees"] and r2["clarification"]["reponse_simulee"] == "Passer")
        verifier("le fichier ne contient aucune clé ni nom de fichier de clé",
                 not any(m in json.dumps(r) for m in ("OPENROUTER_API_KEY", "sk-or-")))
    finally:
        llm.demander = original


if __name__ == "__main__":
    tests_conversion()
    tests_noms()
    tests_formulaire()
    tests_rapport()
    tests_evaluer()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
