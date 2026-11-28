"""Export PDF d'une page des résultats (lot 9).

Reprend seulement ce qui est déjà affiché à l'écran : aucun appel au modèle, aucune recherche, aucun
fichier écrit sur le disque (le PDF est produit en mémoire, en octets). Bibliothèque : reportlab.

Polices : Arvo Bold (titres, libre, dans assets_libres/fonts) et Helvetica (texte). Outfit n'est pas
utilisée : le fichier libre est une police variable dont reportlab ne lit que la graisse « Thin ».
"""

import datetime
import html
import io
from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph

import interface

POLICE_TITRE = "Arvo-Bold"
FICHIER_TITRE = Path(__file__).resolve().parent / "assets_libres" / "fonts" / "arvo" / "Arvo-Bold.ttf"
TEXTE, TEXTE_GRAS = "Helvetica", "Helvetica-Bold"

BLEU = HexColor("#002855")
BLEU_VIF = HexColor("#0072ce")
GRIS = HexColor("#4a4a4a")
FILET = HexColor("#c9d3de")
FOND_PROFIL = HexColor("#e8f1fa")
# Mêmes couleurs que les pastilles de l'écran.
COULEURS_ETIQUETTES = {"proche": HexColor("#ffffff"), "specialisation": HexColor("#8fe2b0"), "piste": HexColor("#f2f0a1")}

TITRE_PAGE = "orIAtation : tes pistes de carrière"
MENTION = "Projet de cours, non officiel"
AVERTISSEMENT = "Ces pistes sont des suggestions à explorer, pas une décision. Parles-en avec le service de carrière."

LARGEUR, HAUTEUR = letter
MARGE = 36
LARGEUR_UTILE = LARGEUR - 2 * MARGE
ESPACE = 6  # espace entre deux blocs
MAX_INTERETS = 3
MAX_CARACTERES_INTERET = 70


def nom_fichier(date):
    """orIAtation_resultats_AAAA-MM-JJ.pdf"""
    return f"orIAtation_resultats_{date.isoformat()}.pdf"


def _police_titre():
    """Enregistre Arvo Bold (une seule fois). Absente : Helvetica gras à la place."""
    if POLICE_TITRE in pdfmetrics.getRegisteredFontNames():
        return POLICE_TITRE
    try:
        pdfmetrics.registerFont(TTFont(POLICE_TITRE, str(FICHIER_TITRE)))
        return POLICE_TITRE
    except Exception:  # fichier absent ou illisible : l'export continue avec Helvetica
        return TEXTE_GRAS


def _propre(texte):
    """Texte sûr pour le PDF : retire les caractères que la police ne sait pas dessiner (ils
    s'afficheraient comme des carrés), puis échappe pour reportlab. Les accents, « », œ et l'espace
    insécable sont gardés."""
    texte = str(texte or "").replace(" ", " ").replace("‑", "-")
    texte = "".join(c for c in texte if c in "\n" or _dans_winansi(c))
    return html.escape(texte, quote=False)


def _dans_winansi(c):
    try:
        c.encode("cp1252")
    except UnicodeEncodeError:
        return False
    return c.isprintable() or c == " "


def raccourcir(texte, maximum):
    """Coupe à la limite, au dernier mot entier, avec des points de suspension. Sans effet si assez court."""
    texte = " ".join(str(texte or "").split())
    if maximum is None or len(texte) <= maximum:
        return texte
    coupe = texte[: max(maximum - 1, 1)]
    if " " in coupe:
        coupe = coupe.rsplit(" ", 1)[0]
    return coupe.rstrip(" ,;:.« ") + "…"


def resume_profil(annee, specialisation, pistes, competences=()):
    """Trois lignes au plus : année et spécialisation, intérêts (2 ou 3 pistes déjà affichées dans
    « Ce que nous avons compris », raccourcies), puis rien d'autre. Sans piste : compétences cochées."""
    lignes = [
        f"Année : {annee or 'non précisée'}",
        f"Spécialisation : {specialisation or 'non précisée'}",
    ]
    interets = [raccourcir(p.get("texte"), MAX_CARACTERES_INTERET) for p in (pistes or []) if p.get("texte")]
    if not interets:
        interets = [raccourcir(c, MAX_CARACTERES_INTERET) for c in competences if c]
    interets = interets[:MAX_INTERETS]
    if interets:
        return [lignes[0] + "  |  " + lignes[1], "Ce que nous avons retenu : " + " ; ".join(interets)]
    return [lignes[0] + "  |  " + lignes[1]]


