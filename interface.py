"""Apparence de l'application orIAntation, inspirée du guide de marque de HEC Montréal.

Projet de cours, non officiel.

Fichiers utilisés :
- assets/ (EXCLU DE GIT, réservé à la communauté HEC) : logo blanc et photos allégées
  dans assets/optimise/. Ces fichiers sont facultatifs : sans logo, on affiche le
  texte « orIAntation » ; sans photo, un aplat bleu #002855.
- assets_libres/fonts/ (dans Git) : polices libres Outfit et Arvo (licence OFL).
  Elles sont intégrées directement dans la page : aucun appel à Google Fonts.

Règles du logo respectées : logo BLANC seulement, toujours sur fond bleu foncé #002855,
jamais déformé (largeur automatique), recoloré, tourné ou ombré, toujours entouré d'espace.

Contrastes vérifiés (norme WCAG, minimum 4,5 pour le texte) :
- blanc sur #002855 : 14,6 ; blanc sur #0072ce : 4,9 ;
- blanc sur photo + voile #002855 à 72 % (pire cas, pixel blanc) : 6,1 ;
- #161616 sur bleu poudre #92c1e9 : 9,5 ; #002855 sur bleu poudre : 7,7 ;
- #002855 sur les pilules (#ffffff, #8fe2b0, #f2f0a1) : 14,6 / 9,5 / 12,4 ;
- gris #4b5563 sur blanc : 7,6 (jamais sur le bleu poudre, où il tomberait à 4,0).
"""

import base64
import os
import re
from functools import lru_cache
from html import escape
from pathlib import Path

from extraits import couper_extrait  # lot 13 : règle commune à l'écran et au PDF

DOSSIER_PROJET = Path(__file__).resolve().parent
# La variable ORIATATION_ASSETS permet de tester l'application sans les fichiers de marque.
DOSSIER_ASSETS = Path(os.environ.get("ORIATATION_ASSETS", DOSSIER_PROJET / "assets"))
DOSSIER_POLICES = DOSSIER_PROJET / "assets_libres" / "fonts"

LOGO_BLANC = DOSSIER_ASSETS / "logo_hec_montreal_blanc_web.png"
PHOTO_ACCUEIL = DOSSIER_ASSETS / "optimise" / "banniere_accueil.jpg"
PHOTO_FIN = DOSSIER_ASSETS / "optimise" / "images.jpg"

TEXTE_ALT_LOGO = "HEC Montréal"
TEXTE_ALT_ACCUEIL = "Façade vitrée de l'édifice Hélène-Desmarais de HEC Montréal, au crépuscule"
TEXTE_ALT_FIN = "Édifice principal de HEC Montréal entouré d'arbres aux couleurs de l'automne"

# Noms courts des six étapes, pour le parcours en ligne.
ETAPES = ["Parcours", "Intérêts", "Expériences", "Compétences", "Préférences", "À éviter"]


@lru_cache(maxsize=None)
def _data_uri(chemin, type_mime):
    """Renvoie le fichier sous forme « data: » (intégré à la page), ou None s'il est absent."""
    try:
        contenu = Path(chemin).read_bytes()
    except OSError:
        return None
    return f"data:{type_mime};base64,{base64.b64encode(contenu).decode('ascii')}"


def _logo(hauteur_px, classe=""):
    """Balise du logo blanc, ou None si le fichier est absent."""
    uri = _data_uri(LOGO_BLANC, "image/png")
    if uri is None:
        return None
    return (
        f'<img src="{uri}" alt="{TEXTE_ALT_LOGO}" class="oria-logo {classe}" '
        f'style="height:{hauteur_px}px;width:auto;">'
    )


def _photo(chemin, texte_alt):
    uri = _data_uri(chemin, "image/jpeg")
    if uri is None:
        return ""  # pas de photo : l'aplat bleu du bandeau reste visible
    return f'<img src="{uri}" alt="{texte_alt}" class="oria-photo">'


def _polices():
    """Règles @font-face avec les polices intégrées à la page (aucun appel externe)."""
    regles = []
    outfit = _data_uri(DOSSIER_POLICES / "outfit" / "Outfit[wght].ttf", "font/ttf")
    if outfit:
        # Police « variable » : un seul fichier pour toutes les graisses (400 Regular, 600 SemiBold...).
        regles.append(
            '@font-face { font-family: "Outfit"; src: url("' + outfit + '") format("truetype");'
            " font-weight: 100 900; font-style: normal; font-display: swap; }"
        )
    arvo = _data_uri(DOSSIER_POLICES / "arvo" / "Arvo-Bold.ttf", "font/ttf")
    if arvo:
        regles.append(
            '@font-face { font-family: "Arvo"; src: url("' + arvo + '") format("truetype");'
            " font-weight: 700; font-style: normal; font-display: swap; }"
        )
    return "\n".join(regles)


