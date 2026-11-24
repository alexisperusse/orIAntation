"""Connexion au modèle de langage Mistral Small 3.2, par OpenRouter.

La clé est lue dans le fichier caché du projet (variable OPENROUTER_API_KEY)
avec load_dotenv(). Elle n'est jamais affichée.

Chaque requête demande un fournisseur qui ne collecte pas les données
(provider: data_collection = "deny").

Test rapide, dans le terminal :
    python llm.py
"""

import json
import os
import re
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

URL_OPENROUTER = "https://openrouter.ai/api/v1"
MODELE = "mistralai/mistral-small-3.2-24b-instruct"
PREFERENCE_FOURNISSEUR = {"provider": {"data_collection": "deny"}}

DOSSIER_PROMPTS = Path(__file__).resolve().parent / "prompts"
NOMBRE_MAX_PISTES = 6
MESSAGE_SECOURS = (
    "Le modèle de langage n'a pas pu découper ton profil : "
    "on utilise le découpage par phrases à la place."
)


class CleManquante(RuntimeError):
    """La clé OpenRouter est absente ou vide."""


def client_openrouter() -> OpenAI:
    """Crée le client OpenRouter. La clé n'est jamais affichée."""
    load_dotenv()
    cle = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not cle:
        raise CleManquante(
            "La clé OpenRouter est introuvable. Vérifie que le fichier caché "
            "du projet contient une ligne OPENROUTER_API_KEY= suivie de ta clé."
        )
    return OpenAI(base_url=URL_OPENROUTER, api_key=cle)


def requete(messages: list[dict], temperature: float = 0.2, max_tokens: int = 500) -> dict:
    """Le contenu exact envoyé à OpenRouter (sans la clé, qui part dans l'en-tête)."""
    return {
        "model": MODELE,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        **PREFERENCE_FOURNISSEUR,
    }


def demander(messages: list[dict], temperature: float = 0.2, max_tokens: int = 500) -> dict:
    """Envoie des messages au modèle et renvoie la réponse, les jetons et le temps."""
    client = client_openrouter()
    debut = time.perf_counter()
    reponse = client.chat.completions.create(
        model=MODELE,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        extra_body=PREFERENCE_FOURNISSEUR,
    )
    duree = time.perf_counter() - debut
    usage = reponse.usage
    return {
        "texte": (reponse.choices[0].message.content or "").strip(),
        "jetons_entree": usage.prompt_tokens if usage else None,
        "jetons_sortie": usage.completion_tokens if usage else None,
        "jetons_total": usage.total_tokens if usage else None,
        "secondes": duree,
    }


# ---------------------------------------------------------------------------
# Tâche a : découper le profil en pistes de recherche
# ---------------------------------------------------------------------------


def decouper_en_phrases(texte: str) -> list[str]:
    """Découpage actuel (copie de celui de app.py) : coupe aux . ! ? et aux retours à la ligne."""
    morceaux = re.split(r"[.!?\n]+", texte or "")
    return [m.strip() for m in morceaux if len(m.strip()) >= 3]


def _liste(valeur) -> str:
    if isinstance(valeur, (list, tuple)):
        return ", ".join(v for v in valeur if v) or "(rien)"
    return (valeur or "").strip() or "(rien)"


def message_profil(profil: dict) -> str:
    """Met le profil du formulaire en texte pour le modèle."""
    return "\n".join(
        [
            "Profil de l'étudiant :",
            f"- Année : {_liste(profil.get('annee'))}",
            f"- Spécialisation envisagée : {_liste(profil.get('specialisation'))}",
            f"- Intérêts : {_liste(profil.get('interets'))}",
            f"- Expériences : {_liste(profil.get('experiences'))}",
            f"- Compétences : {_liste(profil.get('competences'))}",
            f"- Environnement de travail préféré : {_liste(profil.get('environnement'))}",
            f"- Rythme préféré : {_liste(profil.get('rythme'))}",
            f"- Valeurs importantes : {_liste(profil.get('valeurs'))}",
            f"- Ce que l'étudiant ne veut pas : {_liste(profil.get('a_eviter'))}",
        ]
    )


