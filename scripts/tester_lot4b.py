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


if __name__ == "__main__":
    tests_a()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