CSS = """
/* ---------- Fond, largeur, polices ---------- */
.stApp { background: #92c1e9; }
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stMainBlockContainer"] {
    max-width: 880px;
    padding-top: 1.25rem;
    padding-bottom: 2rem;
}
.stApp *:not(code):not(pre) {
    font-family: "Outfit", Arial, sans-serif !important;
}
.stApp { color: #161616; font-size: 1.05rem; }
#root h1, #root h1 *, #root .oria-titre {
    font-family: "Arvo", Arial, sans-serif !important;
    font-weight: 700;
    color: #002855;
    letter-spacing: -0.01em;
    line-height: 1.15;
}
#root h1 { font-size: 2.3rem; padding-top: 0.25rem; }
.stApp h2, .stApp h3 { color: #002855; font-weight: 600; }
.stApp label p { font-weight: 600; color: #161616; }

/* ---------- Cartes blanches ---------- */
.stApp [class*="st-key-carte"] {
    background: #ffffff;
    border-radius: 0;
    padding: 2.25rem 2.5rem;
    box-shadow: 0 1px 2px rgba(0, 40, 85, 0.06), 0 10px 30px rgba(0, 40, 85, 0.10);
    margin-bottom: 1.25rem;
}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * { color: #4b5563; }

/* ---------- Angles droits, comme sur hec.ca ----------
   Zones de texte, champs et listes déroulantes (aussi réglé par baseRadius = "none"
   dans .streamlit/config.toml ; cette règle sert de secours). Les boutons, les
   pilules et les points du parcours gardent leur forme ronde (règles plus bas). */
.stApp [data-baseweb="textarea"], .stApp [data-baseweb="textarea"] *,
.stApp [data-baseweb="input"], .stApp [data-baseweb="input"] *,
.stApp [data-baseweb="select"] > div,
[data-baseweb="popover"] ul, [data-baseweb="popover"] > div {
    border-radius: 0 !important;
}

/* ---------- Bannières photo (accueil, fin des résultats) ---------- */
.oria-banniere {
    position: relative;
    overflow: hidden;
    border-radius: 0;
    background: #002855;            /* aplat si la photo est absente */
    color: #ffffff;
    margin-bottom: 1.5rem;
}
.oria-banniere .oria-photo {
    position: absolute; inset: 0;
    width: 100%; height: 100%;
    object-fit: cover;
    object-position: center 62%;
}
.oria-banniere .oria-voile { position: absolute; inset: 0; background: rgba(0, 40, 85, 0.72); }
.oria-banniere-fin .oria-voile { background: rgba(0, 40, 85, 0.80); }
.oria-banniere .oria-contenu { position: relative; }
.oria-banniere-accueil .oria-contenu { padding: 3rem 3rem 3.25rem; min-height: 320px;
    display: flex; flex-direction: column; justify-content: flex-end; }
.oria-banniere .oria-logo { display: block; align-self: flex-start; margin: 0; }
.oria-banniere-accueil .oria-logo { margin-bottom: auto; }
/* Titre de la bannière en BLANC, y compris l'élément intérieur que Streamlit ajoute
   (la règle générale « #root h1 * » le colorait en bleu). Contraste avec le voile à 72 %,
   pire cas sur un pixel blanc de la photo : 6,1. */
#root .oria-banniere .oria-titre,
#root .oria-banniere .oria-titre * {
    color: #ffffff !important;
}
#root .oria-banniere .oria-titre { font-size: 3.6rem; margin: 2.75rem 0 0.75rem; padding: 0; }
.oria-banniere .oria-accroche {
    font-size: 1.25rem; line-height: 1.55; max-width: 34rem; margin: 0; color: #ffffff;
}
.oria-banniere-fin .oria-contenu {
    padding: 2rem 2.5rem; display: flex; align-items: center; gap: 2rem;
    justify-content: space-between; flex-wrap: wrap;
}
.oria-banniere-fin .oria-surtitre {
    text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.85rem;
    font-weight: 600; margin: 0 0 0.35rem;
}
.oria-banniere-fin .oria-phrase { font-size: 1.3rem; font-weight: 600; margin: 0; max-width: 30rem; }

/* Bannière cliquable (lot 5) : texte blanc gardé, « Voir les services » souligné au survol et au clavier */
.stApp a.oria-banniere-lien, .stApp a.oria-banniere-lien:hover { display: block; text-decoration: none; color: #ffffff !important; }
.stApp a.oria-banniere-lien * { color: #ffffff !important; }
.oria-banniere-fin .oria-voir { font-size: 0.85rem; margin: 0.6rem 0 0 !important; text-decoration: underline; }
.stApp a.oria-banniere-lien:hover .oria-voir { text-decoration-thickness: 2px; }
.stApp a.oria-banniere-lien:focus-visible { outline: 3px solid #002855; outline-offset: 4px; }
.stApp a.oria-banniere-lien .oria-banniere { margin-bottom: 0; cursor: pointer; }

/* ---------- En-tête compact (écrans 1 à 6 et résultats) ---------- */
.oria-entete {
    display: flex; align-items: center; gap: 1.1rem;
    background: #002855; color: #ffffff;
    border-radius: 0; padding: 0.95rem 1.5rem;
    margin-bottom: 1.5rem;
}
.oria-entete .oria-separateur { width: 1px; align-self: stretch; background: rgba(255, 255, 255, 0.35); }
.oria-nom { font-weight: 600; font-size: 1.2rem; letter-spacing: 0.01em; color: #ffffff; }

/* ---------- Parcours en ligne (inspiré de « la ligne » du guide de marque) ---------- */
.oria-parcours { margin: -0.5rem 0 1.75rem; }
.oria-parcours-texte { color: #4b5563; font-size: 0.95rem; margin: 0 0 0.9rem; }
.oria-parcours-texte strong { color: #002855; }
.oria-parcours ol { list-style: none; display: flex; margin: 0; padding: 0; }
.oria-parcours li {
    flex: 1; position: relative; text-align: center;
    margin: 0; padding: 0; font-size: 0.8rem; color: #4b5563;
}
.oria-parcours li:not(:first-child)::before {         /* segment qui relie à l'étape précédente */
    content: ""; position: absolute; top: 8px; right: 50%;
    width: 100%; height: 3px; background: #d0d5dd; z-index: 0;
}
.oria-parcours li.fait::before, .oria-parcours li.courant::before { background: #0072ce; }
.oria-parcours .oria-point {
    position: relative; z-index: 1; display: block;
    width: 19px; height: 19px; margin: 0 auto 0.45rem;
    border-radius: 50%; background: #ffffff; border: 2px solid #9aa4b2; box-sizing: border-box;
}
.oria-parcours li.fait .oria-point { background: #0072ce; border-color: #0072ce; }
.oria-parcours li.courant .oria-point {
    border: 5px solid #0072ce; box-shadow: 0 0 0 4px rgba(0, 114, 206, 0.18);
}
.oria-parcours li.courant .oria-etape-nom { color: #002855; font-weight: 600; }

/* ---------- Boutons en pilule ---------- */
.stApp [data-testid="stBaseButton-primary"],
.stApp [data-testid="stBaseButton-secondary"] {
    border-radius: 999px;
    padding: 0.6rem 1.6rem;
    min-height: 2.9rem;
    font-weight: 600;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}
.stApp [data-testid="stBaseButton-primary"] * ,
.stApp [data-testid="stBaseButton-secondary"] * { color: inherit; font-weight: 600; }
.stApp [data-testid="stBaseButton-primary"] {
    background: #0072ce; border: 2px solid #0072ce; color: #ffffff;
}
.stApp [data-testid="stBaseButton-primary"]:hover {
    background: #002855; border-color: #002855; color: #ffffff;
}
.stApp [data-testid="stBaseButton-primary"]:disabled {
    background: #e4e8ee; border-color: #e4e8ee; color: #4b5563; cursor: not-allowed;
}
.stApp [data-testid="stBaseButton-secondary"] {
    background: #ffffff; border: 2px solid #002855; color: #002855;
}
.stApp [data-testid="stBaseButton-secondary"]:hover {
    background: #e8f1fa; border-color: #002855; color: #002855;
}
/* Focus clavier bien visible */
.stApp button:focus-visible {
    outline: 3px solid #002855 !important;
    outline-offset: 3px;
    box-shadow: 0 0 0 3px #ffffff;
}
/* Boutons du formulaire : la rangée « navigation » (st.container horizontal, « distribute »)
   met « Précédent » à gauche et « Suivant » à droite ; on garde la rangée sur une seule ligne. */
.stApp .st-key-navigation { flex-wrap: nowrap; justify-content: space-between; }
.stApp .st-key-navigation > div { width: auto; flex: none; }

/* ---------- Étiquettes en pilule des résultats ---------- */
.oria-pilule {
    display: inline-block; color: #002855; font-weight: 600; font-size: 0.85rem;
    padding: 0.25rem 0.85rem; border-radius: 999px; border: 1.5px solid transparent;
}
.oria-pilule-proche { background: #ffffff; border-color: #0072ce; }
.oria-pilule-specialisation { background: #8fe2b0; }
.oria-pilule-piste { background: #f2f0a1; }
.oria-source { color: #002855; font-size: 0.9rem; margin: 0.25rem 0 1.5rem; }

/* ---------- Cartes des résultats ----------
   Même carte blanche (st-key-carte…) et même marge intérieure pour les 5 professions et
   pour « Ce que nous avons compris ». Le contenu est un seul bloc HTML par carte. */
.stApp .oria-carte, .stApp .oria-compris { display: block; margin: 0; padding: 0; }
/* Remise à zéro des marges des paragraphes. Les règles plus bas commencent par
   « .stApp .oria-carte .classe » : elles sont plus précises que cette remise à zéro et
   l'emportent (lot 4c : avant, la remise à zéro écrasait les espaces sous le titre). */
.stApp .oria-carte p, .stApp .oria-compris p { margin: 0 !important; }
.stApp .oria-carte .oria-pilule { margin-bottom: 0.9rem; }
.stApp .oria-carte .oria-carte-titre {
    color: #002855; font-weight: 600; font-size: 1.45rem; line-height: 1.25;
    margin: 0 0 0.75rem !important;            /* environ 12 px avant « Pourquoi » */
}
.stApp .oria-carte .oria-pourquoi {
    background: #e8f1fa; border-left: 4px solid #0072ce;
    padding: 0.75rem 1rem; margin: 0 0 1rem !important;
    color: #161616; line-height: 1.5;
}
.stApp .oria-carte .oria-pourquoi strong { color: #002855; }
.stApp .oria-carte .oria-carte-description { line-height: 1.6; margin: 0 !important; }
.stApp .oria-carte .oria-suite-texte { margin: 0.6rem 0 0 !important; }

/* « Lire la suite » : <details> natif, même chevron que la section « Ce que nous avons compris » */
.stApp .oria-carte .oria-suite { margin: 0.5rem 0 0; padding: 0; border: 0; background: none; }
.stApp .oria-carte .oria-suite summary {
    display: inline-flex; align-items: center; gap: 0.35rem; cursor: pointer; list-style: none;
    color: #002855; font-weight: 600; font-size: 0.95rem; padding: 0;
}
.stApp .oria-suite summary::-webkit-details-marker { display: none; }
.stApp .oria-suite summary:focus-visible { outline: 3px solid #002855; outline-offset: 3px; }
.stApp .oria-suite[open] > summary .oria-chevron { transform: rotate(180deg); }

/* Appellations et domaine : sous un fin filet gris, petit texte gris, étiquette en gras */
.stApp .oria-carte .oria-carte-details {
    border-top: 1px solid #e4e8ee; margin-top: 1.1rem; padding-top: 0.9rem;
    display: flex; flex-direction: column; gap: 0.45rem;
    color: #4b5563; font-size: 0.9rem; line-height: 1.5;
}
.stApp .oria-carte .oria-carte-details strong { color: #4b5563; font-weight: 600; }
/* Boutons de vote : petits et sobres (même famille que les autres boutons, en plus petit) */
.stApp [class*="st-key-vote_"][class*="st-key-vote_"] { margin-top: 0.25rem; gap: 0.6rem; }
.stApp [class*="st-key-vote_"] [data-testid="stBaseButton-secondary"] {
    min-height: 2.1rem; padding: 0.15rem 1.1rem; border-width: 1.5px; border-color: #9aa4b2;
}
.stApp [class*="st-key-vote_"] [data-testid="stBaseButton-secondary"] p { font-size: 0.9rem !important; }
.oria-merci {
    display: flex; align-items: center; gap: 0.5rem; margin: 0.25rem 0 0 !important;
    color: #002855; font-size: 0.9rem; font-weight: 600;
}
/* Liens du lot 5 : bleu vif #0072ce sur blanc (contraste 4,9), soulignés */
.stApp .oria-carte .oria-lien { color: #0072ce; text-decoration: underline; font-weight: 600; }
.stApp .oria-carte .oria-lien:hover { color: #002855; }
.stApp .oria-carte .oria-lien:focus-visible { outline: 3px solid #002855; outline-offset: 2px; }

/* Section « Ce que nous avons compris » (<details> natif, chevron en SVG) */
.stApp details.oria-compris { border: 0; background: none; }
.stApp .oria-compris summary {
    display: flex; align-items: center; justify-content: space-between; gap: 1rem;
    cursor: pointer; list-style: none; padding: 0; margin: 0;
    min-height: 1.75rem; line-height: 1.3;
}
/* Lot 4d : titre et chevron centrés verticalement, même espace en haut et en bas quand la
   section est fermée. Aucune marge ajoutée par Streamlit autour du bloc ni sous le titre. */
.stApp .st-key-carte_compris [data-testid="stElementContainer"],
.stApp .st-key-carte_compris [data-testid="stMarkdown"],
.stApp .st-key-carte_compris [data-testid="stMarkdownContainer"] { margin: 0 !important; padding: 0 !important; }
.stApp .oria-compris summary > * { margin: 0 !important; }
.stApp .oria-compris .oria-chevron { display: block; }
.stApp .oria-compris summary::-webkit-details-marker { display: none; }
.stApp .oria-compris summary:focus-visible { outline: 3px solid #002855; outline-offset: 4px; }
.stApp .oria-compris-titre { color: #002855; font-weight: 600; font-size: 1.2rem; line-height: 1.3; display: block; }
.stApp .oria-chevron { transition: transform 0.15s ease; }
.stApp .oria-compris[open] > summary .oria-chevron { transform: rotate(180deg); }
.stApp .oria-compris .oria-compris-intro { margin: 1.1rem 0 0.8rem !important; }
.stApp .oria-compris-liste { margin: 0; padding-left: 1.2rem; display: flex; flex-direction: column; gap: 0.7rem; }
.stApp .oria-compris-liste li { margin: 0; }
.stApp .oria-compris-piste { display: block; font-weight: 600; color: #002855; }
.stApp .oria-compris-citation { display: block; color: #4b5563; font-size: 0.92rem; }
.stApp .oria-compris .oria-compris-message { color: #4b5563; font-size: 0.88rem; margin-top: 1rem !important; }

/* ---------- Pied de page ---------- */
.oria-pied {
    background: #002855; color: #ffffff;
    border-radius: 0; padding: 1.6rem 2rem;
    margin-top: 2.5rem;
    display: flex; flex-direction: column; align-items: flex-start; gap: 0.8rem;
}
.oria-pied p { margin: 0; font-size: 0.92rem; line-height: 1.5; color: #ffffff; }
.oria-pied .oria-logo { margin-left: -8px; }  /* compense la marge transparente du fichier du logo */

/* ---------- Icônes SVG ---------- */
.oria-icone { display: inline-block; flex: none; vertical-align: middle; }
.oria-tourne { animation: oria-tourne 0.9s linear infinite; transform-origin: 50% 50%; }
@keyframes oria-tourne { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .oria-tourne { animation-duration: 2.5s; } }

/* Les icônes Material de Streamlit ne se chargent pas (on verrait leur nom, par exemple
   « check » ou « expand_more ») : on les masque partout. Règle : icônes en SVG seulement. */
.stApp [data-testid="stIconMaterial"] { display: none !important; }

/* ---------- Zones de texte : on cache « Press Cmd+Enter to apply », on garde le compteur ----------
   Streamlit met dans InputInstructions un <span> par message : d'abord l'instruction anglaise,
   puis le compteur « n/1500 » s'il y a une limite. On cache tout sauf le dernier, et le point
   qui les sépare. « Autre compétence » n'a pas de compteur : on cache tout. */
.stApp [data-testid="InputInstructions"] > span:not(:last-child) { display: none !important; }
.stApp [data-testid="InputInstructions"] > span::before { content: none !important; margin: 0 !important; }
.stApp .st-key-rep_autre_competence [data-testid="InputInstructions"] { display: none !important; }

/* ---------- Message sous un champ ---------- */
.oria-alerte {
    color: #002855; font-weight: 600; font-size: 0.95rem;
    border-left: 4px solid #0072ce; background: #e8f1fa;
    padding: 0.6rem 0.9rem; margin: 0.25rem 0 0.5rem;
}

/* ---------- Boîte d'analyse ---------- */
.oria-boite {
    background: #ffffff;
    padding: 2.25rem 2.5rem;
    box-shadow: 0 1px 2px rgba(0, 40, 85, 0.06), 0 10px 30px rgba(0, 40, 85, 0.10);
    margin-bottom: 1.25rem;
}
.oria-analyse-titre { color: #002855; font-weight: 600; font-size: 1.2rem; margin: 0 0 1.1rem; }
.oria-etapes { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 0.95rem; }
.oria-etape { display: flex; align-items: flex-start; gap: 0.8rem; margin: 0; padding: 0; color: #4b5563; }
.oria-etape .oria-icone { margin-top: 0.1rem; }
.oria-etape-texte { display: flex; flex-direction: column; gap: 0.2rem; line-height: 1.45; }
.oria-etape-fait { color: #002855; }
.oria-etape-en_cours { color: #002855; font-weight: 600; }
.oria-etape-note { color: #4b5563; font-size: 0.85rem; font-weight: 400; }
.oria-analyse-terminee {
    display: flex; align-items: center; gap: 0.5rem;
    color: #002855; font-size: 0.95rem; font-weight: 600; margin: 0 0 1rem;
}
/* Texte lu seulement par les lecteurs d'écran */
.oria-cache {
    position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
    overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0;
}

/* ---------- Clavardage (lot 10) : même carte blanche, bulles à angles droits ---------- */
.stApp .oria-clav-titre { color: #002855; font-weight: 600; font-size: 1.1rem; line-height: 1.3; margin: 0 0 0.9rem !important; }
.stApp .oria-clav-intro { color: #4b5563; font-size: 0.95rem; margin: 0 0 1rem !important; }
/* Lot 10e : les deux bulles ont la même largeur maximale, les mêmes marges et la même bordure de
   4 px (à droite pour l'étudiant, à gauche pour l'assistant). Les marges de liste de Streamlit
   sont annulées pour que rien ne décale une bulle plus que l'autre. */
.stApp .oria-clav-fil { list-style: none !important; margin: 0 0 0.9rem !important; padding: 0 !important;
    display: flex; flex-direction: column; gap: 0.7rem; }
.stApp .oria-clav-fil li { list-style: none; margin: 0 !important; padding: 0.7rem 0.9rem !important; max-width: 85%;
    box-sizing: border-box; line-height: 1.5; font-size: 0.98rem; }
.stApp .oria-clav-fil li::marker { content: none; }
.stApp .oria-clav-etudiant { align-self: flex-end; background: #002855; color: #ffffff; border-right: 4px solid #0072ce; }
.stApp .oria-clav-assistant { align-self: flex-start; background: #e8f1fa; color: #002855; border-left: 4px solid #0072ce; }
.stApp .st-key-clav_suggestions { gap: 0.45rem; margin-bottom: 0.4rem; }
.stApp .st-key-clav_suggestions button { width: 100%; justify-content: flex-start; text-align: left;
    padding: 0.45rem 0.9rem; min-height: 0; }
.stApp .st-key-clav_suggestions button p { font-size: 0.9rem; line-height: 1.35; }
.stApp .oria-clav-qui { display: block; font-size: 0.78rem; font-weight: 600; margin-bottom: 0.15rem; opacity: 0.85; }
.stApp .oria-clav-reste { color: #4b5563; font-size: 0.85rem; margin: 0.3rem 0 0 !important; }
.stApp .st-key-carte_clavardage [data-testid="stForm"] { border: 0; padding: 0; }
/* Lot 10d : notice permanente ; place réservée au compteur « 0/500 » pour que le texte d'exemple
   ne passe jamais dessous. */
.stApp .oria-clav-notice { color: #4b5563; font-size: 0.85rem; line-height: 1.45; margin: 0.75rem 0 0 !important;
    padding-top: 0.75rem; border-top: 1px solid #e4e8ee; }  /* lot 10e : filet fin, taille de « Il te reste » */
/* Lot 10e : cadre du panneau (tous les écrans) : coins droits, légère ombre, remplissage régulier de
   22 px, et en haut la ligne signature : court bloc bleu foncé, puis segment bleu vif, 6 px. */
.stApp .st-key-carte_clavardage {
    padding: 1.375rem !important; border-radius: 0;
    border-top: 6px solid #002855; border-image: linear-gradient(to right, #002855 0 4.5rem, #0072ce 4.5rem 100%) 1;
    box-shadow: 0 2px 4px rgba(0, 40, 85, 0.10), 0 12px 32px rgba(0, 40, 85, 0.18);
}
.stApp .st-key-carte_clavardage input[type="text"] { padding-right: 4.5rem !important; text-overflow: ellipsis; }

/* ---------- Bulle et panneau du clavardage (lot 10c) ----------
   Écran étroit (moins de 1100 px) : bulle et panneau restent sous le bouton PDF, dans la page.
   Écran d'ordinateur : bulle fixée en bas à droite ; panneau ouvert au-dessus d'elle. Quand le
   panneau est ouvert, les résultats se décalent vers la gauche (:has) : il ne cache aucune carte. */
.stApp .st-key-clav_script { display: none; }
.stApp .st-key-bulle_clavardage button { box-shadow: 0 6px 18px rgba(0, 40, 85, 0.28); padding: 0.8rem 1.5rem; min-height: 3.25rem; }
.stApp .st-key-bulle_clavardage button p { font-size: 1.0625rem; font-weight: 600; line-height: 1.3; }  /* 17 px (lot 10d) */
.stApp .st-key-bulle_clavardage button p::before {
    content: ""; display: inline-block; width: 1.15em; height: 1.15em; margin-right: 0.5em;
    vertical-align: -0.2em; background: no-repeat center / contain
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23ffffff' stroke-width='2' stroke-linejoin='round'%3E%3Cpath d='M4 4h16v12H9l-5 4z'/%3E%3C/svg%3E");
}
@media (min-width: 1100px) {
    .stApp .st-key-bulle_clavardage {
        position: fixed; right: 1.25rem; bottom: 1.25rem; z-index: 1000; width: auto;
    }
    .stApp .st-key-carte_clavardage {
        position: fixed; right: 1.25rem; bottom: 5.25rem; z-index: 1000;
        width: 24.5rem; box-sizing: border-box; max-height: calc(100vh - 10rem); overflow-y: auto; margin: 0;
        box-shadow: 0 2px 4px rgba(0, 40, 85, 0.10), 0 16px 40px rgba(0, 40, 85, 0.25);
    }
    .stApp .oria-clav-titre { white-space: nowrap; }  /* lot 10e : 392 px de large, le titre tient sur une ligne */
    [data-testid="stMainBlockContainer"]:has(.st-key-bulle_clavardage) { padding-bottom: 6rem; }
    [data-testid="stMainBlockContainer"]:has(.st-key-carte_clavardage) {
        margin-right: 27.5rem; margin-left: max(1rem, calc((100vw - 27.5rem - 880px) / 2));
    }
}

/* ---------- Écrans étroits (téléphone) ---------- */
@media (max-width: 640px) {
    [data-testid="stMainBlockContainer"] { padding-left: 0.9rem; padding-right: 0.9rem; }
    .stApp [class*="st-key-carte"], .oria-boite { padding: 1.4rem 1.25rem; border-radius: 0; }
    #root h1 { font-size: 1.85rem; }
    .oria-banniere-accueil .oria-contenu { padding: 1.75rem 1.5rem 2rem; min-height: 260px; }
    .oria-banniere-accueil .oria-titre { font-size: 2.4rem; margin-top: 1.75rem; }
    .oria-banniere .oria-accroche { font-size: 1.08rem; }
    .oria-banniere-fin .oria-contenu { padding: 1.5rem; }
    .oria-parcours li .oria-etape-nom { display: none; }          /* on garde seulement les points */
    .oria-parcours li.courant .oria-etape-nom { display: none; }  /* le nom est dans la phrase au-dessus */
    .oria-pied { padding: 1.3rem 1.25rem; }
}
"""


