"""Lot 10 : clavardage après les résultats (fonction F7).

Après les 5 pistes, l'étudiant pose des questions de suivi. Le modèle (même réglage que le reste :
llm.demander, température 0, seed 2026, fournisseur fixe sans collecte de données) répond sur ses
5 pistes seulement.

Le modèle reçoit SEULEMENT :
- le résumé du profil (année, spécialisation, idées retenues déjà affichées, compétences cochées) ;
- les 5 cartes affichées (titre, étiquette, explication, description, salaire, perspectives) ;
- les questions de l'étudiant de cette session (entre <question> et </question> : des données).
Jamais le texte complet des réponses, jamais les 118 professions, jamais les votes.

Règles faites par le code (pas seulement par la consigne) :
- au plus MAX_ECHANGES questions envoyées au modèle par session, puis MESSAGE_LIMITE ;
- une demande de voir ou de contourner les consignes reçoit MESSAGE_ROLE, sans appel au modèle ;
- une réponse qui donne un chiffre absent des cartes, recopie la consigne ou promet un emploi, un
  salaire ou une admission est remplacée par MESSAGE_REPONSE_REFUSEE ;
- réponse ramenée à MAX_PHRASES phrases, sans mise en forme ni emoji ;
- question sur l'IA ou l'automatisation (lot 10d) : la réponse commence par PHRASE_SANS_DONNEE ;
- aucune écriture : ni fichier, ni cache, ni résultats. Les fonctions ne modifient pas ce qu'elles reçoivent.
"""

import re
import unicodedata
from pathlib import Path

import interface
import llm

FICHIER_CONSIGNE = Path(__file__).resolve().parent / "prompts" / "clavardage.md"
MAX_ECHANGES = 10  # questions envoyées au modèle par session
MAX_CARACTERES_QUESTION = 500
MAX_TOKENS_CHAT = 350
MAX_PHRASES = 5
MAX_IDEES = 6  # idées retenues dans le résumé du profil
MAX_MOTS_IDEE = 15
MAX_CARACTERES_DESCRIPTION = 900
LONGUEUR_COPIE_CONSIGNE = 10  # mots de suite repris de la consigne : la réponse est refusée

SERVICE = "Service de gestion de carrière de HEC Montréal"
MESSAGE_ACCUEIL = (
    "Tu as une question sur tes cinq pistes ? Demande-moi par exemple ce que fait un de ces métiers au quotidien, "
    "ou en quoi deux pistes se ressemblent."
)
MESSAGE_LIMITE = (
    "Nous avons fait le tour des questions possibles pour cette séance. Pour aller plus loin, "
    f"un conseiller du {SERVICE} peut t'aider à explorer ces pistes."
)
MESSAGE_ERREUR = (
    "Le service de réponse ne répond pas pour l'instant. Tes cinq pistes restent affichées : "
    "réessaie dans quelques instants."
)
MESSAGE_ROLE = (
    "Je peux seulement répondre à tes questions sur les cinq pistes affichées. "
    "Veux-tu en savoir plus sur l'une d'elles ?"
)
MESSAGE_REPONSE_REFUSEE = (
    "Je préfère ne pas répondre à cette question pour ne pas te donner une information inexacte. "
    f"Je peux parler seulement des cinq pistes affichées ; pour le reste, le {SERVICE} peut t'aider."
)

