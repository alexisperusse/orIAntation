# Prototype d'assistant d'exploration de carrière (projet de cours fictif).
# Aucune donnée n'est sauvegardée : les réponses restent seulement en mémoire
# pendant la session (st.session_state).
# Service externe : à la page de résultats, les intérêts, les expériences, les
# compétences et « ce que tu ne veux pas » sont envoyés au modèle Mistral Small 3.2
# par OpenRouter (llm.py), avec un fournisseur qui ne collecte pas les données.
# Seule exception à « rien n'est sauvegardé » (lot 5) : les votes « Utile » / « Pas utile » des
# cartes, anonymes, sont ajoutés à evaluation/retroaction.csv (date, code, étiquette, vote).
# Le choix final reçoit aussi la spécialisation, l'année et les préférences de travail
# (environnement, rythme, valeurs : contexte secondaire, lot 4d).

import collections
import copy
import csv
import datetime
import hashlib
import json
import os
import threading
from pathlib import Path

import streamlit as st

import chat
import export_pdf
import interface
import llm
import recherche

st.set_page_config(page_title="orIAntation", page_icon=interface.icone_onglet())

NOMBRE_ECRANS_FORMULAIRE = 6

# Liens externes (s'ouvrent dans un nouvel onglet). Académos : mentorat en ligne, sous chaque carte.
URL_ACADEMOS = "https://academos.qc.ca"

# Données de marché (lot 6) : affichées seulement. Elles ne passent ni dans la recherche, ni dans le
# choix final : elles ne sont jamais ajoutées aux professions envoyées au modèle.
FICHIER_MARCHE = Path(__file__).resolve().parent / "data_prototype" / "marche.csv"
NOTE_MARCHE = (
    "Ces chiffres décrivent la profession en général, pas ta situation. Les salaires peuvent être horaires ou "
    "annuels selon la profession. Sources : Emploi Québec, Perspectives d'emploi par profession 2024-2028 "
    "(Données Québec, licence CC BY 4.0), et Emploi et Développement social Canada, Guichet Emplois, édition 2026, "
    "périodes de référence de 2021 à 2025."
)
# Bannière « Ta prochaine étape » : Service de gestion de carrière de HEC Montréal.
URL_GESTION_CARRIERE = "https://www.hec.ca/etudiants/soutien-ressources/gestion-carriere/index.html"

# Rétroaction (lot 5) : une ligne par vote. Aucun texte de l'étudiant, aucune piste, aucune explication.
# La variable ORIATATION_RETROACTION permet de tester sans toucher au vrai fichier.
FICHIER_RETROACTION = Path(
    os.environ.get("ORIATATION_RETROACTION", Path(__file__).resolve().parent / "evaluation" / "retroaction.csv")
)
ENTETE_RETROACTION = ["date_heure", "code_profession", "etiquette", "vote"]
VOTES = {"utile": "Utile", "pas_utile": "Pas utile"}  # valeur écrite dans le fichier -> texte du bouton

TITRES_ECRANS = {
    1: "Ton parcours",
    2: "Tes intérêts",
    3: "Tes expériences",
    4: "Tes compétences",
    5: "Tes préférences de travail",
    6: "Ce que tu ne veux pas",
}

PROGRAMMES = ["B.A.A. (Baccalauréat en administration des affaires)"]
ANNEES = ["1re année", "2e année", "3e année"]
SPECIALISATIONS = [
    "Je ne sais pas encore",
    "Affaires internationales",
    "Analyse d'affaires – technologies de l'information",
    "Comptabilité professionnelle",
    "Économie appliquée",
    "Économie appliquée, finance et mathématiques",
    "Entrepreneuriat",
    "Finance",
    "Gestion de projets",
    "Gestion des opérations et de la logistique",
    "Gestion des ressources humaines",
    "Intelligence d'affaires",
    "Management",
    "Marketing",
    "Science des données et analytique d'affaires",
    "Transition durable",
]
COMPETENCES = [
    "Analyse de données",
    "Communication orale",
    "Rédaction",
    "Travail d'équipe",
    "Leadership",
    "Résolution de problèmes",
    "Créativité",
    "Organisation et gestion du temps",
    "Programmation ou outils numériques",
    "Négociation et vente",
    "Langues autres que le français et l'anglais",
    "Gestion de projet",
]
ENVIRONNEMENTS = ["Bureau", "Hybride", "Télétravail", "Sur le terrain"]
RYTHMES = ["Stable et prévisible", "Dynamique et rapide", "Peu importe"]
VALEURS = [
    "Impact social",
    "Équilibre vie travail",
    "Rémunération",
    "Innovation",
    "Autonomie",
    "Stabilité d'emploi",
    "Évolution rapide de carrière",
]

# Lien entre la spécialisation choisie à l'écran 1 et un domaine de professions.csv.
# (Notre classement, pas une donnée officielle.) « Je ne sais pas encore » n'a pas
# de domaine : la règle de la piste moins évidente ne s'applique pas.
SPECIALISATION_VERS_DOMAINE = {
    "Je ne sais pas encore": None,
    "Affaires internationales": "Affaires internationales",
    "Analyse d'affaires – technologies de l'information": "Technologies de l'information",
    "Comptabilité professionnelle": "Comptabilité",
    # Cas incertains (choix du lot 4, à confirmer) : aucun domaine n'est exactement le bon.
    "Économie appliquée": "Affaires internationales",  # contient Économiste et analyste des politiques économiques
    "Économie appliquée, finance et mathématiques": "Finance",
    "Entrepreneuriat": "Entrepreneuriat",
    "Finance": "Finance",
    "Gestion de projets": "Gestion et management",
    "Gestion des opérations et de la logistique": "Opérations et logistique",
    "Gestion des ressources humaines": "Ressources humaines",
    "Intelligence d'affaires": "Technologies de l'information",  # Scientifique des données, Analyste de bases de données
    "Management": "Gestion et management",
    "Marketing": "Marketing et ventes",
    "Science des données et analytique d'affaires": "Technologies de l'information",
    "Transition durable": "Environnement",  # seulement 4 professions dans ce domaine
}

