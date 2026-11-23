"""Crée data_prototype/professions.csv à partir des fichiers officiels SIPeC 2022.

Les deux fichiers du dossier Data sont seulement LUS, jamais modifiés.

Pour lancer le script (depuis le dossier du projet) :
    python scripts/creer_professions.py

Contenu du fichier créé (une ligne par profession) :
    code         : code de profil SIPeC (tiré du fichier officiel)
    titre        : titre au singulier (voir la remarque plus bas)
    domaine      : notre classement (voir la remarque plus bas)
    enonce       : énoncé principal officiel, tel quel (seuls les espaces
                   en trop au début et à la fin sont retirés)
    appellations : appellations officielles de type « Exemple » et
                   « Inclusion », séparées par « ; »
"""

import csv
from pathlib import Path

DOSSIER_PROJET = Path(__file__).resolve().parent.parent
FICHIER_ENONCES = DOSSIER_PROJET / "Data" / "enonce-principal_sipec_2022_v1.0.csv"
FICHIER_APPELLATIONS = DOSSIER_PROJET / "Data" / "exemples-dappellation-demploi_sipec_2022_v1.0.csv"
FICHIER_SORTIE = DOSSIER_PROJET / "data_prototype" / "professions.csv"

TYPES_APPELLATIONS_GARDES = {"Exemple", "Inclusion"}

