"""Compare l'ancien découpage (par phrases) et le nouveau (par le modèle de langage).

Les quatre profils ci-dessous sont FICTIFS.

Utilisation, dans le dossier du projet :
    python scripts/tester_decoupage.py --montrer 1   -> affiche ce qui partirait chez OpenRouter
                                                       pour le profil 1, SANS rien envoyer
    python scripts/tester_decoupage.py --secours     -> teste le retour au découpage par phrases,
                                                       avec de fausses réponses, SANS réseau
    python scripts/tester_decoupage.py               -> lance le test des 4 profils (4 appels au modèle)
"""

import ast
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import llm  # noqa: E402
import recherche  # noqa: E402

CODES_SURVEILLES = {
    "62100.00": "Spécialiste des ventes techniques",
    "21221.00": "Spécialiste des systèmes commerciaux",
}

PROFILS = [
    {
        "nom": "Best Buy (vendeur en électronique, spécialisation TI)",
        "annee": "2e année",
        "specialisation": "Technologies de l'information",
        "interets": "J'aime la technologie, découvrir de nouvelles choses et partager mes connaissances. "
        "J'aime aider les gens à trouver ce dont ils ont besoin.",
        "experiences": "J'ai déjà été vendeur chez Best Buy. Je conseillais les clients sur les ordinateurs, "
        "les téléphones et les appareils électroniques.",
        "competences": ["Communication orale", "Négociation et vente", "Programmation ou outils numériques"],
        "environnement": "Hybride",
        "rythme": "Dynamique et rapide",
        "valeurs": ["Innovation", "Rémunération"],
        "a_eviter": "Je ne veux pas passer toute la journée seul devant un écran.",
    },
    {
        "nom": "Sport et camp de jour (spécialisation Marketing)",
        "annee": "1re année",
        "specialisation": "Marketing",
        "interets": "J'adore le sport, surtout le soccer. J'aime aider les autres et m'impliquer dans ma communauté.",
        "experiences": "Coach de soccer pour des enfants pendant trois étés. Animateur dans un camp de jour.",
        "competences": ["Communication orale", "Travail d'équipe", "Leadership"],
        "environnement": "Sur le terrain",
        "rythme": "Dynamique et rapide",
        "valeurs": ["Impact social"],
        "a_eviter": "",
    },
    {
        "nom": "Profil B (musique, écriture, festivals ; Je ne sais pas encore)",
        "annee": "2e année",
        "specialisation": "Je ne sais pas encore",
        "interets": "Je joue de la guitare et j'écoute beaucoup de musique. "
        "J'aime écrire des textes et des critiques d'albums.",
        "experiences": "Bénévole au Festival de jazz deux étés de suite. "
        "J'écris des articles pour le journal étudiant.",
        "competences": ["Rédaction", "Créativité", "Organisation et gestion du temps"],
        "environnement": "Hybride",
        "rythme": "Peu importe",
        "valeurs": ["Autonomie", "Impact social"],
        "a_eviter": "Je ne veux pas faire de comptabilité ni de vente à froid.",
    },
    {
        "nom": "Profil C (programmation et environnement, spécialisation TI)",
        "annee": "3e année",
        "specialisation": "Technologies de l'information",
        "interets": "J'aime programmer en Python et analyser des données. "
        "L'environnement et les changements climatiques me préoccupent beaucoup.",
        "experiences": "Stage en analyse de données dans une PME. "
        "Membre du comité vert de mon cégep, où j'ai organisé une campagne de recyclage.",
        "competences": ["Analyse de données", "Programmation ou outils numériques", "Résolution de problèmes"],
        "environnement": "Télétravail",
        "rythme": "Stable et prévisible",
        "valeurs": ["Impact social", "Équilibre vie travail"],
        "a_eviter": "Je ne veux pas travailler pour une pétrolière.",
    },
]


def charger_choix_de_app():
    """Prend dans app.py les constantes et la fonction choisir_resultats, sans lancer Streamlit."""
    source = (RACINE / "app.py").read_text(encoding="utf-8")
    noms = {"SPECIALISATION_VERS_DOMAINE", "FAMILLES", "PROCHE", "SPECIALISATION", "PISTE", "PREFIXE_COMPETENCES"}
    gardes = [
        noeud
        for noeud in ast.parse(source).body
        if (isinstance(noeud, ast.Assign) and any(getattr(c, "id", None) in noms for c in noeud.targets))
        or (isinstance(noeud, ast.FunctionDef) and noeud.name == "choisir_resultats")
    ]
    espace = {"re": re}
    exec(compile(ast.Module(body=gardes, type_ignores=[]), "app.py", "exec"), espace)
    return espace