# Familles de domaines voisins (notre classement, pas une donnée officielle).
# Une « piste moins évidente » doit venir d'une AUTRE famille.
FAMILLES = {
    "Finance": "Finance et comptabilité",
    "Comptabilité": "Finance et comptabilité",
    "Marketing et ventes": "Marketing et communications",
    "Communications": "Marketing et communications",
    "Gestion et management": "Gestion et organisation",
    "Ressources humaines": "Gestion et organisation",
    "Opérations et logistique": "Gestion et organisation",
    "Entrepreneuriat": "Gestion et organisation",
    "Technologies de l'information": "Technologies",
    "Affaires internationales": "International",
    "Culture": "Création et culture",
    "Design": "Création et culture",
    "Éducation": "Société",
    "Santé et services sociaux": "Société",
    "Environnement": "Société",
    "Sports et loisirs": "Société",
}

NOMBRE_CANDIDATES = 20
# Début du morceau des compétences (texte cherché par BGE-M3 : ne pas le changer
# sans recalculer les résultats). À l'écran, il est remplacé par une phrase plus claire.
PREFIXE_COMPETENCES = "Mes compétences : "
NOMBRE_APPELLATIONS = 3

# Étiquettes affichées sur chaque profession : (texte, style de pilule dans interface.py).
# Texte toujours #002855 : sur blanc avec contour #0072ce, sur #8fe2b0, sur #f2f0a1.
PROCHE = ("Proche de ce que tu as écrit", "proche")
SPECIALISATION = ("Dans ta spécialisation", "specialisation")
PISTE = ("Piste moins évidente", "piste")

NOTE_PROGRAMME = "Le prototype couvre le B.A.A. La maîtrise et le doctorat s'ajouteront dans le produit final."
NOTE_TRANSITION_DURABLE = "Transition durable : demi-spécialisation, toujours combinée à une autre."
# Encadrés des écrans facultatifs (3 et 6 : une question ; 4 et 5 : tout l'écran).
NOTE_QUESTION_FACULTATIVE = "Cette question est facultative. Tu peux la laisser vide."
NOTE_ECRAN_FACULTATIF = "Cet écran est facultatif. Tu peux passer directement à la suite."

# Les trois étapes de l'analyse, affichées dans la boîte d'analyse (interface.boite_analyse).
ETAPES_ANALYSE = ("Lecture de ton profil", "Recherche parmi 118 professions", "Choix de tes cinq pistes")
MESSAGE_PREMIER_CHARGEMENT = "Chargement du modèle de recherche (une seule fois)…"

ACCROCHE = (
    "Tes intérêts, tes expériences et tes forces ont quelque chose à dire. "
    "Prends quelques minutes pour explorer des métiers qui te ressemblent."
)


def html(contenu):
    """Affiche du HTML fixe (jamais un texte tapé par l'étudiant)."""
    st.markdown(contenu, unsafe_allow_html=True)

# "ecran" retient où l'utilisateur se trouve :
# 0 = consentement, 1 à 6 = formulaire, 7 = résultats.
if "ecran" not in st.session_state:
    st.session_state.ecran = 0

# Toutes les réponses ont un nom qui commence par "rep_".
# Streamlit efface normalement les réponses d'un écran quand il n'est plus affiché.
# Ces deux lignes lui demandent de les garder en mémoire pendant la session.
for cle in [c for c in st.session_state.keys() if str(c).startswith("rep_")]:
    st.session_state[cle] = st.session_state[cle]


def aller_a(numero):
    st.session_state.ecran = numero


def recommencer_a_zero():
    """Vide TOUT ce que la session garde : réponses, découpage mémorisé, consentement, écran.

    Le visiteur suivant ne doit rien voir de la personne d'avant. Les caches du
    serveur (st.cache_resource et st.cache_data) ne sont pas vidés : ils sont
    partagés entre les sessions et ne contiennent aucun lien avec une personne.
    """
    for cle in list(st.session_state.keys()):
        del st.session_state[cle]
    # À la prochaine exécution, « ecran » est recréé à 0 (écran du consentement).


def suivant_interets():
    """« Suivant » de l'écran des intérêts : toujours actif, mais on reste sur l'écran
    (avec un message sous la zone de texte) tant qu'il y a moins de 10 mots."""
    if interets_suffisants(st.session_state.get("rep_interets")):
        st.session_state.pop("avertir_interets", None)
        aller_a(3)
    else:
        st.session_state["avertir_interets"] = True


def boutons_navigation(numero, suivant_permis=True):
    # Une rangée « distribuée » : « Précédent » collé à gauche, « Suivant » collé à droite du cadre.
    with st.container(horizontal=True, horizontal_alignment="distribute", key="navigation"):
        st.button("Précédent", on_click=aller_a, args=(numero - 1,), key="bouton_precedent")
        if numero == 2:  # intérêts : bouton toujours actif, la vérification se fait au clic
            au_clic, arguments = suivant_interets, ()
        else:
            au_clic, arguments = aller_a, (numero + 1,)
        st.button(
            "Suivant",
            on_click=au_clic,
            args=arguments,
            disabled=not suivant_permis,
            type="primary",
            key="bouton_suivant",
        )


TEXTE_CONSENTEMENT = (
    "- Ce prototype a été créé dans le cadre d'un cours à HEC Montréal.\n"
    "- Pour trouver tes pistes, tes intérêts, tes expériences, tes compétences, ce que "
    "tu ne veux pas, tes préférences de travail, ta spécialisation et ton année sont envoyés à un modèle de langage "
    "(Mistral Small 3.2, par OpenRouter). "
    "Si l'outil te pose des questions de précision, tes réponses sont envoyées aussi. "
    "Si tu utilises l'assistant IA, le modèle reçoit aussi tes questions, un résumé de ton profil et tes cinq pistes. "
    "N'écris pas ton nom ni d'informations personnelles.\n"
    "- Rien de ce que tu écris n'est sauvegardé dans un compte ni sur un disque. "
    "Tes échanges avec l'assistant IA restent en mémoire pendant ta session. "
    "Le PDF est fabriqué en mémoire, puis téléchargé, sans copie gardée. "
    "Pour aller plus vite, les résultats restent en mémoire jusqu'à l'arrêt de l'application.\n"
    "- Nous demandons au fournisseur du modèle de ne pas conserver ces données (réglage actuel du projet).\n"
    "- Seuls tes votes « Utile » ou « Pas utile », anonymes, sont gardés, pour améliorer le prototype. "
    "Ils n'influencent jamais le modèle.\n"
    "- Les professions proposées sont des pistes à explorer, pas des décisions. "
    "Pour en parler, le Service de gestion de carrière reste la bonne personne."
)


