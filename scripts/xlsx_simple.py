"""Écriture et lecture d'un fichier .xlsx simple, avec la bibliothèque standard seulement (lot 8e).

openpyxl n'est pas installé dans le projet, et l'installer demanderait une connexion externe.
Ce module écrit des onglets de texte (ligne d'en-tête en gras, retour à la ligne, largeurs de
colonnes, liste déroulante) et relit les valeurs, y compris d'un fichier enregistré par Excel
(textes partagés) ou par Numbers.
"""

import re
import zipfile
from xml.etree import ElementTree
from xml.sax.saxutils import escape

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "rel": "http://schemas.openxmlformats.org/package/2006/relationships"}


def lettre(colonne):
    """1 -> A, 27 -> AA."""
    texte = ""
    while colonne:
        colonne, reste = divmod(colonne - 1, 26)
        texte = chr(65 + reste) + texte
    return texte


def numero_colonne(reference):
    n = 0
    for c in re.match(r"[A-Z]+", reference).group(0):
        n = n * 26 + ord(c) - 64
    return n


def _attr(texte):
    return escape(texte, {'"': "&quot;"})


def _cellule(ligne, colonne, valeur, style):
    texte = escape(str(valeur)).replace("\n", "&#10;")
    return (f'<c r="{lettre(colonne)}{ligne}" t="inlineStr" s="{style}">'
            f'<is><t xml:space="preserve">{texte}</t></is></c>')


def _feuille(onglet):
    lignes = onglet["lignes"]
    largeurs = onglet.get("largeurs") or []
    cols = "".join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, w in enumerate(largeurs, 1))
    donnees = []
    for i, ligne in enumerate(lignes, start=1):
        style = 2 if (i == 1 and onglet.get("entete", True)) else 1
        cellules = "".join(_cellule(i, j, v, style) for j, v in enumerate(ligne, start=1) if v not in (None, ""))
        donnees.append(f'<row r="{i}">{cellules}</row>')
    gel = ('<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" '
           'state="frozen"/></sheetView></sheetViews>') if onglet.get("figer_entete") else ""
    validations = ""
    if onglet.get("listes"):
        elements = "".join(
            f'<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="{zone}">'
            f'<formula1>{_attr(chr(34) + ",".join(choix) + chr(34))}</formula1></dataValidation>'
            for zone, choix in onglet["listes"])
        validations = f'<dataValidations count="{len(onglet["listes"])}">{elements}</dataValidations>'
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<worksheet xmlns="{NS["m"]}" xmlns:r="{NS["r"]}">{gel}'
            f'{f"<cols>{cols}</cols>" if cols else ""}<sheetData>{"".join(donnees)}</sheetData>{validations}'
            '</worksheet>')


STYLES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    f'<styleSheet xmlns="{NS["m"]}">'
    '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font>'
    '<font><b/><sz val="11"/><name val="Calibri"/></font></fonts>'
    '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>'
    '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
    '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
    '<cellXfs count="3"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
    '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1">'
    '<alignment wrapText="1" vertical="top"/></xf>'
    '<xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1" applyAlignment="1">'
    '<alignment wrapText="1" vertical="top"/></xf></cellXfs>'
    '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
    '</styleSheet>')


def ecrire(chemin, onglets):
    """onglets : liste de {"nom", "lignes", "largeurs", "listes": [(zone, choix)], "figer_entete"}."""
    feuilles = "".join(f'<sheet name="{_attr(o["nom"])}" sheetId="{i}" r:id="rId{i}"/>'
                       for i, o in enumerate(onglets, 1))
    liens = "".join(f'<Relationship Id="rId{i}" Type="{NS["r"]}/worksheet" Target="worksheets/sheet{i}.xml"/>'
                    for i in range(1, len(onglets) + 1))
    liens += f'<Relationship Id="rId{len(onglets) + 1}" Type="{NS["r"]}/styles" Target="styles.xml"/>'
    types = "".join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/'
                    'vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                    for i in range(1, len(onglets) + 1))
    with zipfile.ZipFile(chemin, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="xml" ContentType="application/xml"/>'
                   '<Override PartName="/xl/workbook.xml" ContentType="application/'
                   'vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                   '<Override PartName="/xl/styles.xml" ContentType="application/'
                   f'vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>{types}</Types>')
        z.writestr("_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   f'<Relationships xmlns="{NS["rel"]}"><Relationship Id="rId1" '
                   f'Type="{NS["r"]}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        z.writestr("xl/workbook.xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   f'<workbook xmlns="{NS["m"]}" xmlns:r="{NS["r"]}"><sheets>{feuilles}</sheets></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels",
                   f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="{NS["rel"]}">'
                   f'{liens}</Relationships>')
        z.writestr("xl/styles.xml", STYLES)
        for i, onglet in enumerate(onglets, 1):
            z.writestr(f"xl/worksheets/sheet{i}.xml", _feuille(onglet))


def _texte(element):
    return "".join(t.text or "" for t in element.iter(f"{{{NS['m']}}}t"))


def lire(chemin, nom_onglet):
    """Les lignes de l'onglet nommé, en listes de textes (cellules vides : "")."""
    with zipfile.ZipFile(chemin) as z:
        classeur = ElementTree.fromstring(z.read("xl/workbook.xml"))
        liens = ElementTree.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        cibles = {l.get("Id"): l.get("Target") for l in liens}
        cible = None
        for feuille in classeur.iter(f"{{{NS['m']}}}sheet"):
            if feuille.get("name") == nom_onglet:
                cible = cibles[feuille.get(f"{{{NS['r']}}}id")]
        if cible is None:
            raise KeyError(f"Onglet « {nom_onglet} » introuvable.")
        cible = cible.lstrip("/")
        cible = cible if cible.startswith("xl/") else "xl/" + cible
        partages = []
        if "xl/sharedStrings.xml" in z.namelist():
            racine = ElementTree.fromstring(z.read("xl/sharedStrings.xml"))
            partages = [_texte(si) for si in racine.findall("m:si", NS)]
        feuille = ElementTree.fromstring(z.read(cible))
    lignes = []
    for ligne in feuille.iter(f"{{{NS['m']}}}row"):
        valeurs = {}
        for c in ligne.findall("m:c", NS):
            type_ = c.get("t")
            v = c.find("m:v", NS)
            if type_ == "s" and v is not None:
                valeur = partages[int(v.text)]
            elif type_ == "inlineStr":
                valeur = _texte(c)
            else:
                valeur = v.text if v is not None and v.text is not None else ""
            valeurs[numero_colonne(c.get("r"))] = valeur
        rang = int(ligne.get("r", len(lignes) + 1))
        while len(lignes) < rang - 1:
            lignes.append([])
        lignes.append([valeurs.get(i, "") for i in range(1, max(valeurs, default=0) + 1)])
    return lignes