def _style(nom, police=TEXTE, taille=9, interligne=None, couleur=GRIS, **autres):
    return ParagraphStyle(nom, fontName=police, fontSize=taille, leading=interligne or taille * 1.28,
                          textColor=couleur, **autres)


def _paragraphe(texte_xml, style):
    return Paragraph(texte_xml, style)


def _blocs_carte(position, profession, etiquette, explication, marche, url_academos, police_titre, limite):
    """Les paragraphes d'une carte. limite : nombre maximal de caractères de l'explication (None = tout)."""
    titre = _paragraphe(f"{position}. {_propre(profession['titre'])}", _style("t", police_titre, 11.5, 14, BLEU))
    blocs = [titre]
    if explication:
        texte = raccourcir(interface.guillemets_francais(explication), limite)
        blocs.append(_paragraphe(f"<b>Pourquoi :</b> {_propre(texte)}", _style("p", TEXTE, 9, 11.5)))
    paires = interface.paires_marche(marche)
    if paires:
        morceaux = " &nbsp;|&nbsp; ".join(f"<b>{_propre(lib)} :</b> {_propre(val)}" for lib, val in paires)
        blocs.append(_paragraphe(morceaux, _style("m", TEXTE, 8.5, 11, GRIS)))
    lien = (
        f'Académos : cherche « {_propre(profession["titre"])} » sur '
        f'<a href="{html.escape(url_academos)}" color="#0072ce"><u>{_propre(url_academos.split("//")[-1])}</u></a>'
    )
    blocs.append(_paragraphe(lien, _style("a", TEXTE, 8.5, 11, GRIS)))
    return blocs


def _hauteur(blocs, largeur):
    return sum(b.wrap(largeur, 10000)[1] for b in blocs)