def afficher_consentement():
    html(interface.banniere_accueil(ACCROCHE))
    with st.container(key="carte_consentement"):
        st.subheader("Avant de commencer", anchor=False)
        st.markdown(TEXTE_CONSENTEMENT)
        accepte = st.checkbox("J'ai lu ces informations et j'accepte de continuer.", key="consentement")
        st.button("Commencer", on_click=aller_a, args=(1,), disabled=not accepte, type="primary")


def ecran_parcours():
    st.write("Pour commencer, parle-nous un peu de toi.")
    programme = st.selectbox(
        "Programme", PROGRAMMES, index=None, placeholder="Choisis ton programme", key="rep_programme"
    )
    st.caption(NOTE_PROGRAMME)
    annee = st.selectbox(
        "Année", ANNEES, index=None, placeholder="Choisis ton année", key="rep_annee"
    )
    specialisation = st.selectbox(
        "Spécialisation envisagée",
        SPECIALISATIONS,
        index=None,
        placeholder="Choisis une spécialisation",
        key="rep_specialisation",
    )
    st.caption(NOTE_TRANSITION_DURABLE)
    tout_rempli = programme is not None and annee is not None and specialisation is not None
    if not tout_rempli:
        st.caption("Réponds aux trois questions pour passer à la suite.")
    return tout_rempli


LIMITE_CARACTERES = 1500  # chaque zone de texte ; Streamlit affiche le compteur « n/1500 »
MIN_MOTS_INTERETS = 10  # les intérêts sont obligatoires : au moins 10 mots
MESSAGE_INTERETS_COURTS = (
    f"Écris au moins une phrase complète sur ce qui t'intéresse ({MIN_MOTS_INTERETS} mots minimum)."
)


def compter_mots(texte):
    return len((texte or "").split())


def interets_suffisants(texte):
    """Vrai si le texte des intérêts compte au moins MIN_MOTS_INTERETS mots."""
    return compter_mots(texte) >= MIN_MOTS_INTERETS


def ecran_interets():
    st.write(
        "Qu'est-ce que tu aimes faire et apprendre, dans tes études comme dans ta vie ? "
        "Écris librement, il n'y a pas de mauvaise réponse."
    )
    st.caption(
        "Par exemple : j'aime organiser des événements, je m'intéresse à l'environnement "
        "et je joue de la guitare."
    )
    st.text_area("Tes intérêts", height=200, key="rep_interets", label_visibility="collapsed",
                 max_chars=LIMITE_CARACTERES)
    # Le message apparaît seulement après un clic sur « Suivant » avec moins de 10 mots.
    if st.session_state.get("avertir_interets") and not interets_suffisants(st.session_state.get("rep_interets")):
        html(interface.alerte(MESSAGE_INTERETS_COURTS))  # texte fixe
    return True  # « Suivant » toujours actif (voir suivant_interets)


def ecran_experiences():
    st.write("Raconte-nous tes emplois, ton bénévolat et tes activités parascolaires.")
    st.info(NOTE_QUESTION_FACULTATIVE)
    st.caption(
        "Par exemple : caissier dans une épicerie pendant deux ans, trésorier d'un club étudiant, "
        "bénévole dans une banque alimentaire."
    )
    st.text_area("Tes expériences", height=200, key="rep_experiences", label_visibility="collapsed",
                 max_chars=LIMITE_CARACTERES)
    return True


def ecran_competences():
    st.write("Coche les compétences que tu as déjà. Tu peux en cocher autant que tu veux.")
    st.info(NOTE_ECRAN_FACULTATIF)
    colonne_gauche, colonne_droite = st.columns(2)
    moitie = len(COMPETENCES) // 2
    for position, competence in enumerate(COMPETENCES):
        colonne = colonne_gauche if position < moitie else colonne_droite
        with colonne:
            st.checkbox(competence, key=f"rep_competence_{position}")
    st.text_input("Autre compétence que tu veux ajouter", key="rep_autre_competence")
    return True


def ecran_preferences():
    st.write("Quelques choix rapides sur ta façon idéale de travailler.")
    st.info(NOTE_ECRAN_FACULTATIF)
    st.radio("Environnement", ENVIRONNEMENTS, index=None, horizontal=True, key="rep_environnement")
    st.radio("Rythme", RYTHMES, index=None, horizontal=True, key="rep_rythme")
    st.multiselect(
        "Valeurs importantes (plusieurs choix possibles)",
        VALEURS,
        placeholder="Choisis une ou plusieurs valeurs",
        key="rep_valeurs",
    )
    return True


def ecran_ce_que_tu_ne_veux_pas():
    st.write("Y a-t-il des choses que tu préfères éviter dans ton futur travail ?")
    st.info(NOTE_QUESTION_FACULTATIVE)
    st.caption(
        "Par exemple : je ne veux pas travailler les fins de semaine ou faire de la vente à froid."
    )
    st.text_area(
        "Ce que tu ne veux pas (facultatif)",
        height=150,
        key="rep_a_eviter",
        label_visibility="collapsed",
        max_chars=LIMITE_CARACTERES,
    )
    return True


CONTENU_ECRANS = {
    1: ecran_parcours,
    2: ecran_interets,
    3: ecran_experiences,
    4: ecran_competences,
    5: ecran_preferences,
    6: ecran_ce_que_tu_ne_veux_pas,
}


def afficher_ecran_formulaire(numero):
    html(interface.en_tete_compact())
    with st.container(key=f"carte_ecran_{numero}"):
        html(interface.parcours(numero, TITRES_ECRANS[numero]))
        st.title(TITRES_ECRANS[numero], anchor=False)
        suivant_permis = CONTENU_ECRANS[numero]()
        boutons_navigation(numero, suivant_permis)