APP = charger_choix_de_app()


def morceau_competences(profil):
    """Même morceau des compétences que dans app.py (compte seulement dans la fusion)."""
    return ("Mes compétences : " + ", ".join(profil["competences"]),) if profil["competences"] else ()


def cinq_professions(morceaux, profil):
    analyse = recherche.analyser_profil(morceaux, morceau_competences(profil), n=20)
    domaine = APP["SPECIALISATION_VERS_DOMAINE"].get(profil["specialisation"])
    return analyse, APP["choisir_resultats"](analyse, domaine)


def afficher_cinq(titre, choisies):
    print(f"\n  {titre}")
    for position, (p, (etiquette, _style)) in enumerate(choisies, 1):
        print(f"    {position}. {p['titre']} ({p['code']}) [{p['domaine']}] : {etiquette}")
        print(f"       liée à : « {p['morceau']} »")


def afficher_environnement(analyse, choisies):
    affichees = sum(p["domaine"] == "Environnement" for p, _ in choisies)
    candidates = [p["titre"] for p in analyse["candidates"] if p["domaine"] == "Environnement"]
    print(f"       Environnement : {affichees} profession(s) affichée(s) ; parmi les 20 candidates : {candidates}")


def afficher_surveilles(analyse, choisies):
    codes_candidates = [p["code"] for p in analyse["candidates"]]
    codes_classement = [p["code"] for p in analyse["classement"]]
    codes_affiches = {p["code"] for p, _ in choisies}
    for code, nom in CODES_SURVEILLES.items():
        affiche = "AFFICHÉE" if code in codes_affiches else "non affichée"
        cand = codes_candidates.index(code) + 1 if code in codes_candidates else "-"
        print(
            f"       {nom} ({code[:5]}) : {affiche}, "
            f"rang {cand} parmi les 20 candidates, rang {codes_classement.index(code) + 1} dans la fusion"
        )


def comparer():
    recherche.charger_modele()
    total_jetons = 0
    for numero, profil in enumerate(PROFILS, 1):
        print("\n" + "=" * 78)
        print(f"PROFIL {numero} : {profil['nom']}")
        print("=" * 78)

        nouveau = llm.decouper_profil(profil)
        if nouveau["message"]:
            print(f"\n  ({nouveau['message']} Raison : {nouveau['detail']})")
        else:
            total_jetons += nouveau["jetons_total"] or 0
            print(f"\n  Temps de réponse : {nouveau['secondes']:.2f} s ; jetons : {nouveau['jetons_total']}")
        print(f"\n  Pistes ({nouveau['methode']}) :")
        for piste in nouveau["pistes"]:
            print(f"    - {piste['texte']}  [{piste['source']}]")
            print(f"        citation : « {piste['citation']} »")
        print(f"  Pistes rejetées : {len(nouveau['rejetees'])}")
        for piste in nouveau["rejetees"]:
            print(f"    x {piste['texte']}  (citation : « {piste['citation']} » ; {piste['raison']})")
        print(f"  À éviter : {nouveau['a_eviter']}")

        analyse_n, choisies_n = cinq_professions([p["texte"] for p in nouveau["pistes"]], profil)
        afficher_cinq("5 professions :", choisies_n)
        if numero == 1:
            afficher_surveilles(analyse_n, choisies_n)
        if numero == 4:
            afficher_environnement(analyse_n, choisies_n)
    print(f"\nTotal des jetons pour les {len(PROFILS)} appels : {total_jetons}")


def montrer(numero):
    profil = {k: v for k, v in PROFILS[numero - 1].items() if k != "nom"}
    contenu = llm.requete(llm.messages_decoupage(profil), temperature=0, max_tokens=llm.MAX_TOKENS_DECOUPAGE)
    print(json.dumps(contenu, ensure_ascii=False, indent=2))