def style():
    """Bloc <style> complet (polices intégrées + CSS)."""
    return "<style>\n" + _polices() + "\n" + CSS + "\n</style>"


def banniere_accueil(accroche):
    logo = _logo(36) or ""
    return (
        '<section class="oria-banniere oria-banniere-accueil">'
        + _photo(PHOTO_ACCUEIL, TEXTE_ALT_ACCUEIL)
        + '<div class="oria-voile"></div>'
        '<div class="oria-contenu">'
        + logo
        + '<h1 class="oria-titre">orIAntation</h1>'
        f'<p class="oria-accroche">{accroche}</p>'
        "</div></section>"
    )


def en_tete_compact():
    logo = _logo(26)
    if logo:
        interieur = logo + '<span class="oria-separateur" aria-hidden="true"></span>'
    else:
        interieur = ""
    return f'<div class="oria-entete">{interieur}<span class="oria-nom">orIAntation</span></div>'


def parcours(etape_courante, titre):
    """Parcours en ligne des six étapes ; l'étape courante est mise en évidence."""
    points = []
    for numero, nom in enumerate(ETAPES, 1):
        if numero < etape_courante:
            classe, extra = "fait", ""
        elif numero == etape_courante:
            classe, extra = "courant", ' aria-current="step"'
        else:
            classe, extra = "a-venir", ""
        points.append(
            f'<li class="{classe}"{extra}><span class="oria-point" aria-hidden="true"></span>'
            f'<span class="oria-etape-nom">{nom}</span></li>'
        )
    return (
        '<nav class="oria-parcours" aria-label="Progression dans le questionnaire">'
        f'<p class="oria-parcours-texte"><strong>Étape {etape_courante} sur {len(ETAPES)}</strong>'
        f" · {titre}</p>"
        f'<ol>{"".join(points)}</ol></nav>'
    )