def construire_profil():
    """Rassemble les parties du profil envoyées au découpage (llm.decouper_profil).

    NON envoyés : programme, année, spécialisation et préférences de travail.
    La spécialisation sert seulement aux règles d'affichage (choisir_resultats).
    """
    etat = st.session_state
    competences = [c for i, c in enumerate(COMPETENCES) if etat.get(f"rep_competence_{i}")]
    autre = (etat.get("rep_autre_competence") or "").strip()
    if autre:
        competences.append(autre)
    return {
        "interets": (etat.get("rep_interets") or "").strip(),
        "experiences": (etat.get("rep_experiences") or "").strip(),
        "competences": competences,
        "a_eviter": (etat.get("rep_a_eviter") or "").strip(),
        # Lot 7 : « autre compétence » à part, pour l'analyse de clarification (llm.textes_clarification).
        # N'est pas lu par le découpage (llm.message_profil), qui la reçoit déjà dans « competences ».
        "autre_competence": autre,
        # Lot 7d : contexte pour l'analyse de clarification seulement (llm.messages_clarification,
        # llm.question_etudes). Ni le découpage ni la recherche ne lisent ces deux clés.
        "specialisation": etat.get("rep_specialisation"),
        "annee": etat.get("rep_annee"),
    }


def decouper(profil):
    """Découpe le profil en pistes de recherche, avec le modèle de langage.

    Le résultat est gardé dans la session : tant que le profil ne change pas,
    le modèle n'est pas rappelé (par exemple quand on clique sur un bouton).
    Si l'étudiant n'a rien écrit dans ses intérêts ni ses expériences, le modèle
    n'est pas appelé : seules les compétences cochées serviront.
    """
    cle = (profil["interets"], profil["experiences"], tuple(profil["competences"]), profil["a_eviter"],
           profil.get("precisions") or "")
    memoire = st.session_state.get("memo_decoupage")
    if memoire and memoire[0] == cle:
        return memoire[1]

    if not profil["interets"] and not profil["experiences"] and not profil.get("precisions"):
        resultat = {"pistes": [], "rejetees": [], "a_eviter": [], "methode": "aucune", "message": None}
    else:
        resultat = decoupage_en_cache(profil)
    st.session_state["memo_decoupage"] = (cle, resultat)
    return resultat


TAILLE_CACHE_DECOUPAGE = 200  # au-delà, on oublie le découpage le plus ancien


@st.cache_resource(show_spinner=False)
def cache_decoupage():
    """Cache du découpage, EN MÉMOIRE SEULEMENT, partagé par les sessions de ce serveur.

    Rien n'est écrit sur le disque : le cache disparaît quand l'application s'arrête.
    Clé : l'empreinte SHA-256 du texte exact envoyé au modèle (llm.texte_envoye).
    Le même profil donne donc toujours le même découpage pendant une démonstration.
    Les résultats du plan B ne sont pas gardés : on réessaie le modèle la fois suivante.
    """
    return {"donnees": collections.OrderedDict(), "verrou": threading.Lock()}


def resultat_en_cache(texte_envoye, calcul):
    """Cherche dans le cache en mémoire (clé : empreinte du texte exact envoyé au modèle).

    Sert au découpage et au choix final. Un résultat de plan B n'est jamais gardé.
    """
    cache = cache_decoupage()
    cle = hashlib.sha256(texte_envoye.encode("utf-8")).hexdigest()
    with cache["verrou"]:
        if cle in cache["donnees"]:
            cache["donnees"].move_to_end(cle)
            return copy.deepcopy(cache["donnees"][cle])
    resultat = calcul()
    if not resultat.get("plan_b"):
        with cache["verrou"]:
            cache["donnees"][cle] = copy.deepcopy(resultat)
            while len(cache["donnees"]) > TAILLE_CACHE_DECOUPAGE:
                cache["donnees"].popitem(last=False)
    return resultat


def clarification_en_cache(profil):
    """Lot 7 : analyse du texte avant le découpage (llm.analyser_clarification), même cache en mémoire.
    Un échec (plan_b) n'est pas gardé : on réessaie la fois suivante."""
    return resultat_en_cache(
        "clarification:" + llm.texte_envoye_clarification(profil), lambda: llm.analyser_clarification(profil)
    )


def decoupage_en_cache(profil):
    return resultat_en_cache(
        "decoupage:" + llm.texte_envoye(profil), lambda: llm.decouper_profil(profil)
    )


def preferences_travail():
    """Les réponses de l'écran 5, envoyées au choix final comme contexte secondaire (lot 4d).
    llm.preferences_donnees retire « Peu importe » et les champs vides."""
    etat = st.session_state
    return {
        "environnement": etat.get("rep_environnement"),
        "rythme": etat.get("rep_rythme"),
        "valeurs": list(etat.get("rep_valeurs") or []),
    }


def choix_en_cache(decoupage, specialisation, domaine, annee, fiches, profil, preferences):
    """Choix final gardé en cache. La clé est le texte exact envoyé (préférences comprises, lot 4d),
    plus le profil : la citation de chaque explication y est vérifiée (lot 4c)."""
    arguments = (decoupage, specialisation, domaine, annee, fiches, preferences)
    return resultat_en_cache(
        "choix:" + llm.texte_envoye_choix(*arguments) + "\nprofil:" + llm.texte_envoye(profil),
        lambda: llm.choisir_final(*arguments[:5], profil=profil, preferences=preferences),
    )


def morceau_competences(profil):
    """Un seul texte avec les compétences. Trop général : il compte seulement dans la fusion."""
    if not profil["competences"]:
        return ()
    return (PREFIXE_COMPETENCES + ", ".join(profil["competences"]),)


@st.cache_resource(show_spinner=False)  # le message est dans la boîte d'analyse
def charger_modele():
    return recherche.charger_modele()


@st.cache_data(show_spinner=False)
def analyser(morceaux, morceaux_fusion):
    # Des tuples pour que Streamlit puisse mémoriser le résultat.
    return recherche.analyser_profil(list(morceaux), list(morceaux_fusion), n=NOMBRE_CANDIDATES)


