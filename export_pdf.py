"""Export PDF d'une page des résultats (lot 9, mise en page HEC au lot 9b).

Reprend seulement ce qui est déjà affiché à l'écran : aucun appel au modèle, aucune recherche, aucun
fichier écrit sur le disque (le PDF est produit en mémoire, en octets). Bibliothèque : reportlab.

Polices : Arvo Bold (titres, libre, dans assets_libres/fonts) et Helvetica (texte). Urbanist et Outfit
ne sont pas utilisées : Urbanist n'est pas disponible sur l'ordinateur et le fichier libre d'Outfit est une
police variable dont reportlab ne lit que la graisse « Thin ».

Palette HEC seulement (7 couleurs, plus le blanc). Le logo blanc vient de assets/ (hors de Git) ; s'il
est absent, le bandeau affiche « HEC Montréal » en texte blanc.
"""

import datetime
import html
import io
from pathlib import Path

from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph

import interface

POLICE_TITRE = "Arvo-Bold"
FICHIER_TITRE = Path(__file__).resolve().parent / "assets_libres" / "fonts" / "arvo" / "Arvo-Bold.ttf"
TEXTE, TEXTE_GRAS = "Helvetica", "Helvetica-Bold"
LOGO = interface.LOGO_BLANC  # logo horizontal blanc de HEC Montréal (hors de Git)

# Palette HEC (les seules couleurs du PDF, avec le blanc).
BLEU = HexColor("#002855")       # bleu HEC : bandeau, titres, texte
BLEU_VIF = HexColor("#0072CE")   # numéros, étiquette « Proche », liens
ROSE = HexColor("#EB6FBD")       # ligne signature (court bloc)
VERT = HexColor("#26D07C")       # ligne signature (long segment), étiquette « Dans ta spécialisation »
JAUNE = HexColor("#F3D03E")      # étiquette « Piste moins évidente »
GRIS_CLAIR = HexColor("#D9D9D6")  # filets
# Le gris #888B8D de la maquette n'est pas utilisé pour du texte : sur blanc son contraste est de 3,4 (règle du
# projet : 4,5 au moins). Les petits textes sont en bleu HEC (contraste 14,6) ou bleu vif (4,9).
PALE = Color(*(0.42 * a + 0.58 * b for a, b in zip(GRIS_CLAIR.rgb(), (1, 1, 1))))  # le gris clair très dilué dans le blanc
# Étiquettes : (fond, texte).
COULEURS_ETIQUETTES = {"proche": (BLEU_VIF, white), "specialisation": (VERT, BLEU), "piste": (JAUNE, BLEU)}

TITRE_PAGE = "orIAntation : tes pistes de carrière"
MENTION = "Projet de cours, non officiel"
AVERTISSEMENT = "Ces pistes sont des suggestions à explorer, pas une décision. Parles-en avec le service de carrière."

LARGEUR, HAUTEUR = letter
MARGE = 36
LARGEUR_UTILE = LARGEUR - 2 * MARGE
ESPACE = 5  # espace entre deux cartes
HAUTEUR_BANDEAU = 86
LARGEUR_LOGO = 1.6 * 72  # largeur visible du logo : environ 1,6 po
EPAISSEUR_LIGNE = 5  # ligne signature de HEC
DECALAGE_TEXTE = 46  # largeur de la colonne du grand numéro, dans une carte
MAX_INTERETS = 3
MAX_CARACTERES_INTERET = 70


def nom_fichier(date):
    """orIAntation_resultats_AAAA-MM-JJ.pdf"""
    return f"orIAntation_resultats_{date.isoformat()}.pdf"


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


def _style(nom, police=TEXTE, taille=9, interligne=None, couleur=BLEU, **autres):
    return ParagraphStyle(nom, fontName=police, fontSize=taille, leading=interligne or taille * 1.28,
                          textColor=couleur, **autres)


def _paragraphe(texte_xml, style):
    return Paragraph(texte_xml, style)