def banniere_fin(url=None):
    """Bannière « Ta prochaine étape ». Avec une adresse (lot 5), toute la bannière est un lien qui
    s'ouvre dans un nouvel onglet, avec « Voir les services » en petit sous le texte."""
    logo = _logo(30) or '<span class="oria-nom">orIAntation</span>'
    voir = (
        '<p class="oria-voir">Voir les services<span class="oria-cache"> (s\'ouvre dans un nouvel onglet)</span></p>'
        if url else ""
    )
    banniere = (
        '<section class="oria-banniere oria-banniere-fin">'
        + _photo(PHOTO_FIN, TEXTE_ALT_FIN)
        + '<div class="oria-voile"></div>'
        '<div class="oria-contenu"><div>'
        '<p class="oria-surtitre">Ta prochaine étape</p>'
        '<p class="oria-phrase">En parler avec un conseiller du Service de gestion de carrière.</p>'
        + voir
        + "</div>"
        + logo
        + "</div></section>"
    )
    if not url:
        return banniere
    return (f'<a class="oria-banniere-lien" href="{escape(url, quote=True)}" target="_blank" '
            f'rel="noopener noreferrer">{banniere}</a>')


def pied_de_page():
    logo = _logo(26) or '<span class="oria-nom">orIAntation</span>'
    return (
        '<footer class="oria-pied">'
        + logo
        + "<p>Prototype conçu pour le Service de gestion de carrière de HEC Montréal. "
        "Projet de cours, non officiel.</p></footer>"
    )