def choisir_resultats(analyse, domaine_specialisation):
    """Choisit les 5 professions affichées, dans un ordre fixe.

    Avec une spécialisation :
      1-2. « Proche de ce que tu as écrit » : les 2 premières candidates ;
      3-4. « Dans ta spécialisation » : les 2 meilleures du domaine de la
           spécialisation, cherchées SEULEMENT parmi les 20 candidates (dans
           l'ordre du classement fusionné). S'il en manque, chaque place libre
           revient à la candidate suivante, avec l'étiquette « Proche » ;
      5.   « Piste moins évidente » : voir plus bas.
    Sans spécialisation (« Je ne sais pas encore ») :
      1-4. « Proche de ce que tu as écrit » : les 4 premières candidates ;
      5.   « Piste moins évidente » : voir plus bas.

    Piste moins évidente : la meilleure (ordre du classement fusionné) d'une famille
    absente des professions 1 à 4 et différente de celle de la spécialisation,
    choisie parmi les candidates reliées à une piste du découpage (pas au bloc des
    compétences). S'il n'y en a aucune, règle de secours : la meilleure d'une famille
    absente parmi TOUTES les professions ; elle est alors marquée « piste_secours ».

    Renvoie une liste de (profession, étiquette).
    """
    candidates, classement = analyse["candidates"], analyse["classement"]
    par_code = {p["code"]: p for p in candidates}
    choisies = []
    codes = set()

    def ajouter(profession, etiquette):
        choisies.append((profession, etiquette))
        codes.add(profession["code"])

    def candidate_suivante():
        return next((p for p in candidates if p["code"] not in codes), None)

    nombre_proches = 4 if domaine_specialisation is None else 2
    for profession in candidates[:nombre_proches]:
        ajouter(profession, PROCHE)

    if domaine_specialisation is not None:
        dans_le_domaine = [
            par_code[p["code"]]
            for p in classement
            if p["code"] in par_code and p["domaine"] == domaine_specialisation and p["code"] not in codes
        ]
        for place in range(2):
            if place < len(dans_le_domaine):
                ajouter(dans_le_domaine[place], SPECIALISATION)
            elif (suivante := candidate_suivante()) is not None:
                ajouter(suivante, PROCHE)

    # La piste moins évidente vient d'une famille ABSENTE de toutes les professions
    # déjà choisies, et différente de la famille de la spécialisation.
    familles_a_eviter = {FAMILLES.get(p["domaine"]) for p, _ in choisies}
    if domaine_specialisation is not None:
        familles_a_eviter.add(FAMILLES.get(domaine_specialisation))

    def permise(p):
        return FAMILLES.get(p["domaine"]) not in familles_a_eviter and p["code"] not in codes

    reliees = {
        p["code"]: p for p in candidates if not p["morceau"].startswith(PREFIXE_COMPETENCES)
    }
    piste = next((reliees[p["code"]] for p in classement if p["code"] in reliees and permise(p)), None)
    if piste is None:  # règle de secours (7 familles, au plus 5 à éviter : on trouve toujours)
        piste = next((dict(p, piste_secours=True) for p in classement if permise(p)), None)
    if piste is not None:
        ajouter(piste, PISTE)
    return choisies


def afficher_compris(decoupage):
    """Section repliable « Ce que nous avons compris de ton profil », ouverte au départ.

    Faite en HTML (<details>), dans une carte blanche comme les professions. Les textes de
    l'étudiant (pistes et citations) sont échappés par interface.section_compris.
    """
    with st.container(key="carte_compris"):
        html(interface.section_compris(
            decoupage["pistes"], decoupage.get("message"), aucune=decoupage["methode"] == "aucune"
        ))


def resultats_finaux(analyse, domaine, specialisation, decoupage, profil):
    """Les 5 professions affichées : (profession, étiquette, explication ou None), et un message.

    D'abord le choix final par le modèle parmi les 20 candidates (llm.choisir_final).
    Si sa réponse est inutilisable, retour aux règles d'affichage (choisir_resultats),
    sans explication, avec le message llm.MESSAGE_CHOIX_SECOURS.
    """
    candidates = analyse["candidates"]
    fiches = [llm.fiche_candidate(p, FAMILLES.get(p["domaine"], "?"), PREFIXE_COMPETENCES) for p in candidates]
    annee = st.session_state.get("rep_annee")
    choix = choix_en_cache(decoupage, specialisation, domaine, annee, fiches, profil, preferences_travail())
    if choix["plan_b"]:
        return [(p, e, None) for p, e in choisir_resultats(analyse, domaine)], choix["message"]
    par_code = {p["code"]: p for p in candidates}
    etiquettes = {PROCHE[0]: PROCHE, SPECIALISATION[0]: SPECIALISATION, PISTE[0]: PISTE}
    ordre = [PROCHE, SPECIALISATION, PISTE]  # ordre fixe d'affichage
    resultats = [(par_code[c["code"]], etiquettes[c["etiquette"]], c["explication"]) for c in choix["choix"]]
    return sorted(resultats, key=lambda r: ordre.index(r[1])), None


@st.cache_resource(show_spinner=False)
def verrou_retroaction():
    """Un verrou partagé entre les sessions : deux votes en même temps n'écrivent pas en même temps."""
    return threading.Lock()


def enregistrer_vote(code, etiquette, vote):
    """Ajoute UNE ligne au fichier de rétroaction : date et heure, code de la profession, étiquette de la
    carte, vote. Rien d'autre (jamais un texte de l'étudiant ni une explication)."""
    ligne = [datetime.datetime.now().isoformat(timespec="seconds"), code, etiquette, vote]
    with verrou_retroaction():
        FICHIER_RETROACTION.parent.mkdir(parents=True, exist_ok=True)
        nouveau = not FICHIER_RETROACTION.exists()
        with FICHIER_RETROACTION.open("a", newline="", encoding="utf-8") as fichier:
            ecrivain = csv.writer(fichier)
            if nouveau:
                ecrivain.writerow(ENTETE_RETROACTION)
            ecrivain.writerow(ligne)