def messages_decoupage(profil: dict) -> list[dict]:
    """Les consignes (prompts/decoupage.md) suivies du profil."""
    consignes = (DOSSIER_PROMPTS / "decoupage.md").read_text(encoding="utf-8")
    return [
        {"role": "system", "content": consignes},
        {"role": "user", "content": message_profil(profil)},
    ]


def lire_json_decoupage(texte: str) -> dict:
    """Vérifie la réponse du modèle. Lève ValueError si elle ne respecte pas le format."""
    texte = texte.strip()
    # Certains modèles entourent le JSON d'un bloc de code ```json ... ``` : on l'enlève.
    texte = re.sub(r"^```(?:json)?\s*|\s*```$", "", texte)
    donnees = json.loads(texte)  # lève une ValueError si ce n'est pas du JSON
    if not isinstance(donnees, dict):
        raise ValueError("La réponse n'est pas un objet JSON.")

    pistes = []
    for piste in donnees.get("pistes") or []:
        if isinstance(piste, dict) and isinstance(piste.get("texte"), str) and piste["texte"].strip():
            source = piste.get("source")
            pistes.append(
                {
                    "texte": piste["texte"].strip(),
                    "source": source.strip() if isinstance(source, str) else "",
                }
            )
    if not pistes:
        raise ValueError("Aucune piste valide dans la réponse.")

    a_eviter = donnees.get("a_eviter") or []
    if not isinstance(a_eviter, list):
        raise ValueError("« a_eviter » n'est pas une liste.")
    return {
        "pistes": pistes[:NOMBRE_MAX_PISTES],
        "a_eviter": [m.strip() for m in a_eviter if isinstance(m, str) and m.strip()],
    }


def decoupage_par_phrases(profil: dict) -> dict:
    """La méthode de secours : une piste par phrase des intérêts et des expériences."""
    pistes = [{"texte": p, "source": "intérêts"} for p in decouper_en_phrases(profil.get("interets"))]
    pistes += [{"texte": p, "source": "expériences"} for p in decouper_en_phrases(profil.get("experiences"))]
    return {"pistes": pistes, "a_eviter": decouper_en_phrases(profil.get("a_eviter"))}


def decouper_profil(profil: dict) -> dict:
    """Découpe le profil avec le modèle de langage (température 0).

    Si l'appel échoue ou si la réponse n'est pas un JSON valide, revient
    automatiquement au découpage par phrases.

    Renvoie un dictionnaire :
    - pistes   : liste de {"texte", "source"}
    - a_eviter : liste de mots clés
    - methode  : « modele » ou « phrases »
    - message  : None, ou un court message à afficher discrètement
    - detail   : la raison du retour au découpage par phrases (pour le terminal)
    - jetons_total, secondes : pour le suivi (None si le modèle n'a pas répondu)
    """
    resultat = None
    try:
        resultat = demander(messages_decoupage(profil), temperature=0, max_tokens=600)
        decoupage = lire_json_decoupage(resultat["texte"])
        return {
            **decoupage,
            "methode": "modele",
            "message": None,
            "detail": None,
            "jetons_total": resultat["jetons_total"],
            "secondes": resultat["secondes"],
        }
    except Exception as erreur:  # appel raté, clé manquante ou JSON invalide
        return {
            **decoupage_par_phrases(profil),
            "methode": "phrases",
            "message": MESSAGE_SECOURS,
            "detail": f"{type(erreur).__name__} : {erreur}" if isinstance(erreur, (ValueError, CleManquante)) else type(erreur).__name__,
            "jetons_total": resultat["jetons_total"] if resultat else None,
            "secondes": resultat["secondes"] if resultat else None,
        }


def tester_connexion() -> None:
    """Un seul appel très court pour vérifier que tout fonctionne."""
    try:
        resultat = demander(
            [{"role": "user", "content": "Réponds en une seule phrase, en français : « Bonjour, je suis prêt. »"}],
            temperature=0,
            max_tokens=30,
        )
    except CleManquante as erreur:
        print(erreur)
        sys.exit(1)

    print("Réponse :", resultat["texte"])
    print(
        f"Jetons : {resultat['jetons_entree']} envoyés, "
        f"{resultat['jetons_sortie']} reçus, {resultat['jetons_total']} au total"
    )
    print(f"Temps de réponse : {resultat['secondes']:.2f} s")


if __name__ == "__main__":
    tester_connexion()