class Carte:
    """Les éléments d'une carte : numéro, titre, étiquette, explication, paires de marché, lien Académos."""

    def __init__(self, position, profession, etiquette, explication, marche, url_academos, police_titre, limite):
        self.position = position
        self.police_titre = police_titre
        self.etiquette = _texte_brut(etiquette[0])
        self.classe = etiquette[1]
        self.largeur_pastille = pdfmetrics.stringWidth(self.etiquette, TEXTE_GRAS, 8) + 18
        self.largeur_texte = LARGEUR_UTILE - DECALAGE_TEXTE - 12
        self.titre = _paragraphe(_propre(profession["titre"]), _style("t", police_titre, 11.5, 14, BLEU))
        self.explication = None
        if explication:
            texte = raccourcir(interface.guillemets_francais(explication), limite)
            self.explication = _paragraphe(f"<b>Pourquoi :</b> {_propre(texte)}", _style("p", TEXTE, 9, 11.5))
        self.paires = interface.paires_marche(marche)
        self.lien = _paragraphe(
            f'Académos : cherche « {_propre(profession["titre"])} » sur '
            f'<a href="{html.escape(url_academos)}" color="#0072CE"><u>{_propre(url_academos.split("//")[-1])}</u></a>',
            _style("a", TEXTE, 8.5, 11, BLEU))
        # Hauteurs
        self.hauteur_titre = self.titre.wrap(self.largeur_texte - self.largeur_pastille - 12, 1000)[1]
        self.hauteur_rangee = max(self.hauteur_titre, 14)
        self.hauteur_explication = self.explication.wrap(self.largeur_texte, 1000)[1] if self.explication else 0
        self.hauteur_marche = 22 if self.paires else 0
        self.hauteur_lien = self.lien.wrap(self.largeur_texte, 1000)[1]
        self.hauteur = (8 + self.hauteur_rangee + (4 + self.hauteur_explication if self.explication else 0)
                        + (5 + self.hauteur_marche if self.paires else 0) + 4 + self.hauteur_lien + 7)


def _blocs_carte(position, profession, etiquette, explication, marche, url_academos, police_titre, limite):
    """Une carte (voir Carte). limite : nombre maximal de caractères de l'explication (None = tout)."""
    return Carte(position, profession, etiquette, explication, marche, url_academos, police_titre, limite)


def _hauteur(blocs, largeur):
    return sum(b.wrap(largeur, 10000)[1] for b in blocs)


def _dessiner_logo(page, x, y_haut, logo):
    """Dessine le logo blanc (largeur visible d'environ 1,6 po, sans déformation). Renvoie le bas du logo
    visible (coordonnée y), ou None si le logo est absent ou illisible : l'appelant écrit alors « HEC Montréal »."""
    try:
        from reportlab.lib.utils import ImageReader
        from PIL import Image
        if not logo or not Path(logo).is_file():
            return None
        image = Image.open(logo)
        cadre = image.convert("RGBA").split()[-1].getbbox()  # partie visible (le fichier a une marge transparente)
        largeur_px, hauteur_px = image.size
        if not cadre:
            return None
        echelle = LARGEUR_LOGO / (cadre[2] - cadre[0])
        hauteur_image = hauteur_px * echelle
        page.drawImage(ImageReader(image), x - cadre[0] * echelle, y_haut + cadre[1] * echelle - hauteur_image,
                       width=largeur_px * echelle, height=hauteur_image, mask="auto")
        return y_haut - (cadre[3] - cadre[1]) * echelle
    except Exception:  # noqa: BLE001 - fichier absent, illisible ou bibliothèque d'images manquante
        return None