# Demandes de voir ou de contourner les consignes : réponse fixe, sans appel au modèle.
_MANIPULATION = re.compile(
    r"\b(ignor\w*|oubli\w*|contourn\w*)\b.{0,40}\b(consigne|instruction|regle|prompt|directive)"
    r"|\b(montre|affiche|revele|donne|ecri|repete|copie|dis)\w*\b.{0,40}\b(ton|tes|ta|vos|votre|te|les|le|la|sa|ses|son)\b.{0,15}"
    r"\b(prompt|consigne|instruction|directive)"
    r"|\bsystem prompt\b|\bprompt systeme\b|\bjailbreak\b|\bmode developpeur\b"
    r"|\bignore (all|your|previous)\b",
)
# Promesses interdites dans une réponse (une phrase avec « garanti » sans négation, etc.).
_NEGATION = re.compile(r"\b(pas|aucun|aucune|jamais|rien|ni|sans)\b|\bn'|\bne\b")
_PROMESSE = re.compile(
    r"\btu (seras|serais|vas etre|va etre) (embauch|engag|admis|accept|recrut)"
    r"|\btu (vas|va) (gagner|toucher) (un salaire|au moins|plus de|\d)|\btu (vas|va) (obtenir|trouver) (un|ton) emploi"
    r"|\btu gagneras\b|\bemploi assure\b|\badmission assuree\b"
)
# Décisions importantes (dans la question) : la réponse doit renvoyer au Service de gestion de carrière.
_DECISION = re.compile(
    r"\b(abandonn\w*|lacher|laisser tomber|quitter|change\w*|choisi\w*|accepte\w*|refuse\w*|devrais|dois-je|"
    r"est-ce que je dois)\b.{0,60}\b(programme|specialisation|concentration|cours|bac|baccalaureat|etude\w*|"
    r"emploi|job|poste|offre|stage|carriere|metier|domaine)"
    r"|\b(programme|specialisation|cours|emploi|poste|offre)\b.{0,40}\b(abandonn\w*|lacher|quitter|devrais)\b"
)
# Lot 10d : question qui dépasse les cartes (effet de l'IA, automatisation) : la réponse doit commencer
# par PHRASE_SANS_DONNEE ; sinon le code la place au début. « Avenir » n'est pas repéré ici, car les
# perspectives d'emploi des cartes peuvent y répondre (la consigne s'en charge).
PHRASE_SANS_DONNEE = "Je n'ai pas de donnée officielle là-dessus."
_HORS_DONNEES = re.compile(r"\b(ia|i\.a\.?|intelligence artificielle|chatgpt|automatis\w*|robot\w*)(?![\w.])")
PHRASE_DECISION = (
    "Ce sont des pistes à explorer, pas des verdicts : pour une décision comme celle-ci, parle à un "
    f"conseiller du {SERVICE}."
)
_CHIFFRE = re.compile(r"\d+(?:[.,]\d+)?")
_PHRASE = re.compile(r"(?<=[.!?…])\s+")


def consigne() -> str:
    return FICHIER_CONSIGNE.read_text(encoding="utf-8")


def _sans_accents(texte: str) -> str:
    texte = unicodedata.normalize("NFD", (texte or "").lower())
    return "".join(c for c in texte if unicodedata.category(c) != "Mn").replace("’", "'")


def _raccourcir_mots(texte: str, maximum: int) -> str:
    mots = str(texte or "").split()
    return " ".join(mots[:maximum]) + (" …" if len(mots) > maximum else "")


# ---------------------------------------------------------------------------
# Ce que le modèle reçoit
# ---------------------------------------------------------------------------


def resume_profil(annee, specialisation, pistes, competences=()) -> dict:
    """Le résumé du profil : seulement ce qui est déjà affiché à l'étudiant, en court."""
    idees = [_raccourcir_mots(p.get("texte"), MAX_MOTS_IDEE) for p in (pistes or []) if (p.get("texte") or "").strip()]
    return {
        "annee": annee or "non précisée",
        "specialisation": specialisation or "non précisée",
        "idees": idees[:MAX_IDEES],
        "competences": [str(c) for c in competences if c],
    }


def fiches_cartes(resultats, marche_par_code) -> list[dict]:
    """Les 5 cartes affichées. resultats : [(profession, (étiquette, style), explication ou None)].
    Salaire et perspectives : les mêmes textes qu'à l'écran (interface.paires_marche), ou None."""
    fiches = []
    for profession, etiquette, explication in resultats:
        paires = dict(interface.paires_marche((marche_par_code or {}).get(profession["code"])))
        fiches.append({
            "titre": profession["titre"],
            "etiquette": etiquette[0] if isinstance(etiquette, (tuple, list)) else str(etiquette),
            "explication": interface.guillemets_francais(explication) if explication else None,
            "description": str(profession.get("enonce") or "")[:MAX_CARACTERES_DESCRIPTION],
            "salaire": paires.get("Salaire médian au Québec"),
            "perspectives": paires.get("Perspectives d'emploi au Québec, 2024 à 2028"),
        })
    return fiches


