"""Tests HORS LIGNE de la stabilité et de l'observabilité du découpage. Aucun appel réseau.

Un faux client OpenRouter remplace le vrai. On vérifie :
1. le contenu de la requête : fournisseur fixe, sans repli, seed, data_collection deny ;
2. l'observabilité : réponse brute, fournisseur, pistes rejetées, indication du plan B ;
3. le plan B quand le fournisseur ne répond pas (erreur HTTP ou connexion impossible) ;
4. le cache de l'application (en mémoire, clé = texte exact envoyé, plan B jamais gardé) ;
5. que profils_dev/rejouer.py ne passe pas par ce cache.

Utilisation, dans le dossier du projet :
    python scripts/tester_stabilite.py
"""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import httpx2 as httpx  # la bibliothèque HTTP utilisée par openai
import openai

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "profils_dev"))

import llm  # noqa: E402

PROFIL = {
    "interets": "J'aime la technologie et partager mes connaissances.",
    "experiences": "J'ai déjà été vendeur chez Best Buy.",
    "competences": ["Communication orale"],
    "a_eviter": "",
}
VALIDE = json.dumps(
    {
        "pistes": [
            {"texte": "vente de produits technologiques", "citation": "J'ai déjà été vendeur chez Best Buy", "source": "expériences"},
            {"texte": "partage de connaissances", "citation": "J'aime la technologie et partager mes connaissances", "source": "intérêts"},
            {"texte": "piloter des avions", "citation": "je rêve d'être pilote", "source": "intérêts"},
        ],
        "a_eviter": [],
    }
)
UNE_SEULE_VALIDE = json.dumps(
    {
        "pistes": [
            {"texte": "vente", "citation": "J'ai déjà été vendeur chez Best Buy", "source": "expériences"},
            {"texte": "finance", "citation": "j'adore la finance", "source": "intérêts"},
            {"texte": "avions", "citation": "je rêve d'être pilote", "source": "intérêts"},
        ]
    }
)

RESULTATS = []


def verifier(nom, condition, detail=""):
    RESULTATS.append(bool(condition))
    print(f"  {'OK ' if condition else 'ÉCHEC'} {nom}" + (f"  ({detail})" if detail and not condition else ""))


class FauxClient:
    """Imite openai.OpenAI : garde la requête reçue et renvoie une réponse ou lève une erreur."""

    def __init__(self, reponse=None, erreur=None, fournisseur="DeepInfra"):
        self.requetes = []
        self.reponse, self.erreur, self.fournisseur = reponse, erreur, fournisseur
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    def create(self, **kwargs):
        self.requetes.append(kwargs)
        if self.erreur:
            raise self.erreur
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=self.reponse), finish_reason="stop")],
            usage=SimpleNamespace(prompt_tokens=900, completion_tokens=100, total_tokens=1000),
            provider=self.fournisseur,
        )


def avec_client(client):
    llm.client_openrouter = lambda: client
    return client


def erreur_http(code):
    requete = httpx.Request("POST", "https://openrouter.ai/api/v1/chat/completions")
    return openai.APIStatusError("fournisseur indisponible", response=httpx.Response(code, request=requete), body=None)


def tests_llm():
    original = llm.client_openrouter
    try:
        print("\n1. Contenu de la requête")
        client = avec_client(FauxClient(VALIDE))
        llm.decouper_profil(PROFIL)
        envoye = client.requetes[0]
        fournisseur = envoye["extra_body"]["provider"]
        verifier("fournisseur fixe : deepinfra", fournisseur.get("order") == ["deepinfra"], fournisseur)
        verifier("sans repli : allow_fallbacks = false", fournisseur.get("allow_fallbacks") is False)
        verifier("confidentialité gardée : data_collection = deny", fournisseur.get("data_collection") == "deny")
        verifier(f"seed fixe ({llm.SEED})", envoye.get("seed") == llm.SEED)
        verifier("température 0", envoye.get("temperature") == 0)
        verifier("llm.requete montre les mêmes réglages",
                 llm.requete([], 0, 600)["provider"] == fournisseur and llm.requete([], 0, 600)["seed"] == llm.SEED)

        print("\n2. Observabilité (réponse valide, 1 piste inventée)")
        d = llm.decouper_profil(PROFIL)
        verifier("plan B non utilisé", d["plan_b"] is False and d["methode"] == "modele")
        verifier("réponse brute disponible", d["brut"] == VALIDE)
        verifier("fournisseur disponible", d["fournisseur"] == "DeepInfra")
        verifier("raison de fin disponible", d["fin"] == "stop")
        verifier("2 pistes gardées, 1 rejetée", len(d["pistes"]) == 2 and len(d["rejetees"]) == 1)
        verifier("raison du rejet enregistrée",
                 d["rejetees"] and d["rejetees"][0]["raison"] == "citation introuvable dans le profil"
                 and d["rejetees"][0]["citation"] == "je rêve d'être pilote")

        print("\n3. Pistes rejetées gardées même quand le plan B est utilisé")
        avec_client(FauxClient(UNE_SEULE_VALIDE))
        d = llm.decouper_profil(PROFIL)
        verifier("plan B utilisé (1 piste valide sur 3)", d["plan_b"] is True and d["methode"] == "phrases")
        verifier("les 2 pistes rejetées sont enregistrées", len(d["rejetees"]) == 2, d["rejetees"])
        verifier("la réponse brute et le fournisseur restent disponibles",
                 d["brut"] == UNE_SEULE_VALIDE and d["fournisseur"] == "DeepInfra")

        print("\n4. Plan B quand le fournisseur ne répond pas")
        phrases = llm.decoupage_par_phrases(PROFIL)["pistes"]
        for nom, erreur in [
            ("fournisseur indisponible (HTTP 503)", erreur_http(503)),
            ("aucun fournisseur permis (HTTP 404)", erreur_http(404)),
            ("connexion impossible", openai.APIConnectionError(request=httpx.Request("POST", "https://openrouter.ai"))),
        ]:
            avec_client(FauxClient(erreur=erreur))
            d = llm.decouper_profil(PROFIL)
            ok = d["plan_b"] and d["pistes"] == phrases and d["message"] == llm.MESSAGE_SECOURS_SERVICE and d["brut"] is None
            verifier(f"{nom} -> plan B", ok, d.get("detail"))
        verifier("le code HTTP est noté dans le détail", "503" in str(
            (avec_client(FauxClient(erreur=erreur_http(503))), llm.decouper_profil(PROFIL))[1]["detail"]))
    finally:
        llm.client_openrouter = original