# ---------- Icônes en SVG (aucun emoji, aucune police d'icônes) ----------
# Couleurs de l'application : bleu vif #0072ce, bleu principal #002855, gris #9aa4b2.

def icone_crochet(taille=22):
    """Cercle bleu plein avec un crochet blanc : étape finie."""
    return (
        f'<svg class="oria-icone" width="{taille}" height="{taille}" viewBox="0 0 24 24" aria-hidden="true">'
        '<circle cx="12" cy="12" r="11" fill="#0072ce"/>'
        '<path d="M7 12.4l3.3 3.3L17.2 8.8" fill="none" stroke="#ffffff" stroke-width="2.4" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def icone_a_venir(taille=22):
    """Cercle gris vide : étape à venir."""
    return (
        f'<svg class="oria-icone" width="{taille}" height="{taille}" viewBox="0 0 24 24" aria-hidden="true">'
        '<circle cx="12" cy="12" r="10" fill="none" stroke="#9aa4b2" stroke-width="2"/></svg>'
    )


def icone_en_cours(taille=22):
    """Petit cercle qui tourne (animation CSS « oria-tourne ») : étape en cours."""
    return (
        f'<svg class="oria-icone oria-tourne" width="{taille}" height="{taille}" viewBox="0 0 24 24" aria-hidden="true">'
        '<circle cx="12" cy="12" r="10" fill="none" stroke="#d0d5dd" stroke-width="2.6"/>'
        '<path d="M12 2a10 10 0 0 1 10 10" fill="none" stroke="#0072ce" stroke-width="2.6" stroke-linecap="round"/>'
        "</svg>"
    )


def icone_onglet():
    """Icône de l'onglet du navigateur, dessinée dans le code (remplace l'emoji de boussole).

    Cercle bleu foncé #002855 avec un crochet bleu poudre #92c1e9. Renvoie None si Pillow manque.
    """
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None
    image = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    dessin = ImageDraw.Draw(image)
    dessin.ellipse((2, 2, 62, 62), fill=(0, 40, 85, 255))
    dessin.line([(19, 33), (28, 42), (46, 23)], fill=(146, 193, 233, 255), width=7, joint="curve")
    return image


# ---------- Boîte d'analyse (remplace st.status et la roue du premier chargement) ----------
_ETATS_ETAPE = {
    "fait": (icone_crochet, "terminée"),
    "en_cours": (icone_en_cours, "en cours"),
    "a_venir": (icone_a_venir, "à venir"),
}


def boite_analyse(etapes, etats, note=None):
    """Boîte blanche « Analyse de ton profil » avec les étapes et leur icône.

    etapes : les noms des étapes (textes fixes) ; etats : « fait », « en_cours » ou « a_venir »
    pour chacune ; note : petit texte gris affiché sous l'étape en cours (texte fixe), ou None.
    """
    lignes = []
    for nom, etat in zip(etapes, etats):
        icone, lecteur = _ETATS_ETAPE[etat]
        sous_note = f'<span class="oria-etape-note">{note}</span>' if note and etat == "en_cours" else ""
        lignes.append(
            f'<li class="oria-etape oria-etape-{etat}">{icone(22)}'
            f'<span class="oria-etape-texte">{nom}<span class="oria-cache"> ({lecteur})</span>{sous_note}</span></li>'
        )
    return (
        '<section class="oria-boite oria-analyse" role="status" aria-live="polite">'
        '<p class="oria-analyse-titre">Analyse de ton profil</p>'
        f'<ol class="oria-etapes">{"".join(lignes)}</ol></section>'
    )


def analyse_terminee():
    """Une seule ligne discrète, une fois l'analyse finie."""
    return f'<p class="oria-analyse-terminee" role="status">{icone_crochet(18)}<span>Analyse terminée</span></p>'


def alerte(texte):
    """Petit message sous un champ (texte fixe), annoncé aux lecteurs d'écran."""
    return f'<p class="oria-alerte" role="alert">{texte}</p>'


# ---------- Cartes des résultats et section « Ce que nous avons compris » ----------
def _e(texte):
    """Échappe un texte avant de le mettre dans du HTML (textes de l'étudiant ou du modèle).

    Les retours à la ligne deviennent des espaces : une ligne vide terminerait le bloc HTML
    dans st.markdown et afficherait la suite comme du texte brut.
    """
    # Espaces ordinaires seulement : l'espace insécable (guillemets « », lot 4d) est gardé.
    return escape(re.sub(r"[ \t\r\n\f\v]+", " ", str(texte or "")).strip(), quote=True)


PHRASES_VISIBLES = 2  # phrases de la description montrées avant « Lire la suite »


def couper_description(texte, nombre=PHRASES_VISIBLES):
    """(début, reste) : les `nombre` premières phrases, puis la suite ("" si la description est courte).

    Une phrase finit par . ! ou ? suivi d'une espace et d'une majuscule (ou d'un guillemet).
    """
    texte = " ".join(str(texte or "").split())
    phrases = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Ý«])", texte) if texte else []
    return " ".join(phrases[:nombre]), " ".join(phrases[nombre:])