# ---------------------------------------------------------------------------
# IMPORTANT : le TITRE et le DOMAINE ci-dessous sont NOTRE travail, pas des
# données officielles.
# - Le titre a été tiré du début de l'énoncé officiel (« Les comptables ... »),
#   mis au singulier, puis raccourci à 60 caractères au plus.
# - Le domaine est notre propre classement pour ce prototype de cours.
#   Le gouvernement du Canada ne classe pas les professions de cette façon.
# Les codes, les énoncés et les appellations viennent, eux, des fichiers
# officiels.
#
# Exclusion volontaire : 10029.00 (son énoncé est identique à celui de
# 10030.00 dans le fichier officiel ; nous gardons seulement 10030.00).
# ---------------------------------------------------------------------------
PROFESSIONS = {
    # Finance
    "10010.00": ("Directeur financier", "Finance"),
    "10020.01": ("Directeur des assurances", "Finance"),
    "10020.04": ("Directeur des ventes de valeurs mobilières", "Finance"),
    "10021.01": ("Directeur de banques et d'autres services de placements", "Finance"),
    "10021.02": ("Directeur du crédit", "Finance"),
    "11101.01": ("Analyste financier", "Finance"),
    "11101.02": ("Analyste en placements", "Finance"),
    "11102.00": ("Conseiller financier", "Finance"),
    "11103.01": ("Agent en valeurs et agent en placements", "Finance"),
    "11103.02": ("Négociateur en valeurs", "Finance"),
    "11109.03": ("Preneur ferme", "Finance"),
    "11109.04": ("Agent de fiducie", "Finance"),
    "11109.05": ("Courtier en hypothèques", "Finance"),
    "12203.02": ("Expert en évaluation d'entreprise", "Finance"),
    "21210.03": ("Actuaire", "Finance"),
    "63102.00": ("Représentant des ventes financières", "Finance"),
    # Comptabilité
    "11100.01": ("Vérificateur", "Comptabilité"),
    "11100.02": ("Comptable", "Comptabilité"),
    "11109.01": ("Inspecteur et vérificateur financier", "Comptabilité"),
    "11109.02": ("Investigateur financier", "Comptabilité"),
    "12011.00": ("Superviseur de commis de finance et d'assurance", "Comptabilité"),
    "12104.01": ("Agent de taxes d'accise", "Comptabilité"),
    "12200.00": ("Technicien en comptabilité et teneur de livres", "Comptabilité"),
    # Marketing et ventes
    "10022.01": ("Directeur de la publicité", "Marketing et ventes"),
    "10022.02": ("Directeur du marketing", "Marketing et ventes"),
    "11202.00": ("Professionnel en publicité, marketing et relations publiques", "Marketing et ventes"),
    "41402.00": ("Agent de développement économique et analyste en marketing", "Marketing et ventes"),
    "51111.03": ("Concepteur-rédacteur publicitaire", "Marketing et ventes"),
    "60010.00": ("Directeur des ventes corporatives", "Marketing et ventes"),
    "62010.00": ("Superviseur des ventes de commerce de détail", "Marketing et ventes"),
    "62023.02": ("Superviseur du service à la clientèle (sauf finance)", "Marketing et ventes"),
    "62100.00": ("Spécialiste des ventes techniques de commerce de gros", "Marketing et ventes"),
    "63100.00": ("Agent et courtier d'assurance", "Marketing et ventes"),
    "63101.00": ("Agent et vendeur en immobilier", "Marketing et ventes"),
    "64101.00": ("Représentant des ventes de commerce de gros (non-technique)", "Marketing et ventes"),
    # Ressources humaines
    "10011.00": ("Directeur des ressources humaines", "Ressources humaines"),
    "11200.00": ("Professionnel en ressources humaines", "Ressources humaines"),
    "12101.00": ("Agent des ressources humaines et de recrutement", "Ressources humaines"),
    "13102.00": ("Administrateur de la paye", "Ressources humaines"),
    "41321.00": ("Conseiller en développement de carrière et en orientation", "Ressources humaines"),
    # Gestion et management
    "00011.00": ("Cadre supérieur de l'administration publique", "Gestion et management"),
    "00012.00": ("Cadre supérieur, services financiers et aux entreprises", "Gestion et management"),
    "11201.00": ("Professionnel des services-conseils en gestion", "Gestion et management"),
    "12010.00": ("Superviseur du personnel de soutien administratif", "Gestion et management"),
    "12100.00": ("Adjoint de direction", "Gestion et management"),
    "13100.00": ("Agent d'administration", "Gestion et management"),
    "13101.00": ("Agent de gestion immobilière", "Gestion et management"),
    "40010.00": ("Gestionnaire public en programmes sociaux et de santé", "Gestion et management"),
    "40011.00": ("Gestionnaire public en politiques économiques", "Gestion et management"),
    "41407.00": ("Agent de programmes propres au gouvernement", "Gestion et management"),
    "70012.01": ("Directeur de l'exploitation d'immeubles", "Gestion et management"),
    # Opérations et logistique
    "00015.00": ("Cadre supérieur, construction, transport et production", "Opérations et logistique"),
    "10012.00": ("Directeur des achats", "Opérations et logistique"),
    "12013.00": ("Superviseur, coordination de la chaîne d'approvisionnement", "Opérations et logistique"),
    "12102.00": ("Agent en approvisionnement et aux achats", "Opérations et logistique"),
    "13201.01": ("Coordonnateur de la logistique de la production", "Opérations et logistique"),
    "13201.02": ("Coordonnateur de la logistique du transport", "Opérations et logistique"),
    "62101.00": ("Acheteur des commerces de détail et de gros", "Opérations et logistique"),
    "70020.01": ("Directeur des opérations du transport", "Opérations et logistique"),
    "70020.02": ("Directeur du mouvement du fret", "Opérations et logistique"),
    "70021.00": ("Directeur des services postaux et de messageries", "Opérations et logistique"),
    "90010.00": ("Directeur de la fabrication", "Opérations et logistique"),
    # Technologies de l'information
    "10022.04": ("Directeur des affaires électroniques", "Technologies de l'information"),
    "10030.00": ("Directeur d'entreprises de télécommunications", "Technologies de l'information"),
    "20012.00": ("Gestionnaire de systèmes informatiques", "Technologies de l'information"),
    "21210.02": ("Statisticien", "Technologies de l'information"),
    "21211.00": ("Scientifique des données", "Technologies de l'information"),
    "21220.00": ("Spécialiste de la cybersécurité", "Technologies de l'information"),
    "21221.00": ("Spécialiste des systèmes commerciaux", "Technologies de l'information"),
    "21222.00": ("Spécialiste en informatique", "Technologies de l'information"),
    "21223.01": ("Analyste de bases de données", "Technologies de l'information"),
    "21223.02": ("Administrateur de données", "Technologies de l'information"),
    "21230.00": ("Développeur et programmeur de systèmes informatiques", "Technologies de l'information"),
    "21232.00": ("Développeur et programmeur de logiciels", "Technologies de l'information"),
    "21233.00": ("Concepteur de sites Web", "Technologies de l'information"),
    "21234.00": ("Développeur et programmeur Web", "Technologies de l'information"),
    "22221.00": ("Agent de soutien aux utilisateurs", "Technologies de l'information"),
    # Affaires internationales
    "13200.01": ("Courtier en douanes", "Affaires internationales"),
    "13200.02": ("Courtier maritime", "Affaires internationales"),
    "41401.00": ("Économiste et analyste des politiques économiques", "Affaires internationales"),
    "41403.04": ("Consultant en immigration et en citoyenneté", "Affaires internationales"),
    "41403.05": ("Agent de projets d'aide et de développement internationaux", "Affaires internationales"),
    # Entrepreneuriat
    "00014.00": ("Cadre supérieur, commerce et services à la clientèle", "Entrepreneuriat"),
    "41400.03": ("Agent de brevets", "Entrepreneuriat"),
    "41400.05": ("Agent de transfert de technologie", "Entrepreneuriat"),
    "60020.00": ("Directeur du commerce de détail et de gros", "Entrepreneuriat"),
    "60030.00": ("Directeur de la restauration et des services alimentaires", "Entrepreneuriat"),
    "60031.00": ("Directeur de services d'hébergement", "Entrepreneuriat"),
    # Culture
    "50010.00": ("Directeur de bibliothèque, d'archives ou de musée", "Culture"),
    "50011.00": ("Directeur d'édition, de cinéma ou d'arts de la scène", "Culture"),
    "51101.02": ("Conservateur de musées", "Culture"),
    "51120.01": ("Producteur de films, télévision, radio et jeux vidéo", "Culture"),
    # Éducation
    "40020.01": ("Administrateur de faculté", "Éducation"),
    "41200.00": ("Professeur et chargé de cours au niveau universitaire", "Éducation"),
    "41210.00": ("Enseignant au collégial ou en formation professionnelle", "Éducation"),
    # Santé et services sociaux
    "00013.00": ("Cadre supérieur, santé, enseignement et services sociaux", "Santé et services sociaux"),
    "30010.00": ("Directeur des soins de santé", "Santé et services sociaux"),
    "40030.00": ("Directeur des services sociaux et communautaires", "Santé et services sociaux"),
    "41404.00": ("Recherchiste et conseiller en politiques de la santé", "Santé et services sociaux"),
    "41403.07": ("Planificateur de services sociaux", "Santé et services sociaux"),
    # Sports et loisirs (domaine ajouté après le test raté d'un profil sportif ; voir notes_prototype.md)
    "50012.00": ("Directeur de programmes de sports et de loisirs", "Sports et loisirs"),
    "41406.01": ("Expert-conseil en programmes sportifs et de loisirs", "Sports et loisirs"),
    "41406.03": ("Superviseur de programmes de sports et de loisirs", "Sports et loisirs"),
    # Environnement
    "21120.00": ("Professionnel en santé et sécurité environnementale", "Environnement"),
    "21202.00": ("Urbaniste et planificateur de l'utilisation des sols", "Environnement"),
    "90011.04": ("Directeur de services de lutte contre la pollution de l'eau", "Environnement"),
    "90011.05": ("Directeur de systèmes de gestion des déchets", "Environnement"),
    # Communications
    "10022.03": ("Directeur des relations publiques", "Communications"),
    "12103.00": ("Planificateur de congrès et d'événements", "Communications"),
    "51110.00": ("Réviseur, rédacteur-réviseur ou chef des nouvelles", "Communications"),
    "51111.02": ("Rédacteur (non technique)", "Communications"),
    "51112.00": ("Rédacteur technique", "Communications"),
    "51113.00": ("Journaliste", "Communications"),
    "51114.01": ("Traducteur et traducteur-réviseur", "Communications"),
    "51114.03": ("Interprète", "Communications"),
    # Design
    "52120.01": ("Designer graphique", "Design"),
    "52121.00": ("Designer d'intérieur et décorateur d'intérieur", "Design"),
    "53123.03": ("Concepteur d'expositions", "Design"),
}

