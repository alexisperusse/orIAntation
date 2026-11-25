"""Tests HORS LIGNE du lot 4b (finition visuelle). Aucun appel réseau.

Utilisation, dans le dossier du projet :
    python scripts/tester_lot4b.py
"""

import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))

RESULTATS = []
# Plages Unicode des emojis et pictogrammes courants (dont ✅ ⏳ ⬜ 🧭).
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿⌀-⏿️]")


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


def tests_a():
    print("\nA. Aucun emoji")
    for fichier in ("app.py", "interface.py", ".streamlit/config.toml"):
        trouves = [(n, l.strip()[:60]) for n, l in enumerate((RACINE / fichier).read_text(encoding="utf-8").splitlines(), 1)
                   if EMOJI.search(l)]
        verifier(f"aucun emoji dans {fichier}", not trouves, trouves)
    import interface

    verifier("icône d'onglet dessinée dans le code (image 64 x 64)", getattr(interface.icone_onglet(), "size", None) == (64, 64))
    for nom in ("icone_crochet", "icone_en_cours", "icone_a_venir"):
        svg = getattr(interface, nom)()
        verifier(f"{nom} : un SVG aux couleurs de l'application", svg.startswith("<svg") and re.search("#0072ce|#9aa4b2", svg))
    verifier("les icônes Material de Streamlit sont masquées", '[data-testid="stIconMaterial"] { display: none' in interface.CSS)


def tests_b():
    print("\nB. Boîte d'analyse sur mesure")
    import interface

    etapes = ("Lecture de ton profil", "Recherche parmi 118 professions", "Choix de tes cinq pistes")
    boite = interface.boite_analyse(etapes, ["fait", "en_cours", "a_venir"], "Chargement du modèle de recherche (une seule fois)…")
    verifier("titre « Analyse de ton profil »", "Analyse de ton profil" in boite)
    verifier("les trois étapes, dans l'ordre", [boite.index(e) for e in etapes] == sorted(boite.index(e) for e in etapes))
    verifier("étape finie : cercle bleu avec crochet", interface.icone_crochet(22) + '<span class="oria-etape-texte">Lecture' in boite)
    verifier("étape en cours : cercle qui tourne", interface.icone_en_cours(22) + '<span class="oria-etape-texte">Recherche' in boite)
    verifier("étape à venir : cercle gris vide", interface.icone_a_venir(22) + '<span class="oria-etape-texte">Choix' in boite)
    note = boite.index("Chargement du modèle")
    verifier("le message du premier chargement est sous l'étape en cours, dans la même boîte",
             boite.index("Recherche parmi") < note < boite.index("Choix de tes") and 'class="oria-etape-note"' in boite)
    sans = interface.boite_analyse(etapes, ["en_cours", "a_venir", "a_venir"], "note")
    verifier("la note suit l'étape en cours (ici la 1re)", sans.index("note</span>") < sans.index("Recherche parmi"))
    verifier("état lisible par un lecteur d'écran", "(terminée)" in boite and "(en cours)" in boite and "(à venir)" in boite)
    fin = interface.analyse_terminee()
    verifier("fin : une seule ligne « Analyse terminée » avec un crochet", "Analyse terminée" in fin and interface.icone_crochet(18) in fin)
    verifier("animation CSS du cercle qui tourne", "@keyframes oria-tourne" in interface.CSS)
    app = (RACINE / "app.py").read_text(encoding="utf-8")
    verifier("plus de st.status ni de st.spinner dans app.py", "st.status(" not in app and "st.spinner(" not in app)
    verifier("le chargement du modèle n'a plus sa propre roue", 'show_spinner="Chargement' not in app)


def tests_c():
    print("\nC. Texte anglais des zones de texte")
    import interface

    verifier("l'instruction anglaise est cachée (tous les messages sauf le dernier)",
             '[data-testid="InputInstructions"] > span:not(:last-child) { display: none' in interface.CSS)
    verifier("le compteur (dernier message) reste visible", "span:last-child" not in interface.CSS.split("InputInstructions")[1][:80])
    verifier("rien n'est affiché sous « Autre compétence », qui n'a pas de compteur",
             '.st-key-rep_autre_competence [data-testid="InputInstructions"] { display: none' in interface.CSS)


if __name__ == "__main__":
    tests_a()
    tests_b()
    tests_c()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
