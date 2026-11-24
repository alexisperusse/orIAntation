"""Connexion au modèle de langage Mistral Small 3.2, par OpenRouter.

La clé est lue dans le fichier caché du projet (variable OPENROUTER_API_KEY)
avec load_dotenv(). Elle n'est jamais affichée.

Chaque requête demande un fournisseur qui ne collecte pas les données
(provider: data_collection = "deny").

Test rapide, dans le terminal :
    python llm.py
"""

import os
import sys
import time

from dotenv import load_dotenv
from openai import OpenAI

URL_OPENROUTER = "https://openrouter.ai/api/v1"
MODELE = "mistralai/mistral-small-3.2-24b-instruct"
PREFERENCE_FOURNISSEUR = {"provider": {"data_collection": "deny"}}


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