CODES_EXCLUS = {"10029.00"}


def lire_enonces():
    """Renvoie un dictionnaire {code: énoncé} lu dans le fichier officiel."""
    enonces = {}
    with open(FICHIER_ENONCES, encoding="utf-8-sig", newline="") as fichier:
        for ligne in csv.DictReader(fichier):
            enonces[ligne["Code de profil professionnel SIPeC"].strip()] = ligne["Énoncé principal"].strip()
    return enonces


def lire_appellations():
    """Renvoie un dictionnaire {code: [appellations]} (types Exemple et Inclusion seulement)."""
    appellations = {}
    with open(FICHIER_APPELLATIONS, encoding="utf-8-sig", newline="") as fichier:
        for ligne in csv.DictReader(fichier):
            if ligne["Type d'appellation d'emploi"].strip() not in TYPES_APPELLATIONS_GARDES:
                continue
            code = ligne["Code de profil SIPeC"].strip()
            appellation = ligne["Appellation d'emploi"].strip()
            liste = appellations.setdefault(code, [])
            if appellation and appellation not in liste:  # évite les répétitions
                liste.append(appellation)
    return appellations


def verifier_liste(enonces):
    """Arrête le script avec un message clair si la liste contient une erreur."""
    erreurs = []
    for code, (titre, _domaine) in PROFESSIONS.items():
        if code not in enonces:
            erreurs.append(f"{code} n'existe pas dans le fichier des énoncés")
        if len(titre) > 60:
            erreurs.append(f"{code} a un titre de plus de 60 caractères")
    for code in CODES_EXCLUS & PROFESSIONS.keys():
        erreurs.append(f"{code} est exclu mais présent dans la liste")
    if erreurs:
        raise SystemExit("Erreurs dans la liste :\n- " + "\n- ".join(erreurs))
    # Note : un dictionnaire Python ne peut pas contenir deux fois le même code,
    # donc il n'y a pas de doublon possible dans PROFESSIONS.


def main():
    enonces = lire_enonces()
    appellations = lire_appellations()
    verifier_liste(enonces)

    FICHIER_SORTIE.parent.mkdir(exist_ok=True)
    with open(FICHIER_SORTIE, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerow(["code", "titre", "domaine", "enonce", "appellations"])
        for code, (titre, domaine) in PROFESSIONS.items():
            ecrivain.writerow([code, titre, domaine, enonces[code], "; ".join(appellations.get(code, []))])

    print(f"{len(PROFESSIONS)} professions écrites dans {FICHIER_SORTIE.relative_to(DOSSIER_PROJET)}")


if __name__ == "__main__":
    main()