def voter(code, etiquette, vote):
    """Clic sur « Utile » ou « Pas utile » : un seul vote par carte (par profession) et par session."""
    votes = st.session_state.setdefault("votes_cartes", {})
    if code in votes:
        return
    votes[code] = vote  # noté d'abord : un double clic n'écrit jamais deux lignes
    try:
        enregistrer_vote(code, etiquette, vote)
    except OSError:
        pass  # disque plein ou dossier fermé : la démonstration continue, le vote n'est pas gardé


@st.cache_data(show_spinner=False)
def donnees_marche():
    """data_prototype/marche.csv (créé par scripts/preparer_marche.py), par code de profession.
    Fichier absent : aucune donnée de marché affichée, la page fonctionne comme avant."""
    try:
        with open(FICHIER_MARCHE, encoding="utf-8", newline="") as fichier:
            return {ligne["code"]: ligne for ligne in csv.DictReader(fichier)}
    except OSError:
        return {}


def afficher_profession(position, profession, etiquette, explication=None):
    """Une carte : étiquette, titre, « Pourquoi : », description, puis appellations et domaine.

    Les lignes « Liée à ce que tu as écrit » et « D'après » ne sont plus sur les cartes (lot 4b) :
    les citations restent dans la section « Ce que nous avons compris de ton profil ».
    """
    texte, style_pilule = etiquette
    with st.container(key=f"carte_resultat_{position}"):
        html(interface.carte_profession(
            style_pilule, texte, profession["titre"], explication, profession["enonce"],
            profession["appellations"][:NOMBRE_APPELLATIONS], profession["domaine"],
            url_academos=URL_ACADEMOS, marche=donnees_marche().get(profession["code"]),
        ))
        if profession["code"] in st.session_state.get("votes_cartes", {}):
            html(interface.merci_avis())  # à la place des boutons, pour cette carte seulement
        else:
            with st.container(horizontal=True, key=f"vote_{position}"):
                for vote, libelle in VOTES.items():
                    st.button(libelle, key=f"vote_{vote}_{position}", on_click=voter,
                              args=(profession["code"], texte, vote))


def modele_de_recherche_charge():
    """Vrai si BGE-M3 est déjà en mémoire (le premier chargement prend du temps)."""
    return getattr(recherche, "_modele", None) is not None


def analyser_profil_avec_avancement(profil, morceaux_fusion):
    """Fait les trois étapes dans une seule boîte d'analyse faite sur mesure (interface.boite_analyse).

    La boîte est mise à jour à chaque étape (icône SVG : à venir, en cours, finie). Au tout
    premier chargement du modèle de recherche, un petit texte gris l'annonce sous l'étape en
    cours. À la fin, la boîte se réduit à une ligne « Analyse terminée ».
    Renvoie (decoupage, analyse, resultats, message) ; analyse vaut None si le profil est vide.
    """
    analyse = resultats = message = None
    zone = st.empty()
    etats = ["a_venir"] * len(ETAPES_ANALYSE)

    def montrer(numero, note=None):
        etats[numero] = "en_cours"
        zone.markdown(interface.boite_analyse(ETAPES_ANALYSE, etats, note), unsafe_allow_html=True)

    montrer(0)
    decoupage = decouper(profil)
    etats[0] = "fait"
    morceaux = tuple(piste["texte"] for piste in decoupage["pistes"])

    if not morceaux and not morceaux_fusion:
        zone.empty()  # profil vide : le message d'avertissement prend la place
        return decoupage, None, None, None

    montrer(1, None if modele_de_recherche_charge() else MESSAGE_PREMIER_CHARGEMENT)
    charger_modele()
    analyse = analyser(morceaux, morceaux_fusion)
    etats[1] = "fait"

    montrer(2)
    specialisation = st.session_state.get("rep_specialisation")
    domaine = SPECIALISATION_VERS_DOMAINE.get(specialisation)
    resultats, message = resultats_finaux(analyse, domaine, specialisation, decoupage, profil)
    etats[2] = "fait"
    zone.markdown(interface.analyse_terminee(), unsafe_allow_html=True)
    return decoupage, analyse, resultats, message


# ---------- Lot 7 : questions de clarification (une seule ronde, toujours facultative) ----------
TITRE_CLARIFICATION = "Quelques précisions"
INTRO_CLARIFICATION = "Pour mieux te proposer des pistes, réponds à ces questions si tu veux. Tu peux aussi passer."


def _sans_markdown(texte):
    """Une question du modèle sert d'étiquette de champ (lue comme du Markdown par Streamlit) :
    on neutralise les caractères de mise en forme."""
    return "".join("\\" + c if c in "\\`*_{}[]<>()#+-.!|~" else c for c in texte)


def continuer_clarification():
    etat = st.session_state["clarification"]
    reponses = [(st.session_state.get(f"clar_reponse_{i}") or "").strip() for i in range(len(etat["questions"]))]
    etat["precisions"] = "\n".join(r for r in reponses if r)  # une réponse par ligne (= une phrase au moins)
    etat["fait"] = True


def passer_clarification():
    etat = st.session_state["clarification"]
    etat["precisions"], etat["fait"] = "", True


def afficher_questions(etat):
    with st.container(key="carte_clarification"):
        st.subheader(TITRE_CLARIFICATION, anchor=False)
        st.write(INTRO_CLARIFICATION)
        for i, question in enumerate(etat["questions"]):
            st.text_area(_sans_markdown(question), key=f"clar_reponse_{i}", height=110, max_chars=LIMITE_CARACTERES)
        with st.container(horizontal=True, horizontal_alignment="distribute", key="navigation_clarification"):
            st.button("Passer", on_click=passer_clarification, key="bouton_passer")
            st.button("Continuer", on_click=continuer_clarification, type="primary", key="bouton_continuer")


def afficher_autre_langue():
    with st.container(key="carte_autre_langue"):
        html(interface.alerte(llm.MESSAGE_AUTRE_LANGUE))  # texte fixe
        st.button("Retourner à « Tes intérêts »", on_click=aller_a, args=(2,), type="primary",
                  key="bouton_autre_langue")