def produire_pdf(resultats, annee, specialisation, pistes, marche_par_code, note_marche,
                 url_academos, url_carriere, competences=(), date=None, compresser=True):
    """Retourne le PDF (octets) d'une seule page.

    resultats : la liste affichée à l'écran, (profession, (texte_etiquette, classe), explication ou None).
    pistes : les pistes du découpage déjà affichées (dictionnaires avec « texte »).
    marche_par_code : lignes de marche.csv par code (une piste sans ligne n'affiche pas de chiffres).
    compresser=False sert aux tests (texte lisible dans le fichier).
    Si le contenu dépasse la page, seules les explications sont raccourcies (jamais les chiffres ni les sources).
    """
    date = date or datetime.date.today()
    police_titre = _police_titre()
    cadre = LARGEUR_UTILE - 24  # intérieur d'une carte

    # Blocs fixes : résumé, pied de page.
    style_profil = _style("pr", TEXTE, 9.5, 12.5, BLEU)
    lignes_profil = [_paragraphe(_propre(ligne), style_profil) for ligne in resume_profil(annee, specialisation, pistes, competences)]
    lien_carriere = _paragraphe(
        "Pour aller plus loin : "
        f'<a href="{html.escape(url_carriere)}" color="#0072ce"><u>Service de gestion de carrière de HEC Montréal</u></a>',
        _style("c", TEXTE, 9, 11.5, BLEU))
    sources = _paragraphe(_propre(note_marche), _style("s", TEXTE, 7, 8.6, GRIS))
    avertissement = _paragraphe(_propre(AVERTISSEMENT), _style("av", TEXTE_GRAS, 9, 11.5, BLEU))
    pied = [lien_carriere, avertissement, sources]
    hauteur_entete = 62
    hauteur_pied = _hauteur(pied, LARGEUR_UTILE) + 3 * ESPACE
    hauteur_profil = _hauteur(lignes_profil, LARGEUR_UTILE - 20) + 16
    place = HAUTEUR - MARGE - hauteur_entete - hauteur_profil - hauteur_pied - MARGE - 4 * ESPACE

    # Plus longue explication d'abord, puis on raccourcit par paliers jusqu'à ce que tout tienne.
    plus_long = max((len(e or "") for _, _, e in resultats), default=0)
    limite = None
    cartes = []
    while True:
        cartes = [
            _blocs_carte(i, p, e, x, marche_par_code.get(p["code"]), url_academos, police_titre, limite)
            for i, (p, e, x) in enumerate(resultats, 1)
        ]
        total = sum(_hauteur(b, cadre) + 12 + 22 + ESPACE for b in cartes)  # 12 : marges, 22 : pastille
        if total <= place or limite is not None and limite <= 40:
            break
        limite = int((limite or plus_long) * 0.9)

    tampon = io.BytesIO()
    from reportlab.pdfgen import canvas
    page = canvas.Canvas(tampon, pagesize=letter, pageCompression=1 if compresser else 0)
    page.setTitle(TITRE_PAGE)
    page.setSubject(MENTION)

    # En-tête
    page.setFillColor(BLEU)
    page.rect(0, HAUTEUR - MARGE - hauteur_entete + 14, LARGEUR, hauteur_entete + MARGE - 14, stroke=0, fill=1)
    page.setFillColor(white)
    page.setFont(police_titre, 17)
    page.drawString(MARGE, HAUTEUR - MARGE - 16, TITRE_PAGE.replace(" ", " "))
    page.setFont(TEXTE, 9.5)
    page.drawString(MARGE, HAUTEUR - MARGE - 34, f"{_date_en_francais(date)}  |  {MENTION}")
    y = HAUTEUR - MARGE - hauteur_entete

    # Résumé du profil
    page.setFillColor(FOND_PROFIL)
    page.rect(MARGE, y - hauteur_profil, LARGEUR_UTILE, hauteur_profil, stroke=0, fill=1)
    y_texte = y - 8
    for ligne in lignes_profil:
        _, h = ligne.wrap(LARGEUR_UTILE - 20, 1000)
        ligne.drawOn(page, MARGE + 10, y_texte - h)
        y_texte -= h
    y -= hauteur_profil + ESPACE

    # Cartes
    for (profession, (texte_etiquette, classe), explication), blocs in zip(resultats, cartes):
        h_blocs = _hauteur(blocs, cadre)
        h_carte = h_blocs + 12 + 22
        page.setFillColor(white)
        page.setStrokeColor(FILET)
        page.rect(MARGE, y - h_carte, LARGEUR_UTILE, h_carte, stroke=1, fill=1)
        page.setFillColor(BLEU_VIF)
        page.rect(MARGE, y - h_carte, 3, h_carte, stroke=0, fill=1)
        # Pastille de l'étiquette
        police_p, taille_p = TEXTE_GRAS, 8
        largeur_p = pdfmetrics.stringWidth(_texte_brut(texte_etiquette), police_p, taille_p) + 16
        page.setFillColor(COULEURS_ETIQUETTES.get(classe, white))
        page.setStrokeColor(BLEU_VIF if classe == "proche" else COULEURS_ETIQUETTES.get(classe, white))
        page.roundRect(MARGE + 12, y - 6 - 14, largeur_p, 14, 7, stroke=1, fill=1)
        page.setFillColor(BLEU)
        page.setFont(police_p, taille_p)
        page.drawString(MARGE + 20, y - 6 - 10, _texte_brut(texte_etiquette))
        # Textes
        y_bloc = y - 6 - 14 - 4
        for bloc in blocs:
            _, h = bloc.wrap(cadre, 1000)
            bloc.drawOn(page, MARGE + 12, y_bloc - h)
            y_bloc -= h
        y -= h_carte + ESPACE

    # Pied de page
    y -= 2
    for bloc in pied:
        _, h = bloc.wrap(LARGEUR_UTILE, 1000)
        bloc.drawOn(page, MARGE, y - h)
        y -= h + ESPACE
    page.showPage()
    page.save()
    return tampon.getvalue()


def _texte_brut(texte):
    """Texte sans balises, pour dessiner directement sur la page (caractères hors police retirés)."""
    return "".join(c for c in str(texte or "") if _dans_winansi(c)).replace(" ", " ")


MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre"]


def _date_en_francais(date):
    jour = "1er" if date.day == 1 else str(date.day)
    return f"{jour} {MOIS[date.month - 1]} {date.year}"