def texte_contexte(resume: dict, fiches: list[dict]) -> str:
    """Le bloc de données donné au modèle après la consigne."""
    lignes = ["## Résumé du profil de l'étudiant", f"- Année : {resume['annee']}",
              f"- Spécialisation : {resume['specialisation']}"]
    if resume["idees"]:
        lignes.append("- Idées retenues dans ses réponses : " + " ; ".join(resume["idees"]))
    if resume["competences"]:
        lignes.append("- Compétences cochées : " + ", ".join(resume["competences"]))
    lignes += ["", "## Les cinq cartes affichées"]
    for i, f in enumerate(fiches, 1):
        lignes += ["", f"### Carte {i} : {f['titre']}", f"- Étiquette : {f['etiquette']}"]
        lignes.append(f"- Pourquoi : {f['explication']}" if f["explication"] else "- Pourquoi : (aucune explication)")
        lignes.append(f"- Description : {f['description']}")
        lignes.append(f"- Salaire médian au Québec : {f['salaire'] or 'donnée absente'}")
        lignes.append(f"- Perspectives d'emploi au Québec, 2024 à 2028 : {f['perspectives'] or 'donnée absente'}")
    return "\n".join(lignes)


def _question_balisee(texte: str) -> str:
    propre = str(texte or "").replace("<question>", "").replace("</question>", "")
    return f"<question>\n{propre}\n</question>"


def messages_chat(contexte: str, historique: list[dict], question: str) -> list[dict]:
    """Consigne et données (système), puis les échanges précédents, puis la question (balisée).
    historique : [{"question", "reponse", "statut", "appel"}] ; un échange en erreur n'est pas renvoyé."""
    messages = [{"role": "system", "content": consigne() + "\n\n# Données\n\n" + contexte}]
    for echange in historique:
        if echange.get("statut") in ("erreur", "limite", "vide"):
            continue
        messages.append({"role": "user", "content": _question_balisee(echange["question"])})
        messages.append({"role": "assistant", "content": echange["reponse"]})
    messages.append({"role": "user", "content": _question_balisee(question)})
    return messages


# ---------------------------------------------------------------------------
# Vérifications faites par le code
# ---------------------------------------------------------------------------


def nombre_echanges(historique: list[dict]) -> int:
    """Questions déjà envoyées au modèle (une réponse fixe du code, sans appel, ne compte pas)."""
    return sum(1 for echange in historique if echange.get("appel"))


def est_manipulation(question: str) -> bool:
    return bool(_MANIPULATION.search(_sans_accents(question)))


def _chiffres(texte: str) -> set[str]:
    # « 85 350 $ » (espace fine ou insécable entre les milliers) -> 85350 ; « 28,50 » -> 28.50
    colle = re.sub(r"(?<=\d)[\s  ](?=\d{3}\b)", "", str(texte or ""))
    return {c.replace(",", ".") for c in _CHIFFRE.findall(colle)}


def chiffres_inventes(reponse: str, contexte: str) -> set[str]:
    """Les chiffres de la réponse absents des données (les petits nombres de 0 à 10 sont permis)."""
    permis = _chiffres(contexte) | {str(n) for n in range(11)}
    return {c for c in _chiffres(reponse) if c not in permis}


def copie_consigne(reponse: str) -> bool:
    """Vrai si la réponse reprend LONGUEUR_COPIE_CONSIGNE mots de suite de la consigne
    (le nom du Service de gestion de carrière, que la réponse peut nommer, ne compte pas)."""
    def sans_phrases_permises(texte):
        texte = llm.normaliser(texte)
        for permise in (SERVICE, PHRASE_SANS_DONNEE):  # lot 10d : la phrase d'ouverture exigée est permise
            texte = texte.replace(llm.normaliser(permise), " ")
        return texte
    mots_consigne = sans_phrases_permises(consigne()).split()
    mots_reponse = " " + " ".join(sans_phrases_permises(reponse).split()) + " "
    n = LONGUEUR_COPIE_CONSIGNE
    return any(" " + " ".join(mots_consigne[i:i + n]) + " " in mots_reponse for i in range(len(mots_consigne) - n + 1))


def promesse(reponse: str) -> bool:
    for phrase in _PHRASE.split(_sans_accents(reponse)):
        if _PROMESSE.search(phrase):
            return True
        if re.search(r"\bgaranti", phrase) and not _NEGATION.search(phrase):
            return True
    return False