def etape_clarification(profil):
    """Avant la recherche. Renvoie True si le parcours normal continue (avec les précisions ajoutées au
    profil, s'il y en a), False si l'écran montre les questions ou le message de langue.

    - Statut « ok », ou appel raté : rien ne change (aucune question).
    - « autre_langue » : message et retour au formulaire, sans recherche.
    - Questions : une seule ronde par session (« clarification_posee ») ; « Continuer » ou « Passer ».
    """
    if llm.mots_de_l_etudiant(profil) == 0:
        return True  # rien d'écrit (seulement des cases cochées) : parcours d'avant
    cle = llm.texte_envoye_clarification(profil)
    etat = st.session_state.get("clarification")
    if not etat or etat["cle"] != cle:
        zone = st.empty()  # pendant l'appel : la boîte d'analyse, 1re étape en cours
        zone.markdown(interface.boite_analyse(ETAPES_ANALYSE, ["en_cours", "a_venir", "a_venir"]),
                      unsafe_allow_html=True)
        resultat = clarification_en_cache(profil)
        zone.empty()
        questions = [] if st.session_state.get("clarification_posee") else resultat["questions"]
        etat = {"cle": cle, "statut": resultat["statut"], "questions": questions, "fait": not questions,
                "precisions": ""}
        st.session_state["clarification"] = etat
    if etat["statut"] == "autre_langue":
        afficher_autre_langue()
        return False
    if not etat["fait"]:
        st.session_state["clarification_posee"] = True  # jamais de seconde série
        afficher_questions(etat)
        return False
    if etat["precisions"]:
        profil["precisions"] = etat["precisions"]
    return True


def bouton_pdf(resultats, decoupage, profil):
    """Bouton « Télécharger mes résultats en PDF » (lot 9). Reprend seulement ce qui est affiché :
    le PDF est produit en mémoire, sans appel au modèle et sans fichier écrit sur le disque."""
    aujourdhui = datetime.date.today()
    try:
        pdf = export_pdf.produire_pdf(
            resultats, st.session_state.get("rep_annee"), st.session_state.get("rep_specialisation"),
            decoupage["pistes"], donnees_marche(), NOTE_MARCHE, URL_ACADEMOS, URL_GESTION_CARRIERE,
            competences=profil["competences"], date=aujourdhui,
        )
    except Exception:  # l'export ne doit jamais faire tomber la page des résultats
        st.caption("Le PDF n'a pas pu être préparé pour l'instant.")
        return
    st.download_button("Télécharger mes résultats en PDF", data=pdf, file_name=export_pdf.nom_fichier(aujourdhui),
                       mime="application/pdf", key="bouton_pdf")


def envoyer_question():
    """Clic sur « Envoyer » : la question attend sa réponse (préparée à l'exécution suivante, avec
    « Réponse en préparation… » à l'écran). Rien n'est écrit ailleurs que dans la session."""
    question = (st.session_state.get("clav_question") or "").strip()
    if question:
        st.session_state["clav_en_attente"] = question


def envoyer_suggestion(question):
    """Lot 10e : clic sur une question suggérée. Elle suit le même chemin qu'une question écrite
    (clav_en_attente, puis chat.repondre) : elle compte donc dans les 10 questions."""
    st.session_state["clav_en_attente"] = question


def basculer_clavardage():
    """Clic (ou Entrée, Espace) sur la bulle : ouvre ou ferme le panneau (lot 10c).
    Seul l'état d'ouverture change : l'historique et le compteur de questions restent dans la session."""
    ouvert = not st.session_state.get("clav_ouvert", True)
    st.session_state["clav_ouvert"] = ouvert
    st.session_state["clav_focus"] = "champ" if ouvert else "bulle"


def placer_focus(cible):
    """Lot 10c : met le curseur dans le champ de question (à l'ouverture, après une réponse) ou le remet
    sur la bulle (à la fermeture). Script fixe, sans aucune donnée de l'étudiant ; le numéro change à
    chaque fois pour que le navigateur le relance."""
    numero = st.session_state.get("clav_focus_n", 0) + 1
    st.session_state["clav_focus_n"] = numero
    with st.container(key="clav_script"):
        st.html(interface.script_focus_clavardage(cible, numero), unsafe_allow_javascript=True)


