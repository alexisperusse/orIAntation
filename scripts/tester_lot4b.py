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


def tests_d():
    print("\nD. Page des résultats")
    import json

    import interface
    import llm
    from tester_lot4 import ETAT_RESULTATS, faux_modele, nouvelle_page

    carte = interface.carte_profession("proche", "Proche de ce que tu as écrit", "Comptable",
                                       "Tu as écrit « trésorier » : ce métier tient les comptes.",
                                       "Les comptables planifient et tiennent les comptes.", ["comptable agréé", "vérificateur"], "Comptabilité")
    ordre = [carte.index(m) for m in ('class="oria-pilule', 'class="oria-carte-titre"', 'class="oria-pourquoi"',
                                      'class="oria-carte-description"', 'class="oria-carte-details"')]
    verifier("ordre : pastille, titre, « Pourquoi : », description, détails", ordre == sorted(ordre), ordre)
    verifier("appellations et domaine dans les détails en petit et en gris",
             "Exemples d&#x27;appellations d&#x27;emploi : comptable agréé ; vérificateur<br>Domaine : Comptabilité" in carte
             or "Exemples d'appellations d'emploi : comptable agréé ; vérificateur<br>Domaine : Comptabilité" in carte, carte)
    verifier("« Pourquoi : » mis en valeur (fond bleu pâle et barre à gauche)",
             re.search(r"\.oria-pourquoi \{[^}]*background: #e8f1fa; border-left: 4px solid #0072ce", interface.CSS))
    sans = interface.carte_profession("piste", "Piste moins évidente", "Comptable", None, "Description.", [], "Comptabilité")
    verifier("sans explication (règles d'affichage) : pas de « Pourquoi : »", "oria-pourquoi" not in sans)
    piege = interface.section_compris([{"texte": "<b>gras</b>", "citation": "J'écris <script>alert(1)</script>\n\nfin"}])
    verifier("les textes de l'étudiant sont échappés dans la section", "<script>" not in piege and "&lt;script&gt;" in piege)
    verifier("une ligne vide dans un texte ne coupe pas le HTML", "\n" not in piege)
    verifier("même marge intérieure pour les cartes et la section (même carte blanche st-key-carte)",
             '.stApp [class*="st-key-carte"] {' in interface.CSS)

    original = llm.demander
    try:
        llm.demander = faux_modele(json.dumps({"pistes": [
            {"texte": "organiser des événements", "citation": "J'aime organiser des événements", "source": "intérêts"},
            {"texte": "festival de musique", "citation": "Bénévole au festival de musique", "source": "expériences"}]}))
        at = nouvelle_page(ETAT_RESULTATS, ecran=7)
        textes = [m.value for m in at.markdown]
        cartes = [m for m in textes if 'class="oria-carte"' in m]
        verifier("5 cartes, chacune avec « Pourquoi : »", len(cartes) == 5 and all("oria-pourquoi" in c for c in cartes))
        verifier("aucune ligne « Liée à » ni « D'après » sur les cartes",
                 not any("Liée à" in c or "après :" in c for c in cartes))
        verifier("les citations restent dans la section « Ce que nous avons compris »",
                 any("oria-compris" in m and "D'après : « J&#x27;aime organiser des événements »" in m for m in textes))
        boutons = [at.button(key=k) for k in ("bouton_fin_precedent", "bouton_modifier", "bouton_recommencer")]
        verifier("les trois boutons de fin, dans cet ordre",
                 [b.label for b in boutons] == ["Précédent", "Modifier mes réponses", "Recommencer à zéro"])
    finally:
        llm.demander = original
    app = (RACINE / "app.py").read_text(encoding="utf-8")
    fin = app[app.index("Trois colonnes de même largeur"):app.index("html(interface.banniere_fin())")]
    verifier("trois colonnes de même largeur, trois boutons qui remplissent leur colonne",
             "st.columns(3)" in fin and fin.count('width="stretch"') == 3)
    verifier("le bouton « Recommencer à zéro » n'est plus poussé à droite (clé hors de « bouton_suivant »)",
             'key="bouton_recommencer"' in fin)


if __name__ == "__main__":
    tests_a()
    tests_b()
    tests_c()
    tests_d()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