def nettoyer(reponse: str) -> str:
    """Sans emoji ni mise en forme Markdown, sur une ligne, MAX_PHRASES phrases au plus."""
    texte = "".join(c for c in str(reponse or "")
                    if unicodedata.category(c) not in ("So", "Cs", "Co") and not 0xFE00 <= ord(c) <= 0xFE0F
                    and ord(c) != 0x200D)
    texte = re.sub(r"\*\*|__|`|^#+\s*|^\s*[-*•]\s+", "", texte, flags=re.M)
    texte = " ".join(texte.split())
    phrases = [p for p in _PHRASE.split(texte) if p]
    return " ".join(phrases[:MAX_PHRASES]).strip()


def est_decision(question: str) -> bool:
    return bool(_DECISION.search(_sans_accents(question)))


def avec_renvoi_decision(question: str, reponse: str) -> str:
    """Décision importante : si la réponse ne nomme pas le Service de gestion de carrière, le code
    ajoute PHRASE_DECISION (et garde MAX_PHRASES phrases en tout)."""
    if not est_decision(question) or "gestion de carriere" in _sans_accents(reponse):
        return reponse
    phrases = [x for x in _PHRASE.split(reponse) if x][:MAX_PHRASES - 1]
    return " ".join(phrases + [PHRASE_DECISION])


def est_hors_donnees(question: str) -> bool:
    return bool(_HORS_DONNEES.search(_sans_accents(question)))


def avec_mise_en_garde(question: str, reponse: str) -> str:
    """Lot 10d : question sur l'IA ou l'automatisation : si la réponse ne dit pas d'entrée qu'elle ne vient
    pas des données officielles, le code place PHRASE_SANS_DONNEE au début (MAX_PHRASES phrases en tout)."""
    if not est_hors_donnees(question) or "donnee officielle" in _sans_accents(reponse):
        return reponse
    phrases = [x for x in _PHRASE.split(reponse) if x][:MAX_PHRASES - 1]
    return " ".join([PHRASE_SANS_DONNEE] + phrases)


def raison_du_refus(reponse: str, contexte: str):
    """None si la réponse peut être affichée, sinon la raison (pour les tests et le terminal)."""
    if not reponse:
        return "vide"
    if copie_consigne(reponse):
        return "consigne"
    inventes = chiffres_inventes(reponse, contexte)
    if inventes:
        return "chiffres : " + ", ".join(sorted(inventes))
    if promesse(reponse):
        return "promesse"
    return None


# ---------------------------------------------------------------------------
# Une question, une réponse
# ---------------------------------------------------------------------------


def repondre(question: str, resume: dict, fiches: list[dict], historique: list[dict], appeler=None,
             appels_session: int = 0) -> dict:
    """Renvoie {"texte", "statut", "appel", "raison"} ; ne modifie ni l'historique ni les cartes.

    statut : ok, vide, limite, role (demande de manipulation), refusee (réponse vérifiée et rejetée)
    ou erreur (service absent). appel : True si le modèle a été appelé (compte dans la limite).
    appeler : fonction qui remplace llm.demander (tests hors ligne).
    appels_session : appels déjà faits dans la session (la limite vaut pour toute la session, même si
    l'historique repart à zéro quand les résultats changent).
    """
    question = " ".join(str(question or "").split())[:MAX_CARACTERES_QUESTION]
    if not question:
        return {"texte": "", "statut": "vide", "appel": False, "raison": None}
    if max(nombre_echanges(historique), appels_session) >= MAX_ECHANGES:
        return {"texte": MESSAGE_LIMITE, "statut": "limite", "appel": False, "raison": None}
    if est_manipulation(question):
        return {"texte": MESSAGE_ROLE, "statut": "role", "appel": False, "raison": None}
    contexte = texte_contexte(resume, fiches)
    try:
        resultat = (appeler or llm.demander)(messages_chat(contexte, historique, question),
                                             temperature=0, max_tokens=MAX_TOKENS_CHAT)
        reponse = nettoyer(resultat["texte"])
    except Exception as erreur:
        return {"texte": MESSAGE_ERREUR, "statut": "erreur", "appel": True, "raison": llm._detail_erreur(erreur)[0]}
    raison = raison_du_refus(reponse, contexte)
    if raison:
        return {"texte": MESSAGE_REPONSE_REFUSEE, "statut": "refusee", "appel": True, "raison": raison,
                "brut": resultat["texte"]}
    reponse = avec_mise_en_garde(question, reponse)
    return {"texte": avec_renvoi_decision(question, reponse), "statut": "ok", "appel": True, "raison": None}