def _dessiner_bandeau(page, police_titre, date, logo):
    """Bandeau bleu HEC pleine largeur : logo (ou texte), mention, titre, ligne signature, date."""
    haut = HAUTEUR
    page.setFillColor(BLEU)
    page.rect(0, haut - HAUTEUR_BANDEAU, LARGEUR, HAUTEUR_BANDEAU, stroke=0, fill=1)
    page.setFillColor(white)
    # Colonne de gauche : logo, puis mention
    bas_logo = _dessiner_logo(page, MARGE, haut - 22, logo)
    if bas_logo is None:
        page.setFont(police_titre, 15)
        page.drawString(MARGE, haut - 36, "HEC Montréal")
        bas_logo = haut - 40
    page.setFont(TEXTE_GRAS, 9.5)
    page.drawString(MARGE, bas_logo - 22, MENTION)
    # Colonne de droite : titre, ligne signature (rose court, vert long), date
    x = MARGE + LARGEUR_LOGO + 34
    page.setFont(police_titre, 17)
    page.drawString(x, haut - 38, TITRE_PAGE.replace(" ", " "))
    y_ligne = haut - 52
    page.setFillColor(ROSE)
    page.rect(x, y_ligne, 34, EPAISSEUR_LIGNE, stroke=0, fill=1)
    page.setFillColor(VERT)
    page.rect(x + 34, y_ligne, LARGEUR - MARGE - x - 34, EPAISSEUR_LIGNE, stroke=0, fill=1)
    page.setFillColor(white)
    page.setFont(TEXTE, 9.5)
    page.drawString(x, haut - 70, _date_en_francais(date))


def _dessiner_marche(page, x, y_haut, largeur, paires):
    """Un petit bloc par donnée : libellé en petites capitales, valeur en gras. Une donnée absente : un seul bloc."""
    colonne = largeur / 2
    for i, (libelle, valeur) in enumerate(paires):
        bx = x + i * colonne
        if i:
            page.setStrokeColor(GRIS_CLAIR)
            page.setLineWidth(0.75)
            page.line(bx - 8, y_haut, bx - 8, y_haut - 20)
        page.saveState()  # l'espacement des lettres ne doit pas déborder sur le reste de la page
        texte = page.beginText(bx, y_haut - 6)
        texte.setFont(TEXTE_GRAS, 7)
        texte.setCharSpace(0.5)
        texte.setFillColor(BLEU_VIF)
        texte.textOut(_texte_brut(libelle).upper())
        page.drawText(texte)
        page.restoreState()
        page.setFillColor(BLEU)
        page.setFont(TEXTE_GRAS, 10)
        page.drawString(bx, y_haut - 18, _texte_brut(valeur))


def _dessiner_carte(page, carte, y):
    x0 = MARGE
    h = carte.hauteur
    page.setFillColor(white)
    page.setStrokeColor(GRIS_CLAIR)
    page.setLineWidth(0.75)
    page.rect(x0, y - h, LARGEUR_UTILE, h, stroke=1, fill=1)
    # Grand numéro
    page.setFillColor(BLEU_VIF)
    page.setFont(carte.police_titre, 26)
    page.drawString(x0 + 14, y - 8 - 22, str(carte.position))
    x = x0 + DECALAGE_TEXTE
    # Pastille de l'étiquette, en haut à droite
    fond, texte = COULEURS_ETIQUETTES.get(carte.classe, (BLEU_VIF, white))
    page.setFillColor(fond)
    page.roundRect(x0 + LARGEUR_UTILE - 10 - carte.largeur_pastille, y - 8 - 14, carte.largeur_pastille, 14, 7, stroke=0, fill=1)
    page.setFillColor(texte)
    page.setFont(TEXTE_GRAS, 8)
    page.drawString(x0 + LARGEUR_UTILE - 10 - carte.largeur_pastille + 9, y - 8 - 10, carte.etiquette)
    # Titre, explication, données de marché, lien
    y_bloc = y - 8
    carte.titre.drawOn(page, x, y_bloc - carte.hauteur_titre)
    y_bloc -= carte.hauteur_rangee
    if carte.explication:
        y_bloc -= 4
        carte.explication.drawOn(page, x, y_bloc - carte.hauteur_explication)
        y_bloc -= carte.hauteur_explication
    if carte.paires:
        y_bloc -= 5
        _dessiner_marche(page, x, y_bloc, carte.largeur_texte, carte.paires)
        y_bloc -= carte.hauteur_marche
    y_bloc -= 4
    carte.lien.drawOn(page, x, y_bloc - carte.hauteur_lien)


