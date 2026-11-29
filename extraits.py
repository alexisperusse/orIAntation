"""Lot 13 : une seule règle pour raccourcir un extrait (le « Pourquoi : » des cartes et du PDF).

Le « Pourquoi » reprend souvent un bout de la description SIPeC, que le modèle a reçue coupée
(llm.fiche_candidate). Il pouvait donc finir par « …des entreprises, le. ». Règle :
1. si le texte tient dans la limite (ou s'il n'y a pas de limite), il est gardé entier ;
2. sinon, coupe à la fin de la dernière phrase complète qui tient ;
3. sinon, coupe au dernier mot entier, retire la ponctuation et les petits mots qui traînent
   à la fin, puis ajoute « … ».
Dans tous les cas, un texte qui finit par un petit mot suivi d'un point (« le. », « ou. ») ou de
« … » est réparé de la même façon : jamais de « mot. » après une coupe.
"""

import re

PETITS_MOTS = {"le", "la", "les", "l", "de", "d", "du", "des", "ou", "et", "à", "au", "aux", "en",
               "un", "une", "comme"}
POINTS = "…"
_PONCTUATION_FIN = "   ,;:.«»\"“”'’-–—(" + POINTS
_FIN_DE_PHRASE = re.compile(r"[.!?](?= )")
_ESPACES = re.compile(r"[^\S  ]+")  # espaces ordinaires, tabulations, retours à la ligne


def _sans_petits_mots(texte):
    """Retire la ponctuation et les petits mots qui traînent à la fin."""
    mots = texte.rstrip(_PONCTUATION_FIN).split(" ")
    while len(mots) > 1 and mots[-1].lower().rstrip("'’") in PETITS_MOTS:
        mots.pop()
        mots[-1] = mots[-1].rstrip(_PONCTUATION_FIN)
    return " ".join(mots).rstrip(_PONCTUATION_FIN)


def _fin_coupee(texte):
    """Vrai si le texte se termine par « … » ou par un petit mot suivi d'un point."""
    if texte.endswith(POINTS) or texte.endswith("..."):
        return True
    mots = texte.rstrip(" .").split(" ")
    return texte.endswith(".") and len(mots) > 1 and mots[-1].lower().rstrip("'’") in PETITS_MOTS


def couper_extrait(texte, limite=None):
    """L'extrait raccourci selon la règle du lot 13 (voir le haut du fichier)."""
    texte = _ESPACES.sub(" ", str(texte or "")).strip(" ")  # garde les espaces insécables des « »
    if _fin_coupee(texte):
        texte = _sans_petits_mots(texte) + POINTS
    if limite is None or len(texte) <= limite:
        return texte
    fins = [m.end() for m in _FIN_DE_PHRASE.finditer(texte) if m.end() <= limite]
    if fins:
        return texte[: fins[-1]]
    coupe = texte[: max(limite - 1, 1)]
    if " " in coupe:
        coupe = coupe.rsplit(" ", 1)[0]
    return _sans_petits_mots(coupe) + POINTS