def tester_secours():
    """Vérifie le retour au découpage par phrases avec de fausses réponses. AUCUN appel réseau."""
    profil = PROFILS[0]
    phrases = llm.decoupage_par_phrases(profil)["pistes"]
    bonne = "J'ai déjà été vendeur chez Best Buy"
    fausses = {
        "texte qui n'est pas du JSON": "Voici les pistes : vente et technologie.",
        "JSON sans liste « pistes »": '{"resultat": []}',
        "citations inventées (0 valide)": json.dumps(
            {"pistes": [{"texte": "a", "citation": "j'adore la finance"}, {"texte": "b", "citation": "pilote d'avion"}]}
        ),
        "1 seule citation valide sur 3": json.dumps(
            {"pistes": [{"texte": "vente", "citation": bonne}, {"texte": "b", "citation": "x"}, {"texte": "c"}]}
        ),
        "appel réseau échoué": RuntimeError("connexion impossible"),
    }
    original = llm.demander
    reussis = 0
    try:
        for nom, fausse in fausses.items():
            def faux_demander(*_args, _fausse=fausse, **_kwargs):
                if isinstance(_fausse, Exception):
                    raise _fausse
                return {"texte": _fausse, "jetons_total": 0, "secondes": 0.0}

            llm.demander = faux_demander  # remplace l'appel réseau par la fausse réponse
            resultat = llm.decouper_profil(profil)
            ok = resultat["methode"] == "phrases" and resultat["pistes"] == phrases and resultat["message"]
            reussis += bool(ok)
            print(f"  {'OK ' if ok else 'ÉCHEC'} {nom} -> {resultat['methode']} ({resultat['detail']})")

        # Contrôle inverse : 2 citations valides (majuscules et ponctuation différentes) -> acceptée.
        valide = json.dumps(
            {
                "pistes": [
                    {"texte": "vente", "citation": "J'AI DÉJÀ ÉTÉ VENDEUR, CHEZ BEST BUY!"},
                    {"texte": "aide", "citation": "aider les gens à trouver ce dont ils ont besoin"},
                    {"texte": "inventée", "citation": "je rêve d'être pilote"},
                ],
                "a_eviter": [],
            }
        )
        llm.demander = lambda *_a, **_k: {"texte": valide, "jetons_total": 0, "secondes": 0.0}
        resultat = llm.decouper_profil(profil)
        ok = resultat["methode"] == "modele" and len(resultat["pistes"]) == 2 and len(resultat["rejetees"]) == 1
        reussis += bool(ok)
        print(f"  {'OK ' if ok else 'ÉCHEC'} 2 citations valides sur 3 -> {resultat['methode']}, "
              f"{len(resultat['pistes'])} gardées, {len(resultat['rejetees'])} rejetée")
    finally:
        llm.demander = original

    # Vérification assouplie des citations, sur le profil C.
    profil_c = PROFILS[3]
    citations = {
        # (citation, attendu) : True = acceptée, False = rejetée
        "J'aime analyser des données": True,  # raccourcie, mêmes mots dans une phrase
        "j'aime PROGRAMMER en python !": True,  # majuscules et ponctuation différentes
        "Stage en analyse de données dans une PME. Membre du comité vert": True,  # copiée sur 2 phrases
        "J'aime analyser des données environnementales": False,  # mot absent du profil
        "programmer en Python pour l'environnement": False,  # mots pris dans 2 phrases différentes
        "travailler pour une pétrolière": False,  # vient de « ce que tu ne veux pas »
        "le et des": False,  # aucun mot important
    }
    print("\n  Vérification des citations (profil C) :")
    for citation, attendu in citations.items():
        accepte = llm.citation_trouvee(citation, profil_c)
        ok = accepte == attendu
        reussis += ok
        print(f"  {'OK ' if ok else 'ÉCHEC'} « {citation} » -> {'acceptée' if accepte else 'rejetée'}")

    # Citations tolérantes (lot 2) : texte court avec fautes, comme le profil de développement 9.
    profil_9 = {"interets": "jaime les camion pis la logistique", "experiences": "livreur 1 an",
                "competences": ["Organisation et gestion du temps"], "a_eviter": ""}
    citations_9 = {
        "j'aime les camions": True,  # apostrophe et pluriel ajoutés par le modèle
        "J'aime les camion pis la logistique": True,  # apostrophe et majuscule ajoutées
        "jaime la logistique": True,  # raccourcie
        "Livreur, 1 an.": True,  # ponctuation
        "j'aime conduire des camions": False,  # mot inventé (« conduire »)
        "j'adore la mécanique": False,  # citation inventée
        "gestion des stocks": False,  # citation inventée
    }
    print("\n  Citations tolérantes (texte court avec fautes) :")
    for citation, attendu in citations_9.items():
        accepte = llm.citation_trouvee(citation, profil_9)
        ok = accepte == attendu
        reussis += ok
        print(f"  {'OK ' if ok else 'ÉCHEC'} « {citation} » -> {'acceptée' if accepte else 'rejetée'}")

    print(f"\n  {reussis} test(s) réussi(s) sur {len(fausses) + 1 + len(citations) + len(citations_9)}.")
    print(f"  Message affiché à l'étudiant : « {llm.MESSAGE_SECOURS} »")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--montrer":
        montrer(int(sys.argv[2]))
    elif len(sys.argv) == 2 and sys.argv[1] == "--secours":
        tester_secours()
    else:
        comparer()