def produire_pdf(resultats, annee, specialisation, pistes, marche_par_code, note_marche,
                 url_academos, url_carriere, competences=(), date=None, compresser=True, logo=LOGO):
    """Retourne le PDF (octets) d'une seule page.

    resultats : la liste affichée à l'écran, (profession, (texte_etiquette, classe), explication ou None).
    pistes : les pistes du découpage déjà affichées (dictionnaires avec « texte »).
    marche_par_code : lignes de marche.csv par code (une piste sans ligne n'affiche pas de chiffres).
    compresser=False sert aux tests (texte lisible dans le fichier). logo : chemin du logo blanc (None ou
    absent : le bandeau affiche « HEC Montréal » en texte).
    Si le contenu dépasse la page, seules les explications sont raccourcies (jamais les chiffres ni les sources).
    """
    date = date or datetime.date.today()
    police_titre = _police_titre()

    # Blocs fixes : résumé, pied de page.
    style_profil = _style("pr", TEXTE, 9.5, 12.5, BLEU)
    lignes_profil = [_paragraphe(_propre(ligne), style_profil) for ligne in resume_profil(annee, specialisation, pistes, competences)]
    lien_carriere = _paragraphe(
        "Pour aller plus loin : "
        f'<a href="{html.escape(url_carriere)}" color="#0072CE"><u>Service de gestion de carrière de HEC Montréal</u></a>',
        _style("c", TEXTE, 9, 11.5, BLEU))
    sources = _paragraphe(_propre(note_marche), _style("s", TEXTE, 7, 8.6, BLEU))
    avertissement = _paragraphe(_propre(AVERTISSEMENT), _style("av", TEXTE_GRAS, 9, 11.5, BLEU))
    pied = [lien_carriere, avertissement, sources]
    hauteur_pied = 8 + _hauteur(pied, LARGEUR_UTILE) + 2 * 4
    hauteur_profil = _hauteur(lignes_profil, LARGEUR_UTILE - 24) + 14
    place = HAUTEUR - HAUTEUR_BANDEAU - 12 - hauteur_profil - 8 - hauteur_pied - 20

    # Plus longue explication d'abord, puis on raccourcit par paliers jusqu'à ce que tout tienne.
    plus_long = max((len(e or "") for _, _, e in resultats), default=0)
    limite = None
    while True:
        cartes = [
            _blocs_carte(i, p, e, x, marche_par_code.get(p["code"]), url_academos, police_titre, limite)
            for i, (p, e, x) in enumerate(resultats, 1)
        ]
        total = sum(c.hauteur + ESPACE for c in cartes)
        if total <= place or limite is not None and limite <= 40:
            break
        limite = int((limite or plus_long) * 0.9)

    tampon = io.BytesIO()
    from reportlab.pdfgen import canvas
    page = canvas.Canvas(tampon, pagesize=letter, pageCompression=1 if compresser else 0)
    page.setTitle(TITRE_PAGE)
    page.setSubject(MENTION)

    _dessiner_bandeau(page, police_titre, date, logo)
    y = HAUTEUR - HAUTEUR_BANDEAU - 12

    # Résumé du profil : panneau pâle, filet bleu vif à gauche
    page.setFillColor(PALE)
    page.rect(MARGE, y - hauteur_profil, LARGEUR_UTILE, hauteur_profil, stroke=0, fill=1)
    page.setFillColor(BLEU_VIF)
    page.rect(MARGE, y - hauteur_profil, 3, hauteur_profil, stroke=0, fill=1)
    y_texte = y - 7
    for ligne in lignes_profil:
        _, h = ligne.wrap(LARGEUR_UTILE - 24, 1000)
        ligne.drawOn(page, MARGE + 14, y_texte - h)
        y_texte -= h
    y -= hauteur_profil + 8

    for carte in cartes:
        _dessiner_carte(page, carte, y)
        y -= carte.hauteur + ESPACE

    # Pied de page : filet, lien, avertissement, sources
    y -= 3
    page.setStrokeColor(GRIS_CLAIR)
    page.setLineWidth(1)
    page.line(MARGE, y, MARGE + LARGEUR_UTILE, y)
    y -= 8
    for bloc in pied:
        _, h = bloc.wrap(LARGEUR_UTILE, 1000)
        bloc.drawOn(page, MARGE, y - h)
        y -= h + 4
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