# La citation au début du « Pourquoi : », entre guillemets droits, courbes ou français (comme
# llm.citation_explication). L'affichage la remet entre « » avec des espaces insécables (lot 4d).
_CITATION_DEBUT = re.compile(r"^(\W*?(?:tu as écrit\s*:?\s*)?)[«\"“”]\s*([^«»\"“”]+?)\s*[»\"“”]", re.IGNORECASE)
ESPACE_INSECABLE = "\u00a0"


def guillemets_francais(explication):
    """Remplace les guillemets autour de la citation du début par « » avec des espaces insécables.

    Affichage seulement : la vérification (llm.verifier_citation_explication) ne change pas.
    """
    texte = str(explication or "")
    return _CITATION_DEBUT.sub(
        lambda m: f"{m.group(1)}«{ESPACE_INSECABLE}{m.group(2)}{ESPACE_INSECABLE}»", texte, count=1
    )


# ---------- Données de marché (lot 6) : affichées seulement, en gris comme les autres détails ----------
# Diagnostic 2028 d'Emploi Québec -> texte affiché (minuscules du fichier variables : « Léger Déficit »).
# « Non publié » et toute autre valeur : aucune ligne.
DIAGNOSTICS = {
    "déficit": "déficit de main-d'œuvre",
    "léger déficit": "léger déficit",
    "équilibre": "équilibre",
    "léger surplus": "léger surplus",
    "surplus": "surplus",
}
ESPACE_FINE = "\u202f"  # espace insécable fine, entre les milliers


