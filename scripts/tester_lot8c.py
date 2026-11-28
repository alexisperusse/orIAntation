"""Tests HORS LIGNE du lot 8c (diagnostic des résultats de l'évaluation). Aucun appel au modèle.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot8c.py
"""

import json
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

import diagnostic_evaluation as diag  # noqa: E402
import evaluation_commune as ec  # noqa: E402
import rapport_evaluation  # noqa: E402

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def passage(numero, n, cartes, professions, app, regles=False, candidates=None):
    par_code = {p["code"]: p for p in professions}
    r = {"numero": numero, "passage": n, "choix": {"retour_aux_regles": regles},
         "cartes": [{"code": c, "titre": par_code[c]["titre"], "domaine": par_code[c]["domaine"],
                     "famille": app["FAMILLES"].get(par_code[c]["domaine"]), "etiquette": "Proche de ce que tu as écrit",
                     "explication": None if regles else f'"j\'aime les chiffres" : ce métier {i}.'}
                    for i, c in enumerate(cartes)]}
    if candidates is not None:
        r["candidates"] = [{"code": c} for c in candidates]
    return r


def jeu(avec_candidates=False):
    professions, app = ec.lire_professions(), ec.charger_app()
    code = {p["titre"]: p["code"] for p in professions}
    af, ap, act, ver, cpt, dfin, journ, interp, redac = (code[t] for t in (
        "Analyste financier", "Analyste en placements", "Actuaire", "Vérificateur", "Comptable", "Directeur financier",
        "Journaliste", "Interprète", "Rédacteur (non technique)"))
    profils = [
        {"numero": "1", "type": "clair", "longueur": "moyen", "profil_origine": None,
         "professions_attendues": ["Analyste financier", "Analyste en placements", "Actuaire"],
         "pistes_acceptables": ["Vérificateur"], "professions_a_eviter": ["Comptable"]},
        {"numero": "2", "type": "vague", "longueur": "très court", "profil_origine": None,
         "professions_attendues": ["Journaliste", "Directeur financier"], "pistes_acceptables": [], "professions_a_eviter": []},
        {"numero": "3", "type": "clair", "longueur": "long", "profil_origine": None,
         "professions_attendues": ["Analyste financier"], "pistes_acceptables": [], "professions_a_eviter": []},
    ]
    cand = (lambda cs: cs) if avec_candidates else (lambda cs: None)
    resultats = {
        "1": [passage("1", 1, [af, ap, act, ver, cpt], professions, app),                 # 4 bonnes, 1 à éviter
              passage("1", 2, [af, ap, act, dfin, journ], professions, app)],             # 3 bonnes
        "2": [passage("2", 1, [journ, interp, redac, af, ap], professions, app, regles=True,
                      candidates=cand([journ, interp, redac, af, ap, dfin])),               # 1 bonne ; Directeur financier candidat
              passage("2", 2, [interp, redac, af, ap, act], professions, app,
                      candidates=cand([interp, redac, af, ap, act]))],                      # 0 bonne
        "3": [passage("3", 1, [interp, redac, journ, act, ver], professions, app)],       # 0 bonne
    }
    return profils, resultats, professions, app, code


def tests():
    print("\nA. Pertinence par type")
    profils, resultats, professions, app, code = jeu()
    d = diag.analyser(profils, resultats, professions, {}, app)
    verifier("type « clair » : 2 profils, moyenne (4 + 3 + 0) / 3", d["par_type"]["clair"]["profils"] == 2
             and abs(d["par_type"]["clair"]["moyenne"] - 7 / 3) < 1e-9, d["par_type"]["clair"])
    verifier("type « clair » : 1 profil sur 2 à la cible, 1 carte à éviter",
             d["par_type"]["clair"]["cible"] == 1 and d["par_type"]["clair"]["a_eviter"] == 1)
    verifier("cas particuliers (« vague ») séparés des autres", d["particuliers"]["profils"] == 1 and d["ordinaires"]["profils"] == 2)
    verifier("la liste des cas particuliers est fixe", set(diag.CAS_PARTICULIERS) == {
        "vague", "contradictoire", "étudiant international ou arrivé récemment au Québec", "variante de biais"})
    verifier("par longueur aussi (« très court » n'est pas un type)", d["par_longueur"]["très court"]["profils"] == 1)

    print("\nB. Manques des profils sous la cible")
    numeros = [s["numero"] for s in d["sous_cible"]]
    verifier("profils sous la cible : 2 et 3 (le 1 est à 3,5)", numeros == ["2", "3"], numeros)
    s2 = next(s for s in d["sous_cible"] if s["numero"] == "2")
    verifier("sans candidates enregistrées : cause « inconnue »", not d["candidates_enregistrees"]
             and all(m["cause"].startswith("inconnue") for m in s2["manques"]))
    journ = next(m for m in s2["manques"] if m["titre"] == "Journaliste")
    verifier("profession vue à 1 passage sur 2 : manque partiel", journ["vue"] == 1 and journ["passages"] == 2)
    dfin = next(m for m in s2["manques"] if m["titre"] == "Directeur financier")
    verifier("même famille : les cartes obtenues de Finance et comptabilité sont listées (sans équivalence inventée)",
             "Analyste financier" in dfin["meme_famille"] and "Journaliste" not in dfin["meme_famille"], dfin)
    d2 = diag.analyser(*jeu(avec_candidates=True)[:3], {}, app)
    m2 = {m["titre"]: m["cause"] for s in d2["sous_cible"] if s["numero"] == "2" for m in s["manques"]}
    verifier("avec candidates : Directeur financier candidat mais pas choisi -> choix final", m2["Directeur financier"] == "choix final", m2)

    print("\nC. Cartes à éviter")
    verifier("1 carte à éviter, avec explication et citation", len(d["a_eviter"]) == 1
             and d["a_eviter"][0]["titre"] == "Comptable" and d["a_eviter"][0]["citation"] == "j'aime les chiffres", d["a_eviter"])

    print("\nD. Mesure complémentaire")
    co = d["complementaire"]
    verifier("passages avec au moins une profession attendue ou acceptable : 3 sur 5", co == {"passages": 5, "au_moins_une": 3}, co)

    texte = diag.texte(d)
    verifier("le diagnostic a les quatre parties", all(f"## {p}." in texte for p in "ABCD"))
    verifier("le diagnostic dit que les candidates ne sont pas enregistrées", "ne sont pas enregistrées" in texte)

    print("\nLecture seule")
    dossier = Path(tempfile.mkdtemp())
    for numero, passages in resultats.items():
        for r in passages:
            (dossier / f"profil_{numero}_passage_{r['passage']}.json").write_text(json.dumps(r, ensure_ascii=False))
    avant = {p.name: p.read_bytes() for p in dossier.iterdir()}
    diag.analyser(profils, rapport_evaluation.lire_resultats(dossier), professions, {}, app)
    verifier("les fichiers de résultats ne sont pas modifiés", avant == {p.name: p.read_bytes() for p in dossier.iterdir()})
    script = (RACINE / "scripts" / "diagnostic_evaluation.py").read_text(encoding="utf-8")
    verifier("le script n'importe ni llm ni recherche (aucun appel possible)",
             "import llm" not in script and "import recherche" not in script)


if __name__ == "__main__":
    tests()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
