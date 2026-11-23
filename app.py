# Prototype d'assistant d'exploration de carrière (projet de cours fictif).
# Aucune donnée n'est sauvegardée et aucun service externe n'est utilisé.
# Les réponses restent seulement en mémoire pendant la session (st.session_state).

import re

import streamlit as st

import recherche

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

# Lien entre la spécialisation choisie à l'écran 1 et un domaine de professions.csv.
# (Notre classement, pas une donnée officielle.) « Je ne sais pas encore » n'a pas
# de domaine : la règle de la piste moins évidente ne s'applique pas.
SPECIALISATION_VERS_DOMAINE = {
    "Je ne sais pas encore": None,
    "Comptabilité professionnelle": "Comptabilité",
    "Finance": "Finance",
    "Marketing": "Marketing et ventes",
    "Gestion des ressources humaines": "Ressources humaines",
    "Management": "Gestion et management",
    "Gestion des opérations et de la logistique": "Opérations et logistique",
    "Technologies de l'information": "Technologies de l'information",
    "Affaires internationales": "Affaires internationales",
    "Entrepreneuriat": "Entrepreneuriat",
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
NOMBRE_APPELLATIONS = 3

# Étiquettes affichées sur chaque profession : (texte, couleur de fond).
# Le texte est toujours #002855 (contrastes : 7,7 / 9,5 / 12,4, tous au-dessus de 4,5).
PROCHE = ("Proche de ce que tu as écrit", "#92c1e9")
SPECIALISATION = ("Dans ta spécialisation", "#8fe2b0")
PISTE = ("Piste moins évidente", "#f2f0a1")

# --- Apparence inspirée du guide de marque de HEC Montréal (non officiel) -------------
# Aucun logo, aucune police Visby, aucun fichier de marque. Police : Arial.
# Couleurs : bleu principal #002855, bleu vif #0072ce, fond blanc, texte #161616.
# Contrastes vérifiés (norme WCAG) : tout texte à 4,5 ou plus.
STYLE = """
<style>
/* Police Arial partout, sauf les icônes de Streamlit et le code */
.stApp *:not([data-testid="stIconMaterial"]):not(code):not(pre) {
    font-family: Arial, sans-serif !important;
}
.stApp h1, .stApp h2, .stApp h3 { color: #002855; }

/* En-tête : bande bleu foncé, texte blanc (contraste 14,6), fine ligne bleu vif dessous */
.oria-entete {
    background: #002855;
    color: #ffffff;
    padding: 1rem 1.25rem;
    border-bottom: 4px solid #0072ce;
    margin-bottom: 1.5rem;
}
.oria-entete .oria-nom { font-size: 1.6rem; font-weight: 700; line-height: 1.2; }
.oria-entete .oria-phrase { font-size: 1rem; margin-top: 0.2rem; }

/* Boutons principaux : fond bleu vif, texte blanc (contraste 4,9) */
[data-testid="stBaseButton-primary"] {
    background-color: #0072ce;
    border: 1px solid #0072ce;
    color: #ffffff;
}
[data-testid="stBaseButton-primary"]:hover {
    background-color: #002855;
    border-color: #002855;
    color: #ffffff;
}
/* Boutons secondaires (Précédent, Recommencer...) : contour et texte bleu foncé */
[data-testid="stBaseButton-secondary"] {
    background-color: #ffffff;
    border: 1px solid #002855;
    color: #002855;
}
[data-testid="stBaseButton-secondary"]:hover {
    background-color: #f2f4f7;
    border-color: #002855;
    color: #002855;
}

/* Barre de progression en bleu vif */
[data-testid="stProgress"] div[role="progressbar"] > div > div { background-color: #0072ce; }

/* Petits textes : gris foncé #4b5563 (contraste 7,6) au lieu du gris pâle par défaut */
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * { color: #4b5563; }

/* Étiquettes des résultats : texte bleu foncé sur fond pâle */
.oria-etiquette {
    display: inline-block;
    color: #002855;
    font-weight: 700;
    font-size: 0.85rem;
    padding: 0.15rem 0.6rem;
    border-radius: 0.8rem;
}

/* Pied de page discret */
.oria-pied {
    margin-top: 2.5rem;
    padding-top: 0.75rem;
    border-top: 1px solid #d0d5dd;
    color: #4b5563;
    font-size: 0.8rem;
}
</style>
"""

EN_TETE = """
<div class="oria-entete">
    <div class="oria-nom">orIAtation</div>
    <div class="oria-phrase">Explore des pistes de carrière</div>
</div>
"""

PIED_DE_PAGE = """
<div class="oria-pied">
    Prototype conçu pour le Service de gestion de carrière de HEC Montréal.
    Projet de cours, non officiel.
</div>
"""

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


def decouper_en_phrases(texte):
    """Coupe un texte en phrases (aux points, points d'exclamation ou d'interrogation, et retours à la ligne)."""
    morceaux = re.split(r"[.!?\n]+", texte or "")
    return [m.strip() for m in morceaux if len(m.strip()) >= 3]


def construire_morceaux():
    """Construit les courts textes envoyés à la recherche.

    Renvoie (morceaux, morceau_competences) :
    - morceaux : chaque phrase des intérêts et chaque phrase des expériences
                 (pris « à tour de rôle » dans la recherche) ;
    - morceau_competences : un seul texte avec les compétences cochées et
                 « autre compétence », ou None. Trop général, il compte
                 seulement dans la fusion.
    NON utilisés : programme, année, spécialisation et « ce que tu ne veux pas ».
    """
    etat = st.session_state
    morceaux = decouper_en_phrases(etat.get("rep_interets", ""))
    morceaux += decouper_en_phrases(etat.get("rep_experiences", ""))

    competences = [c for i, c in enumerate(COMPETENCES) if etat.get(f"rep_competence_{i}")]
    autre = (etat.get("rep_autre_competence") or "").strip()
    if autre:
        competences.append(autre)
    morceau_competences = "Mes compétences : " + ", ".join(competences) if competences else None
    return morceaux, morceau_competences


@st.cache_resource(show_spinner="Chargement du modèle de recherche (une seule fois)...")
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
           spécialisation, cherchées parmi TOUTES les professions ;
      5.   « Piste moins évidente » : la meilleure d'une famille absente des
           professions 1 à 4 et différente de celle de la spécialisation,
           cherchée parmi TOUTES les professions.
    Sans spécialisation (« Je ne sais pas encore ») :
      1-4. « Proche de ce que tu as écrit » : les 4 premières candidates ;
      5.   « Piste moins évidente » : la meilleure d'une famille absente des
           professions 1 à 4, cherchée parmi TOUTES les professions.

    Renvoie une liste de (profession, étiquette).
    """
    candidates, classement = analyse["candidates"], analyse["classement"]
    choisies = []
    codes = set()

    def ajouter(profession, etiquette):
        choisies.append((profession, etiquette))
        codes.add(profession["code"])

    nombre_proches = 4 if domaine_specialisation is None else 2
    for profession in candidates[:nombre_proches]:
        ajouter(profession, PROCHE)

    if domaine_specialisation is not None:
        dans_le_domaine = [
            p for p in classement if p["domaine"] == domaine_specialisation and p["code"] not in codes
        ]
        for profession in dans_le_domaine[:2]:
            ajouter(profession, SPECIALISATION)

    # La piste moins évidente vient d'une famille ABSENTE de toutes les professions
    # déjà choisies, et différente de la famille de la spécialisation.
    # (Il y a 7 familles et au plus 5 familles à éviter : on trouve toujours une piste.)
    familles_a_eviter = {FAMILLES.get(p["domaine"]) for p, _ in choisies}
    if domaine_specialisation is not None:
        familles_a_eviter.add(FAMILLES.get(domaine_specialisation))

    piste = next(
        (p for p in classement if FAMILLES.get(p["domaine"]) not in familles_a_eviter and p["code"] not in codes),
        None,
    )
    if piste is not None:
        ajouter(piste, PISTE)
    return choisies


def afficher_profession(profession, etiquette, specialisation):
    texte, fond = etiquette  # textes et couleurs fixes, jamais un texte de l'étudiant
    with st.container(border=True):
        st.markdown(
            f'<span class="oria-etiquette" style="background-color: {fond};">{texte}</span>',
            unsafe_allow_html=True,
        )
        st.subheader(profession["titre"])
        st.caption(f"Domaine : {profession['domaine']}")
        st.write(profession["enonce"])
        appellations = profession["appellations"][:NOMBRE_APPELLATIONS]
        if appellations:
            st.write("**Exemples d'appellations d'emploi :** " + " ; ".join(appellations))
        st.write(f"**Liée à ce que tu as écrit :** « {profession['morceau']} »")
        if etiquette == SPECIALISATION:
            st.write(f"**Choisie aussi pour ta spécialisation :** {specialisation}")


def afficher_resultats():
    st.title("Tes pistes de carrière")
    morceaux, morceau_competences = construire_morceaux()
    morceaux_fusion = (morceau_competences,) if morceau_competences else ()

    if not morceaux and not morceaux_fusion:
        st.warning(
            "Ton profil est vide pour l'instant : écris quelques mots sur tes intérêts "
            "ou tes expériences, ou coche des compétences, pour recevoir des pistes."
        )
        st.button("Retourner à « Tes intérêts »", on_click=aller_a, args=(2,), type="primary")
    else:
        charger_modele()
        with st.spinner("Recherche des professions qui te ressemblent..."):
            analyse = analyser(tuple(morceaux), morceaux_fusion)
        specialisation = st.session_state.get("rep_specialisation")
        domaine = SPECIALISATION_VERS_DOMAINE.get(specialisation)

        st.write(
            "Voici 5 professions à explorer, à partir de ce que tu as écrit. "
            "Ce sont des pistes, pas des verdicts."
        )
        for profession, etiquette in choisir_resultats(analyse, domaine):
            afficher_profession(profession, etiquette, specialisation)
        st.caption(
            "Descriptions et appellations : SIPeC 2022, gouvernement du Canada. "
            "Les titres au singulier et les domaines sont un classement propre à ce prototype."
        )

    colonne_gauche, colonne_droite = st.columns(2)
    with colonne_gauche:
        st.button("Précédent", on_click=aller_a, args=(NOMBRE_ECRANS_FORMULAIRE,))
    with colonne_droite:
        st.button("Recommencer", on_click=aller_a, args=(0,))


# Style, en-tête et pied de page : des textes fixes, sans aucune donnée de l'étudiant.
st.markdown(STYLE, unsafe_allow_html=True)
st.markdown(EN_TETE, unsafe_allow_html=True)

ecran = st.session_state.ecran
if ecran == 0:
    afficher_consentement()
elif ecran <= NOMBRE_ECRANS_FORMULAIRE:
    afficher_ecran_formulaire(ecran)
else:
    afficher_resultats()

st.markdown(PIED_DE_PAGE, unsafe_allow_html=True)