def _montant(texte, decimales):
    """« 62.5 » -> « 62,50 » ; « 84000 » -> « 84 000 ». Mise en forme seulement : la valeur ne change pas."""
    nombre = float(texte)
    entier, _, fraction = f"{nombre:,.{decimales}f}".partition(".")
    entier = entier.replace(",", ESPACE_FINE)
    return f"{entier},{fraction}" if decimales else entier


def paires_marche(marche):
    """Les données de marché sous forme de paires (libellé, valeur), seulement celles qui existent.

    Utilisée par l'écran (lignes_marche) et par le PDF (export_pdf) : mêmes textes aux deux endroits.
    marche : la ligne de data_prototype/marche.csv pour cette profession, ou None. Une case vide,
    une unité inconnue ou un diagnostic « Non publié » ne donnent aucune paire.
    """
    if not marche:
        return []
    paires = []
    salaire, unite = (marche.get("salaire_median_qc") or "").strip(), (marche.get("unite_salaire") or "").strip()
    try:
        if salaire and unite == "horaire":
            paires.append(("Salaire médian au Québec", f"{_montant(salaire, 2)}{ESPACE_INSECABLE}$ de l'heure"))
        elif salaire and unite == "annuel":
            paires.append(("Salaire médian au Québec", f"{_montant(salaire, 0)}{ESPACE_INSECABLE}$ par année"))
    except ValueError:
        pass  # valeur illisible : rien d'affiché, jamais de valeur inventée
    diagnostic = DIAGNOSTICS.get((marche.get("diagnostic_2028") or "").strip().lower())
    if diagnostic:
        paires.append(("Perspectives d'emploi au Québec, 2024 à 2028", diagnostic))
    return paires


def lignes_marche(marche):
    """Les lignes « Salaire médian » et « Perspectives d'emploi » de l'écran (HTML)."""
    return [f"<p><strong>{libelle} :</strong> {valeur}</p>" for libelle, valeur in paires_marche(marche)]


def carte_profession(etiquette_classe, etiquette_texte, titre, explication, description, appellations, domaine,
                     url_academos=None, marche=None):
    """Contenu d'une carte : pastille, titre, « Pourquoi : », description (deux phrases, puis
    « Lire la suite » si elle est plus longue), puis appellations et domaine sous un filet gris."""
    pourquoi = (
        f'<p class="oria-pourquoi"><strong>Pourquoi :</strong> '
        f'{_e(couper_extrait(guillemets_francais(explication)))}</p>'  # lot 13 : fin coupée réparée
        if explication else ""
    )
    debut, reste = couper_description(description)
    suite = (
        '<details class="oria-suite">'
        f'<summary><span>Lire la suite</span>{CHEVRON}</summary>'
        f'<p class="oria-carte-description oria-suite-texte">{_e(reste)}</p></details>'
        if reste else ""
    )
    details = []
    if appellations:
        details.append(f"<p><strong>Exemples d'appellations d'emploi :</strong> {_e(' ; '.join(appellations))}</p>")
    details.append(f"<p><strong>Domaine :</strong> {_e(domaine)}</p>")
    details += lignes_marche(marche)  # lot 6 : sous le domaine, seulement si la donnée existe
    if url_academos:  # lot 5 : lien vers Académos, dans un nouvel onglet
        details.append(
            "<p><strong>Parler à quelqu'un qui fait ce métier :</strong> "
            f"cherche « {_e(titre)} » sur "
            f'<a class="oria-lien" href="{_e(url_academos)}" target="_blank" rel="noopener noreferrer">Académos'
            '<span class="oria-cache"> (s\'ouvre dans un nouvel onglet)</span></a></p>'
        )
    return (
        '<article class="oria-carte">'
        + pilule(etiquette_classe, _e(etiquette_texte))
        + f'<p class="oria-carte-titre" role="heading" aria-level="3">{_e(titre)}</p>'
        + pourquoi
        + f'<p class="oria-carte-description">{_e(debut)}</p>'
        + suite
        + '<div class="oria-carte-details">' + "".join(details) + "</div>"
        + "</article>"
    )


