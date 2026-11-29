"""Essai F6 : réponses, précisions, profil du juge, 2e essai et plafond. Hors ligne, aucun appel."""
import json
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))
import essai_f6 as e  # noqa: E402
import juger_cartes as jc  # noqa: E402

echecs = 0


def verifier(nom, ok):
    global echecs
    echecs += not ok
    print(("OK   " if ok else "ECHEC ") + nom)


# Réponses réelles : 2 par profil, non vides, 1 500 caractères au plus.
reponses = e.lire_reponses()
verifier("réponses : 5 profils de l'essai", sorted(reponses) == sorted(e.PROFILS_ESSAI))
verifier("réponses : aucun problème", e.verifier_reponses(reponses) == [])
verifier("réponses : aucun texte de gabarit avalé", all("Question" not in r and "---" not in r
                                                          for l in reponses.values() for r in l))

# Précisions comme app.continuer_clarification.
verifier("précisions : jointes par un saut de ligne", e.precisions(["a ", "", " b"]) == "a\nb")
verifier("précisions : tout vide -> vide", e.precisions(["", "  "]) == "")
verifier("vérification : réponse trop longue", any("caractères" in p for p in
                                                   e.verifier_reponses({**reponses, "1": ["x" * 1501, "y"]})))
verifier("vérification : réponse manquante", any("au lieu de 2" in p for p in
                                                 e.verifier_reponses({**reponses, "2": ["x"]})))

# Profil du juge : celui du lot 8e, plus la ligne des précisions ; le reste de la consigne est identique.
profils, professions = jc.lire_profils(), jc.lire_professions()
pro = next(iter(professions.values()))
base = jc.messages_pertinence(profils["1"], pro)
modif = e.avec_precisions(jc.messages_pertinence(profils["1"], pro), profils["1"], "ligne 1\nligne 2")
verifier("juge : consigne système inchangée", base[0] == modif[0])
verifier("juge : précisions ajoutées après le profil", "Ce que je ne veux pas" in modif[1]["content"]
         and "\nPrécisions : ligne 1\nligne 2\n</profil>" in modif[1]["content"])
verifier("juge : profession inchangée", base[1]["content"].split("</profil>")[1] == modif[1]["content"].split("</profil>")[1])
verifier("juge : jamais la liste attendue", "professions_attendues" not in modif[1]["content"]
         and all(n not in modif[1]["content"] for n in profils["1"].get("professions_attendues", []) if n not in pro["titre"]))

# 2e essai et plafond, avec un compteur dans un dossier temporaire.
with tempfile.TemporaryDirectory() as d:
    chemin = Path(d) / "appels.json"
    c = {"tentatives": 0, "modele": 0, "juge": 0, "echecs": [], "illisibles": 0}
    e.time.sleep = lambda s: None
    essais = []

    def une_fois_rate():
        essais.append(1)
        if len(essais) == 1:
            raise RuntimeError("panne")
        return "ok"

    verifier("2e essai : réussit après un échec", e.tentative(c, "juge", une_fois_rate, 10, chemin) == "ok")
    verifier("2e essai : 2 tentatives comptées", c["tentatives"] == 2 and len(c["echecs"]) == 1)

    def toujours_rate():
        raise RuntimeError("panne")

    try:
        e.tentative(c, "modele", toujours_rate, 10, chemin)
        verifier("échec définitif : erreur relancée", False)
    except RuntimeError:
        verifier("échec définitif : erreur relancée après 2 essais", c["tentatives"] == 4
                 and c["echecs"][-1]["essai"] == 2)
    verifier("compteur écrit sur le disque", json.loads(chemin.read_text())["tentatives"] == 4)
    try:
        e.tentative(c, "juge", lambda: "ok", 4, chemin)
        verifier("plafond : arrêt net", False)
    except e.PlafondAtteint:
        verifier("plafond : arrêt net avant l'appel", c["tentatives"] == 4)

# Dossiers : jamais ceux de l'évaluation.
verifier("résultats séparés de evaluation/resultats", e.DOSSIER_RESULTATS != e.AVANT_RESULTATS
         and "essai_f6" in str(e.DOSSIER_RESULTATS))
verifier("jugements séparés de evaluation/jugements", e.DOSSIER_JUGEMENTS != e.AVANT_JUGEMENTS
         and "essai_f6" in str(e.DOSSIER_JUGEMENTS))
verifier("plafond de 200", e.PLAFOND == 200)
sys.exit(1 if echecs else 0)