def fichiers_du_projet():
    return {
        (str(p), p.stat().st_mtime)
        for p in RACINE.rglob("*")
        if p.is_file() and ".venv" not in p.parts and "__pycache__" not in p.parts and ".git" not in p.parts
    }


def tests_cache():
    import streamlit as st
    from streamlit.testing.v1 import AppTest

    print("\n5. Cache de l'application (en mémoire)")
    appels = []
    original = llm.demander

    consignes_choix = (RACINE / "prompts/choix_final.md").read_text(encoding="utf-8")
    consignes_clarification = (RACINE / "prompts/clarification.md").read_text(encoding="utf-8")

    def faux_demander(reponse):
        def demander(messages, *_a, **_k):
            # Depuis le lot 3, chaque page fait aussi un appel pour le choix final :
            # on compte ici seulement les appels du découpage.
            # Lot 7 : l'appel de clarification n'est pas compté non plus.
            if messages[0]["content"] not in (consignes_choix, consignes_clarification):
                appels.append(1)
            return {"texte": reponse, "fournisseur": "DeepInfra", "fin": "stop", "jetons_total": 0, "secondes": 0.0}
        return demander

    def session(etat):
        """Une NOUVELLE session (comme un nouvel onglet), sur la page de résultats."""
        at = AppTest.from_file(str(RACINE / "app.py"), default_timeout=180)
        at.session_state["ecran"] = 7
        for cle, valeur in etat.items():
            at.session_state[cle] = valeur
        at.run()
        return at

    etat = {
        "rep_specialisation": "Technologies de l'information",
        "rep_interets": PROFIL["interets"],
        "rep_experiences": PROFIL["experiences"],
        "rep_competence_1": True,
    }
    avant = fichiers_du_projet()
    try:
        st.cache_resource.clear()
        llm.demander = faux_demander(VALIDE)
        at1 = session(etat)
        verifier("1re session : 1 appel au modèle", len(appels) == 1 and not at1.exception, [e.value for e in at1.exception])
        at2 = session(etat)
        verifier("2e session, même profil : aucun nouvel appel (cache)", len(appels) == 1)
        def titres(at):  # lot 4b : les cartes sont en HTML
            import re

            return re.findall(r'class="oria-carte-titre"[^>]*>([^<]+)<', " ".join(m.value for m in at.markdown))

        titres1 = titres(at1)
        verifier("même profil -> mêmes 5 professions", len(titres1) == 5 and titres1 == titres(at2), titres1)
        session({**etat, "rep_interets": "J'aime la musique."})
        verifier("profil différent -> nouvel appel", len(appels) == 2)

        st.cache_resource.clear()
        appels.clear()
        llm.demander = faux_demander("pas du JSON")
        session(etat)
        session(etat)
        verifier("résultat du plan B jamais gardé : 2 sessions -> 2 appels", len(appels) == 2)

        verifier("aucun fichier créé ni modifié dans le projet", fichiers_du_projet() == avant)

        print("\n6. rejouer.py ne passe pas par le cache")
        import rejouer

        appels.clear()
        llm.demander = faux_demander(VALIDE)
        rejouer.decouper(PROFIL)
        rejouer.decouper(PROFIL)
        verifier("2 rejeux du même profil -> 2 vrais appels", len(appels) == 2)
    finally:
        llm.demander = original
        st.cache_resource.clear()


if __name__ == "__main__":
    tests_llm()
    tests_cache()
    print(f"\n{sum(RESULTATS)} test(s) réussi(s) sur {len(RESULTATS)}.")
    sys.exit(0 if all(RESULTATS) else 1)