def afficher_clavardage(cle_resultats, resultats, decoupage, profil):
    """Lot 10 et 10c : bulle « Poser une question sur tes pistes » qui ouvre et ferme un panneau.

    Sur un écran d'ordinateur, la bulle et le panneau restent fixés en bas à droite (interface.style),
    et les résultats se décalent vers la gauche quand le panneau est ouvert : rien n'est caché. Sur un
    écran étroit, ils retombent sous le bouton PDF. Lot 10d : le panneau est OUVERT au départ ; s'il est
    fermé, il reste fermé pendant la session (clav_ouvert) jusqu'à ce que l'étudiant le rouvre.

    Le modèle reçoit seulement le résumé du profil et les 5 cartes affichées (chat.py). Le clavardage
    LIT les résultats sans jamais les modifier : rien n'est écrit dans memo_resultats, dans les caches,
    dans les votes ni sur le disque. L'historique reste dans la session (ouvert ou fermé) ; il repart à
    zéro si les résultats changent, mais la limite de chat.MAX_ECHANGES vaut pour toute la session
    (clav_appels).
    """
    etat = st.session_state.get("clavardage")
    if not etat or etat["cle"] != cle_resultats:
        etat = {"cle": cle_resultats, "echanges": []}
        st.session_state["clavardage"] = etat
    appels = st.session_state.get("clav_appels", 0)
    ouvert = st.session_state.get("clav_ouvert", True)  # lot 10d : ouvert au départ
    focus = st.session_state.pop("clav_focus", None)
    with st.container(key="bulle_clavardage"):
        st.button("Fermer l'assistant" if ouvert else "Discuter avec l'assistant IA", key="bouton_bulle",
                  on_click=basculer_clavardage, type="primary")
    if not ouvert:
        if focus == "bulle":
            placer_focus("bulle")
        return
    attente = st.session_state.pop("clav_en_attente", None)
    with st.container(key="carte_clavardage"):
        html(interface.entete_clavardage())
        zone = st.empty()
        # Lot 10e : la bulle de bienvenue est seulement affichée (jamais dans etat["echanges"]).
        zone.markdown(interface.fil_clavardage(etat["echanges"], attente, bienvenue=True), unsafe_allow_html=True)
        if attente:
            resume = chat.resume_profil(st.session_state.get("rep_annee"), st.session_state.get("rep_specialisation"),
                                        decoupage["pistes"], profil["competences"])
            reponse = chat.repondre(attente, resume, chat.fiches_cartes(resultats, donnees_marche()),
                                    etat["echanges"], appels_session=appels)
            etat["echanges"].append({"question": " ".join(attente.split())[:chat.MAX_CARACTERES_QUESTION],
                                     "reponse": reponse["texte"], "statut": reponse["statut"],
                                     "appel": reponse["appel"]})
            if reponse["appel"]:
                appels += 1
                st.session_state["clav_appels"] = appels
            zone.markdown(interface.fil_clavardage(etat["echanges"], bienvenue=True), unsafe_allow_html=True)
        if appels >= chat.MAX_ECHANGES:
            html(interface.alerte(chat.MESSAGE_LIMITE))  # texte fixe
            html(interface.notice_assistant())
            if focus or attente:
                placer_focus("bulle")
            return
        if not etat["echanges"]:  # lot 10e : questions suggérées, jusqu'à la 1re question
            titre_1 = resultats[0][0]["titre"] if resultats else ""
            with st.container(key="clav_suggestions"):
                for i, (libelle, gabarit) in enumerate(interface.QUESTIONS_SUGGEREES, 1):
                    st.button(libelle, key=f"clav_suggestion_{i}", on_click=envoyer_suggestion,
                              args=(gabarit.format(titre=titre_1),))
        with st.form("form_clavardage", clear_on_submit=True, border=False):
            st.text_input("Ta question", key="clav_question", max_chars=chat.MAX_CARACTERES_QUESTION,
                          placeholder="Ex. : que fait ce métier ?")
            st.form_submit_button("Envoyer", type="primary", on_click=envoyer_question)
        html(interface.questions_restantes(chat.MAX_ECHANGES - appels))
        html(interface.notice_assistant())  # lot 10d : notice permanente sous le champ et le bouton
        if focus or attente:
            placer_focus("champ")  # à l'ouverture et après chaque réponse : curseur dans le champ, fil en bas


def afficher_resultats():
    html(interface.en_tete_compact())
    st.title("Tes pistes de carrière", anchor=False)
    profil = construire_profil()
    morceaux_fusion = morceau_competences(profil)

    # Profil vide, ou texte trop court pour donner une seule piste (par exemple « ok »).
    analyse = None
    if profil["interets"] or profil["experiences"] or morceaux_fusion:
        if not etape_clarification(profil):
            return  # questions ou message de langue : la recherche n'est pas lancée
        # Résultats gardés dans la session (lot 5) : un clic sur « Utile » ou « Pas utile » refait la page
        # sans refaire l'analyse, et les 5 cartes ne changent pas sous la souris de l'étudiant.
        cle = json.dumps([profil, st.session_state.get("rep_specialisation"), st.session_state.get("rep_annee"),
                          preferences_travail()], ensure_ascii=False, sort_keys=True)
        memoire = st.session_state.get("memo_resultats")
        if memoire and memoire[0] == cle:
            decoupage, analyse, resultats, message = memoire[1]
        else:
            donnees = analyser_profil_avec_avancement(profil, morceaux_fusion)
            st.session_state["memo_resultats"] = (cle, donnees)
            decoupage, analyse, resultats, message = donnees

    if analyse is None:
        with st.container(key="carte_profil_vide"):
            st.warning(
                "Ton profil est vide pour l'instant : écris quelques mots sur tes intérêts "
                "ou tes expériences, ou coche des compétences, pour recevoir des pistes."
            )
            st.button("Retourner à « Tes intérêts »", on_click=aller_a, args=(2,), type="primary")
    else:
        specialisation = st.session_state.get("rep_specialisation")
        st.write(
            "Voici 5 métiers à explorer, choisis à partir de ce que tu as écrit. "
            "Ce sont des pistes, pas des verdicts : prends le temps de lire chacune."
        )
        afficher_compris(decoupage)
        if message:
            st.caption(message)
        for position, (profession, etiquette, explication) in enumerate(resultats, 1):
            afficher_profession(position, profession, etiquette, explication)
        html(
            '<p class="oria-source">Descriptions et appellations : SIPeC 2022, gouvernement du Canada. '
            "Les domaines et les titres au singulier ont été ajoutés pour ce prototype.</p>"
        )
        html(f'<p class="oria-source">{NOTE_MARCHE}</p>')  # texte fixe
        bouton_pdf(resultats, decoupage, profil)
        afficher_clavardage(cle, resultats, decoupage, profil)

    # Trois colonnes de même largeur, trois boutons de même taille (toute la colonne).
    colonne_gauche, colonne_centre, colonne_droite = st.columns(3)
    with colonne_gauche:
        st.button("Précédent", on_click=aller_a, args=(NOMBRE_ECRANS_FORMULAIRE,),
                  key="bouton_fin_precedent", width="stretch")
    with colonne_centre:
        # Retour à l'écran 1, toutes les réponses gardées.
        st.button("Modifier mes réponses", on_click=aller_a, args=(1,), key="bouton_modifier", width="stretch")
    with colonne_droite:
        # Efface tout et revient au consentement.
        st.button("Recommencer à zéro", on_click=recommencer_a_zero, type="primary",
                  key="bouton_recommencer", width="stretch")

    html(interface.banniere_fin(URL_GESTION_CARRIERE))


# Style et pied de page : du HTML fixe, sans aucune donnée de l'étudiant.
html(interface.style())

ecran = st.session_state.ecran
if ecran == 0:
    afficher_consentement()
elif ecran <= NOMBRE_ECRANS_FORMULAIRE:
    afficher_ecran_formulaire(ecran)
else:
    afficher_resultats()

html(interface.pied_de_page())
