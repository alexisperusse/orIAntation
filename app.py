# Prototype d'assistant d'exploration de carrière (projet de cours fictif).
# Aucune donnée n'est sauvegardée et aucun service externe n'est utilisé.
# Les réponses restent seulement en mémoire pendant la session (st.session_state).

import streamlit as st

st.set_page_config(page_title="Explorateur de carrières", page_icon="🎓")

NOMBRE_ECRANS_FORMULAIRE = 6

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
    "Comptabilité professionnelle",
    "Finance",
    "Marketing",
    "Gestion des ressources humaines",
    "Management",
    "Gestion des opérations et de la logistique",
    "Technologies de l'information",
    "Affaires internationales",
    "Entrepreneuriat",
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

# Carrières inventées (données fictives).
CARRIERES_FICTIVES = [
    {
        "titre": "Stratège en durabilité urbaine",
        "description": "Aide des villes imaginaires à planifier des quartiers plus verts.",
    },
    {
        "titre": "Analyste de données culturelles",
        "description": "Étudie les tendances de festivals et de musées fictifs.",
    },
    {
        "titre": "Conseiller en innovation sociale",
        "description": "Accompagne des organismes inventés dans le lancement de projets communautaires.",
    },
    {
        "titre": "Gestionnaire de produits pour l'éducation",
        "description": "Conçoit des outils d'apprentissage pour une école virtuelle.",
    },
]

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


def boutons_navigation(numero, suivant_permis=True):
    colonne_gauche, colonne_droite = st.columns(2)
    with colonne_gauche:
        st.button("Précédent", on_click=aller_a, args=(numero - 1,))
    with colonne_droite:
        st.button(
            "Suivant",
            on_click=aller_a,
            args=(numero + 1,),
            disabled=not suivant_permis,
            type="primary",
        )


def afficher_consentement():
    st.title("Bienvenue dans l'explorateur de carrières")
    st.write(
        "Ce prototype a été créé pour un cours à HEC Montréal. "
        "Toutes les données sont fictives et rien n'est sauvegardé."
    )
    accepte = st.checkbox("J'ai lu ces informations et j'accepte de continuer.")
    st.button("Commencer", on_click=aller_a, args=(1,), disabled=not accepte, type="primary")


def ecran_parcours():
    st.write("Pour commencer, parle-nous un peu de toi.")
    programme = st.selectbox(
        "Programme", PROGRAMMES, index=None, placeholder="Choisis ton programme", key="rep_programme"
    )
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
    tout_rempli = programme is not None and annee is not None and specialisation is not None
    if not tout_rempli:
        st.caption("Réponds aux trois questions pour passer à la suite.")
    return tout_rempli


def ecran_interets():
    st.write("Qu'est-ce qui t'allume ? Écris librement, il n'y a pas de mauvaise réponse.")
    st.caption(
        "Par exemple : j'aime comprendre pourquoi les gens achètent certains produits, "
        "et je suis passionné par la musique et les technologies."
    )
    st.text_area("Tes intérêts", height=200, key="rep_interets", label_visibility="collapsed")
    return True


def ecran_experiences():
    st.write("Raconte-nous tes emplois, ton bénévolat et tes activités parascolaires.")
    st.caption(
        "Par exemple : caissier dans une épicerie pendant deux ans, trésorier d'un club étudiant, "
        "bénévole dans une banque alimentaire."
    )
    st.text_area("Tes expériences", height=200, key="rep_experiences", label_visibility="collapsed")
    return True


def ecran_competences():
    st.write("Coche les compétences que tu as déjà. Tu peux en cocher autant que tu veux.")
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
    st.info("Cette question est facultative. Tu peux la laisser vide.")
    st.caption(
        "Par exemple : je ne veux pas travailler les fins de semaine ou faire de la vente à froid."
    )
    st.text_area(
        "Ce que tu ne veux pas (facultatif)",
        height=150,
        key="rep_a_eviter",
        label_visibility="collapsed",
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
    st.progress(numero / NOMBRE_ECRANS_FORMULAIRE, text=f"Étape {numero} sur {NOMBRE_ECRANS_FORMULAIRE}")
    st.title(TITRES_ECRANS[numero])
    suivant_permis = CONTENU_ECRANS[numero]()
    boutons_navigation(numero, suivant_permis)


def afficher_resultats():
    st.title("Tes pistes de carrière")
    st.write("Voici quelques carrières inventées pour ce prototype :")
    for carriere in CARRIERES_FICTIVES:
        with st.container(border=True):
            st.subheader(carriere["titre"])
            st.write(carriere["description"])

    colonne_gauche, colonne_droite = st.columns(2)
    with colonne_gauche:
        st.button("Précédent", on_click=aller_a, args=(NOMBRE_ECRANS_FORMULAIRE,))
    with colonne_droite:
        st.button("Recommencer", on_click=aller_a, args=(0,))


ecran = st.session_state.ecran
if ecran == 0:
    afficher_consentement()
elif ecran <= NOMBRE_ECRANS_FORMULAIRE:
    afficher_ecran_formulaire(ecran)
else:
    afficher_resultats()