CHEVRON = (
    '<svg class="oria-icone oria-chevron" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true">'
    '<path d="M6 9l6 6 6-6" fill="none" stroke="#002855" stroke-width="2.2" stroke-linecap="round" '
    'stroke-linejoin="round"/></svg>'
)


def section_compris(pistes, message=None, aucune=False):
    """Section repliable (<details>, ouverte au départ) : les pistes et leur citation."""
    if aucune:
        corps = (
            '<p class="oria-compris-intro">Tu n\'as rien écrit dans tes intérêts ni dans tes expériences : '
            "tes pistes viennent seulement des compétences que tu as cochées.</p>"
        )
    else:
        elements = "".join(
            f'<li><span class="oria-compris-piste">{_e(p["texte"])}</span>'
            f'<span class="oria-compris-citation">D\'après : « {_e(p.get("citation") or p["texte"])} »</span></li>'
            for p in pistes
        )
        corps = (
            '<p class="oria-compris-intro">Voici les idées que nous avons retenues dans tes réponses :</p>'
            f'<ul class="oria-compris-liste">{elements}</ul>'
        )
    if message:
        corps += f'<p class="oria-compris-message">{_e(message)}</p>'
    return (
        '<details class="oria-compris" open>'
        f'<summary><span class="oria-compris-titre">Ce que nous avons compris de ton profil</span>{CHEVRON}</summary>'
        f"{corps}</details>"
    )


def merci_avis():
    """« Merci pour ton avis » : remplace les boutons de vote d'une carte (texte fixe, icône SVG)."""
    return f'<p class="oria-merci" role="status">{icone_crochet(16)}<span>Merci pour ton avis</span></p>'


def pilule(etiquette_classe, texte):
    return f'<span class="oria-pilule oria-pilule-{etiquette_classe}">{texte}</span>'


# ---------- Clavardage après les résultats (lot 10) ----------
TITRE_ASSISTANT = "Pose tes questions à l'assistant\u00a0IA"  # lot 10e : espace insécable, jamais « IA » seul
MESSAGE_BIENVENUE = ("Salut ! Je suis l'assistant IA d'orIAntation. Demande-moi ce que fait un de ces métiers "
                     "au quotidien, ou en quoi deux pistes se ressemblent.")
QUESTIONS_SUGGEREES = (  # lot 10e : (texte du bouton, gabarit de la question envoyée ; {titre} = piste 1)
    ("Que fait ce métier au quotidien ?", "Que fait ce métier au quotidien ? (piste 1 : {titre})"),
    ("En quoi les pistes 1 et 2 se ressemblent ?", "En quoi les pistes 1 et 2 se ressemblent ?"),
    ("Quelles pistes ont les meilleures perspectives d'emploi ?",
     "Quelles pistes ont les meilleures perspectives d'emploi ?"),
)


def entete_clavardage(intro=None):
    """Titre du panneau (texte fixe). Lot 10e : la phrase d'accueil n'est plus un paragraphe gris ; elle
    devient la 1re bulle du fil (MESSAGE_BIENVENUE). intro reste accepté pour les anciens tests."""
    corps = f'<p class="oria-clav-titre" role="heading" aria-level="2">{_e(TITRE_ASSISTANT)}</p>'
    return corps + (f'<p class="oria-clav-intro">{_e(intro)}</p>' if intro else "")


def fil_clavardage(echanges, en_attente=None, bienvenue=False):
    """Les échanges de la session (questions et réponses toujours échappées). en_attente : une question
    envoyée dont la réponse n'est pas encore arrivée (affichée avec « Réponse en préparation… »).
    bienvenue : lot 10e, 1re bulle de l'assistant, affichée seulement (jamais dans l'historique envoyé
    au modèle, jamais comptée dans les 10 questions)."""
    elements = []
    if bienvenue:
        elements.append(f'<li class="oria-clav-assistant oria-clav-bienvenue"><span class="oria-clav-qui">Assistant IA</span>'
                        f'{_e(MESSAGE_BIENVENUE)}</li>')
    for echange in echanges:
        elements.append(f'<li class="oria-clav-etudiant"><span class="oria-clav-qui">Toi</span>{_e(echange["question"])}</li>')
        elements.append(f'<li class="oria-clav-assistant"><span class="oria-clav-qui">Assistant IA</span>{_e(echange["reponse"])}</li>')
    if en_attente:
        elements.append(f'<li class="oria-clav-etudiant"><span class="oria-clav-qui">Toi</span>{_e(en_attente)}</li>')
        elements.append('<li class="oria-clav-assistant" role="status"><span class="oria-clav-qui">Assistant IA</span>'
                        "Réponse en préparation…</li>")
    if not elements:
        return ""
    return f'<ul class="oria-clav-fil" aria-live="polite">{"".join(elements)}</ul>'


def script_focus_clavardage(cible, numero):
    """Lot 10c : petit script fixe (aucune donnée de l'étudiant). cible = "champ" : curseur dans le champ
    de question et fil déroulé jusqu'en bas ; cible = "bulle" : curseur remis sur la bulle. Le numéro
    rend chaque script différent du précédent, pour que le navigateur le relance."""
    if cible == "champ":
        corps = ("var p=document.querySelector('.st-key-carte_clavardage');"
                 "var c=p&&p.querySelector('input[type=\"text\"]');"
                 "if(!c){return false;}p.scrollTop=p.scrollHeight;c.focus();return true;")
    else:
        corps = ("var c=document.querySelector('.st-key-bulle_clavardage button');"
                 "if(!c){return false;}c.focus();return true;")
    return (f"<script>/* focus {int(numero)} */(function(){{var n=0;function f(){{{corps}}}"
            "(function essai(){if(!f()&&++n<40){setTimeout(essai,50);}})();})();</script>")


NOTICE_ASSISTANT = ("L'assistant IA peut se tromper. Vérifie l'information importante avec le "
                    "Service de gestion de carrière de HEC Montréal.")


def notice_assistant():
    """Lot 10d : notice permanente, en petit texte discret, sous le champ et le bouton Envoyer."""
    return f'<p class="oria-clav-notice">{_e(NOTICE_ASSISTANT)}</p>'


def questions_restantes(nombre):
    """« Il te reste n questions » sous le champ (texte fixe)."""
    mot = "question" if nombre == 1 else "questions"
    return f'<p class="oria-clav-reste">Il te reste {int(nombre)} {mot} pour cette séance.</p>'
