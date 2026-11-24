# Diagnostic de la base de professions

> Généré par `profils_dev/diagnostic_base.py`, sans appel réseau. Les fichiers de `Data/` sont lus seulement.

## 1. Professions les plus « centrales »

Similarité cosinus moyenne avec les 117 autres professions. Plus elle est haute, plus la profession ressemble à tout le monde, et plus elle risque de remonter pour n'importe quel profil.

| Rang | Profession | Code | Domaine | Similarité moyenne |
|---|---|---|---|---|
| 1 | Directeur des achats | 10012.00 | Opérations et logistique | 0.627 |
| 2 | Agent d'administration | 13100.00 | Gestion et management | 0.621 |
| 3 | Directeur de banques et d'autres services de placements | 10021.01 | Finance | 0.617 |
| 4 | Directeur du crédit | 10021.02 | Finance | 0.614 |
| 5 | Directeur des relations publiques | 10022.03 | Communications | 0.614 |
| 6 | Directeur du marketing | 10022.02 | Marketing et ventes | 0.611 |
| 7 | Agent des ressources humaines et de recrutement | 12101.00 | Ressources humaines | 0.611 |
| 8 | Directeur des ventes corporatives | 60010.00 | Marketing et ventes | 0.605 |
| 9 | Gestionnaire de systèmes informatiques | 20012.00 | Technologies de l'information | 0.604 |
| 10 | Directeur financier | 10010.00 | Finance | 0.604 |

**Professions surveillées :**

- Gestionnaire de systèmes informatiques (20012.00) : rang **9** sur 118, similarité moyenne 0.604
- Cadre supérieur, commerce et services à la clientèle (00014.00) : rang **57** sur 118, similarité moyenne 0.570
- Économiste et analyste des politiques économiques (41401.00) : rang **61** sur 118, similarité moyenne 0.568

Médiane de la base : 0.568 ; minimum : 0.497 (Superviseur, coordination de la chaîne d'approvisionnement).

## 2. Couverture de la base

**Par domaine :**

| Domaine | Famille | Professions |
|---|---|---|
| Finance | Finance et comptabilité | 16 |
| Technologies de l'information | Technologies | 15 |
| Marketing et ventes | Marketing et communications | 12 |
| Gestion et management | Gestion et organisation | 11 |
| Opérations et logistique | Gestion et organisation | 11 |
| Communications | Marketing et communications | 8 |
| Comptabilité | Finance et comptabilité | 7 |
| Entrepreneuriat | Gestion et organisation | 6 |
| Ressources humaines | Gestion et organisation | 5 |
| Affaires internationales | International | 5 |
| Santé et services sociaux | Société | 5 |
| Culture | Création et culture | 4 |
| Environnement | Société | 4 |
| Éducation | Société | 3 |
| Sports et loisirs | Société | 3 |
| Design | Création et culture | 3 |

**Par famille :**

| Famille | Professions |
|---|---|
| Gestion et organisation | 33 |
| Finance et comptabilité | 23 |
| Marketing et communications | 20 |
| Technologies | 15 |
| Société | 15 |
| Création et culture | 7 |
| International | 5 |

**Domaine Affaires internationales (liste complète) :**

- Courtier en douanes (13200.01)
- Courtier maritime (13200.02)
- Économiste et analyste des politiques économiques (41401.00)
- Consultant en immigration et en citoyenneté (41403.04)
- Agent de projets d'aide et de développement internationaux (41403.05)

**Présence vérifiée :**

- 51114.03 : Interprète, domaine Communications
- 51114.01 : Traducteur et traducteur-réviseur, domaine Communications
- 50011.00 : Directeur d'édition, de cinéma ou d'arts de la scène, domaine Culture

## 3. Mots cherchés dans les fichiers SIPeC complets

Fichiers lus : 900 profils SIPeC. Mots : durable, environnement, ESG, climat, langue, traduction, interprète, tourisme, arts, spectacle, théâtre, culturel.

Profils SIPeC où au moins un mot apparaît (énoncé ou appellation) : **118**, dont **93 absents** de nos 118 professions.

**Nombre de profils par mot (absents de nos 118 / total) :**

| Mot | Absents | Total |
|---|---|---|
| durable | 2 | 6 |
| environnement | 19 | 23 |
| ESG | 0 | 0 |
| climat | 14 | 14 |
| langue | 9 | 16 |
| traduction | 2 | 3 |
| interprète | 14 | 16 |
| tourisme | 7 | 11 |
| arts | 23 | 31 |
| spectacle | 3 | 5 |
| théâtre | 16 | 20 |
| culturel | 4 | 7 |

**Profils SIPeC absents de nos 118 (énoncé raccourci, et jusqu'à 3 appellations qui contiennent un mot) :**

| Code | Mots | Énoncé | Appellations |
|---|---|---|---|
| 14111.00 | interprète | Les commis à la saisie de données saisissent des données codées, de l'information financière des statistiques et d'autres renseignements dans des bases de donné… | opérateur/opératrice de machine d'interprétation - saisie de données |
| 14300.00 | arts | Les commis et les assistants dans les bibliothèques mettent en circulation et reçoivent les documents de la bibliothèque, trient les livres et les rangent sur l… | commis de bibliothèque à la section des arts |
| 14301.03 | traduction | Les correcteurs d'épreuves et les adjoints à la rédaction aident à la préparation des périodiques, des annonces publicitaires, des catalogues, des annuaires et … | commis à la traduction |
| 20011.02 | durable | Les directeurs de service des sciences planifient, organisent, dirigent, contrôlent et évaluent les activités de recherche, de développement ou de production d'… | gestionnaire en développement durable |
| 21101.00 | environnement | Les chimistes font de la recherche et des analyses qui se rapportent à des opérations industrielles, à l'élaboration de procédés et de produits, au contrôle de … | chimiste spécialiste en environnement |
| 21102.01 | environnement | Les géoscientifiques incluent les géologues, les géochimistes et les géophysiciens qui exécutent des programmes d'exploration et de recherche qui visent à appro… |  |
| 21102.02 | environnement | Les océanographes mènent des programmes d'exploration et de recherche sur les phénomènes et les processus océaniques, les caractéristiques biologiques, chimique… |  |
| 21103.00 | climat | Les météorologistes et les climatologues font des analyses et des prévisions météorologiques, donnent des consultations sur les phénomènes atmosphériques et eff… | climatologiste ; climatologue |
| 21201.00 | culturel | Les architectes paysagistes conçoivent, élaborent, planifient et gèrent la construction d'aménagements paysagers naturels, culturels et bâtis pour des projets c… |  |
| 21231.00 | environnement | Les ingénieurs et les concepteurs en logiciel étudient, conçoivent, évaluent et intègrent des applications logicielles, des environnements techniques, des systè… |  |
| 21300.00 | environnement | Les ingénieurs civils planifient, conçoivent, élaborent et dirigent des projets de construction ou de réparation de bâtiments, de structures terrestres, de cent… | ingénieur civil/ingénieure civile en environnement ; ingénieur/ingénieure en environnement |
| 21301.00 | climat | Les ingénieurs mécaniciens étudient, conçoivent et élaborent des appareils et des systèmes de chauffage, de ventilation et de climatisation, de production d'éne… | ingénieur/ingénieure en chauffage, ventilation et climatisation (CVC) |
| 21320.00 | environnement | Les ingénieurs chimistes recherchent, conçoivent et mettent au point du matériel et des procédés de transformation chimique, supervisent l'exploitation et l'ent… | ingénieur chimiste/ingénieure chimiste en environnement ; ingénieur/ingénieure en chimie de l'environnement |
| 22100.01 | environnement | Les technologues en chimie assurent un soutien et des services techniques, ou peuvent travailler indépendamment, dans les domaines du génie chimique, de la rech… |  |
| 22100.02 | environnement | Les techniciens en chimie assurent un soutien et des services techniques, ou peuvent travailler indépendamment, dans les domaines du génie chimique, de la reche… |  |
| 22101.01 | environnement | Les technologues en géologie et en minéralogie assurent un soutien technique et des services, ou peuvent travailler indépendamment dans les domaines de l'explor… |  |
| 22101.02 | environnement | Les techniciens en géologie et en minéralogie assurent un soutien technique et des services, ou peuvent travailler indépendamment dans les domaines de l'explora… |  |
| 22110.01 | environnement | Les technologues en biologie assurent un soutien et des services techniques aux scientifiques, aux ingénieurs et à d'autres professionnels qui travaillent dans … |  |
| 22110.02 | environnement | Les techniciens en biologie assurent un soutien et des services techniques aux scientifiques, aux ingénieurs et à d'autres professionnels qui travaillent dans l… |  |
| 22112.00 | environnement | Les technologues et les techniciens en sciences forestières peuvent travailler indépendamment ou exécuter des tâches techniques et de supervision reliées à la r… |  |
| 22114.04 | environnement | Les concepteurs-paysagistes, les techniciens et les technologues en architecture paysagère étudient et évaluent les terrains et aident à la création d'environne… |  |
| 22212.01 | climat | Les technologues en dessin préparent des modèles et des dessins d'ingénierie et rassemblent des informations techniques connexes en travaillant dans des équipes… | dessinateur/dessinatrice de systèmes de climatisation |
| 22214.03 | interprète | Les technologues et les techniciens en levés aériens utilisent du matériel de télédétection et interprètent des photographies aériennes. |  |
| 22214.05 | climat, interprète | Les techniciens et les technologues en météorologie observent les éléments du temps et les conditions atmosphériques, consignent, interprètent, transmettent et … | technicien/technicienne en climatologie |
| 22232.00 | environnement | Les spécialistes de l'hygiène et de la sécurité au travail examinent, évaluent et contrôlent les dangers pour la santé et la sécurité et élaborent des stratégie… | coordonateur/coordonatrice de la santé et sécurité environnementale - lieu de travail |
| 22301.01 | climat | Les technologues en génie mécanique assurent un soutien et des services techniques ou peuvent travailler indépendamment dans le domaine du génie mécanique tel q… | spécialiste des systèmes de chauffage, de ventilation et de climatisation (CVC) |
| 22301.02 | climat | Les techniciens en génie mécanique assurent un soutien et des services techniques ou peuvent travailler indépendamment dans le domaine du génie mécanique tel qu… | technicien/technicienne en systèmes de chauffage, de ventilation et de climatisation (CVC) |
| 31100.06 | environnement | Les hospitalistes gèrent, coordonnent et fournissent des soins aux patients hospitalisés principalement dans des environnements tels que les services médicaux, … |  |
| 32109.05 | arts | Les assistants en physiothérapie et en ergothérapie aident les physiothérapeutes et les ergothérapeutes à traiter les patients blessés ou ayant une déficience p… | thérapeute en arts manuels |
| 33102.00 | environnement | Les aides-infirmiers, les aides-soignants et les préposés aux bénéficiaires aident le personnel infirmier et hospitalier ainsi que les médecins dans les soins d… | assistant/assistante en matière d'environnement - secteur médical ; personne ressource en matière d'environnement - secteur médical |
| 40012.00 | langue | Les gestionnaires de la fonction publique en élaboration de politiques en matière d'éducation et administration de programmes planifient, organisent, dirigent, … | directeur adjoint/directrice adjointe des programmes de langues ; directeur/directrice du programme de langue seconde ; directeur/directrice du programme de langues du patrimoine |
| 41220.00 | langue, arts | Les enseignants au niveau secondaire préparent et enseignent des matières de formation générale, technique, spécialisée ou professionnelle dans des établissemen… | professeur/professeure d'anglais - langue seconde au niveau secondaire ; professeur/professeure d'arts industriels au niveau secondaire ; professeur/professeure d'arts pratiques et appliqués |
| 41221.00 | langue, arts | Les enseignants aux niveaux primaire et préscolaire enseignent des matières de base telles que la lecture, l'orthographe et les mathématiques ou des matières sp… | professeur/professeure d'anglais - langue seconde au niveau primaire ; professeur/professeure d'arts industriels au niveau primaire ; professeur/professeure de français - langue seconde au niveau primaire |
| 41400.01 | environnement | Les ergonomes ou spécialistes en ergonomie effectuent des recherches, rédigent des rapports, offrent des consultations et des conseils sur les relations physiqu… |  |
| 41400.04 | durable, environnement | Les agents de programmes et de politiques de la science effectuent des recherches, préparent des rapports, font de la consultation, dispensent des conseils et a… | chargé de projet en environnement ; consultant/consultante en développement durable ; consultant/consultante en environnement (sauf ingénieurs) |
| 41405.00 | langue, arts | Les agents de programmes, les recherchistes et les experts-conseils en politiques de l'enseignement effectuent des recherches, rédigent des rapports et coordonn… | agent/agente d'enseignement des langues officielles ; consultant/consultante en enseignement des langues ancestrales ; coordonnateur/coordonnatrice de l'enseignement des arts |
| 41409.03 | culturel | Les géographes étudient et analysent la répartition spatiale et les relations qui existent entre les schémas physique, biologique, culturel et social. | géographe culturel/géographe culturelle |
| 41409.05 | langue, traduction | Les linguistes étudient l'origine, la structure et l'évolution des langues et appliquent des théories linguistiques à la résolution des problèmes propres à l'en… |  |
| 41409.07 | interprète | Les psychométriciens élaborent des tests, des échelles et des mesures psychologiques. Ils administrent, appliquent et interprètent, s'il y a lieu, les tests, éc… |  |
| 42203.00 | langue, interprète | Les instructeurs pour personnes ayant une déficience enseignent aux enfants et aux adultes à l'aide de diverses techniques pour promouvoir la communication, la … | instructeur/instructrice d'interprétation gestuelle ; instructeur/instructrice en langue des signes ; professeur/professeure en langue des signes |
| 51101.01 | arts, culturel | Les restaurateurs restaurent et conservent les artéfacts des propriétaires de biens culturels, des galeries d'art et des musées. | restaurateur/restauratrice des beaux-arts et polychromes |
| 51102.00 | arts | Les archivistes gèrent, traitent, conservent et diffusent l'information contenue dans les archives produites par des organisations. Ils acquièrent, conservent e… | archiviste en beaux-arts |
| 51111.01 | théâtre | Les romanciers, dramaturges, scénaristes, poètes et autres écrivains créatifs imaginent et rédigent des romans, des pièces de théâtre, des scénarios, des poèmes… |  |
| 51114.02 | langue | Les terminologues exécutent les recherches nécessaires pour répertorier les termes propres à un domaine, les définir et en chercher les équivalents dans une aut… |  |
| 51114.04 | langue, interprète | Les interprètes en langue des signes expriment en langue des signes ce qui a été dit en langue vocale et vice-versa lors de réunions, de dialogues, d'émissions … | interprète en American Sign Language (ASL) ; interprète en langage gestuel ; interprète en langage visuel |
| 51120.03 | théâtre | Les chorégraphes créent des danses qui communiquent une histoire, une idée ou une humeur pour des représentations cinématographiques, théâtrales et télévisées. |  |
| 51120.04 | arts, théâtre | Les directeurs artistiques supervisent et contrôlent la partie artistique des productions cinématographiques, des jeux vidéo, des représentations théâtrales et … | directeur artistique/directrice artistique - cinéma, diffusion et arts de la scène |
| 51121.01 | interprète | Les chefs d'orchestre choisissent et interprètent des oeuvres musicales et dirigent les concerts d'une formation musicale, d'un orchestre ou d'un choeur devant … |  |
| 51122.01 | théâtre | Les musiciens jouent un ou plusieurs instruments dans des orchestres, des compagnies d'opéra et des formations musicales populaires, dans des établissements tel… |  |
| 51122.02 | théâtre | Les chanteurs chantent dans des pièces musicales, des chorales, des compagnies d'opéra et des formations musicales populaires, dans des établissements tels que … |  |
| 51122.03 | interprète | Les professeurs de musique ou de chant enseignent les techniques, l'interprétation et la théorie musicale à des élèves, individuellement ou en groupe. |  |
| 52111.00 | interprète, arts | Les techniciens en graphisme collaborent à la conception de projets, interprètent les spécifications conceptuelles ou les esquisses d'un projet, font le montage… | coupeur/coupeuse de pochoirs à soie - arts graphiques ; lettreur/lettreuse en photographie - arts graphiques ; monteur/monteuse en arts graphiques |
| 52119.04 | arts | Les coordonnateurs des cascades et les techniciens en effet spéciaux conçoivent et coordonnent des effets spéciaux tels que des incendies, des explosions et des… | spécialiste des animaux - cinéma, diffusion et arts de la scène |
| 52119.05 | arts, théâtre | Les maquilleurs appliquent du maquillage et du maquillage à effets spéciaux aux acteurs et aux artistes pour des productions télédiffusées, cinématographiques e… | maquilleur/maquilleuse - cinéma, diffusion et arts de la scène |
| 52119.06 | arts, théâtre | Les costumiers coordonnent l'acquisition, l'essayage et l'entretien de l'ensemble des costumes pour des productions télédiffusées, cinématographiques et des pro… | costumier/costumière - cinéma, télédiffusion et arts de la scène |
| 52119.07 | théâtre | Les chefs d'atelier de décors et chefs accessoiristes participent à l'élaboration des devis de construction de décors pour des productions télédiffusées et ciné… |  |
| 53100.03 | interprète | Les interprètes de musée organisent des visites dans les musées, les galeries d'art, les lieux historiques et patrimoniaux et autres endroits afin de montrer le… | interprète d'habitat naturel ; interprète de jardin botanique ; interprète de musée |
| 53111.01 | arts | Les grutiers du cinéma et radiotélédiffusion aident les travailleurs techniques et accomplissent d'autres tâches de soutien en rapport avec la production et la … | grutier/grutière - cinéma, radiotélédiffusion et arts de la scène |
| 53111.03 | arts | Les accessoiristes et constructeurs de décors aident les membres de l'équipe technique et accomplissent d'autres tâches de soutien reliées à la production et à … |  |
| 53111.04 | arts | Les assistants au script aident les travailleurs techniques et accomplissent d'autres tâches de soutien en rapport avec la production et la diffusion de films e… |  |
| 53111.05 | arts | Les machinistes et monteurs-régleurs de plateau aident les travailleurs techniques et accomplissent d'autres tâches de soutien en rapport avec la production et … | monteur/monteuse - cinéma, radiotélédiffusion et arts de la scène |
| 53111.06 | arts | Les habilleurs aident les membres de la distribution à revêtir leurs costumes et remplissent des tâches de soutien reliées à la production et à la télédiffusion… | habilleur/habilleuse - cinéma, radiotélédiffusion et arts de la scène |
| 53111.07 | arts | Les assistants à la réalisation accomplissent des tâches de soutien reliées à la radiotélédiffusion, à la production de films et aux arts de la scène, telles qu… |  |
| 53120.01 | interprète | Les danseurs s'exécutent en tant que solistes, avec des partenaires et avec d'autres danseurs à titre de membres de groupes et de compagnies de danse. | danseur-interprète/danseuse-interprète |
| 53120.02 | interprète | Les professeurs de danse enseignent les techniques de la danse et l'interprétation artistique. |  |
| 53121.01 | interprète, arts, spectacle, théâtre | Les acteurs et les comédiens interprètent des rôles dans des productions cinématographiques, télévisuelles, théâtrales et radiophoniques pour divertir des audit… | figurant/figurante des arts du spectacle |
| 53121.02 | interprète, théâtre | Les professeurs d'art dramatique enseignent aux étudiants l'interprétation des scénarios, l'art oratoire, l'art du mouvement et les principes de l'art dramatiqu… | répétiteur/répétitrice de théâtre |
| 53121.03 | théâtre | Les artistes de cirque exécutent des numéros de cirque dans des cirques pour divertir un public varié. | cascadeur/cascadeuse - film et théâtre |
| 53122.01 | arts | Les peintres créent des peintures originales, des dessins, et d'autres oeuvres artistiques. | artiste des arts visuels ; vidéaste - arts visuels |
| 53122.02 | arts | Les sculpteurs créent des sculptures, des statues et d'autres oeuvres artistiques à trois dimensions. | artiste des arts plastiques |
| 53122.03 | arts | Les professeurs d'art enseignent aux élèves les techniques et les méthodes de dessin, de peinture, de sculpture et d'autres formes d'expression artistique. | professeur/professeure d'arts visuels (sauf niveaux primaire, secondaire et postsecondaire) |
| 53123.01 | théâtre | Les ensembliers de théâtre imaginent et réalisent des plans de décors, de costumes et d'éclairage pour les films, les émissions de télévision, les pièces de thé… | décorateur/décoratrice de plateau - théâtre et cinéma ; décorateur/décoratrice de scène - théâtre et cinéma ; ensemblier/ensemblière de théâtre |
| 54100.01 | arts, culturel | Les animateurs et les responsables de programmes de sports, de loisirs et de conditionnement physique dirigent et forment des personnes et des groupes dans le c… | instructeur/instructrice en arts et métiers ; instructeur/instructrice en arts martiaux ; moniteur/monitrice d'activités culturelles |
| 55109.01 | spectacle, théâtre | Les amuseurs publics divertissent les passants dans les rues et les parcs en exécutant des tours de magie, des tours d'adresse, de courtes pièces de théâtre, de… |  |
| 60040.00 | langue | Les directeurs du service à la clientèle et des services personnels comprennent les directeurs d'établissements qui offrent des services tels que le nettoyage à… |  |
| 62022.00 | tourisme | Les superviseurs des services d'hébergement, de voyages, de tourisme et des services connexes supervisent et coordonnent les activités des réceptionnistes d'hôt… | superviseur/superviseure de guides touristiques |
| 62029.00 | théâtre | Les surveillants des autres services supervisent et coordonnent les activités des employés d'entreprises de nettoyage à sec, de lessivage, de repassage, d'assem… | superviseur/superviseure de préposés de théâtre |
| 64310.00 | tourisme | Les conseillers en voyages renseignent les clients sur les itinéraires possibles et les voyages à forfait, font des réservations, préparent les billets et perço… | conseiller/conseillère en renseignements touristiques |
| 64320.01 | tourisme | Les guides touristiques accompagnent des personnes et des groupes lors de voyages et de visites touristiques de villes, et de visites de lieux historiques et d'… | guide de circuits touristiques en autocar ; guide touristique ; guide touristique local/guide touristique locale |
| 64320.02 | tourisme | Les guides itinérants accompagnent des personnes et des groupes lors de voyages et de visites touristiques de villes, et de visites de lieux historiques et d'ét… |  |
| 64322.00 | tourisme | Les guides d'activités récréatives et sportives de plein air organisent et dirigent des excursions et des expéditions à l'intention des sportifs, des personnes … | guide d'auberge de ranch de tourisme |
| 64409.00 | tourisme | Les autres préposés aux services d'information et aux services à la clientèle répondent aux demandes de renseignements, donnent des informations au sujet des pr… | agent/agente d'information touristique ; agent/agente d'information touristique - services de renseignements ; commis à l'information touristique |
| 65100.00 | théâtre | Les caissiers se servent de caisses enregistreuses, de lecteurs optiques des prix, d'ordinateurs et d'autre matériel pour consigner et recevoir les paiements de… | caissier/caissière de théâtre |
| 65329.06 | spectacle, théâtre | Les placeurs et receveurs de billets dispensent des services dans les établissements de services au détail. | placeur/placeuse de salle de spectacles ; placeur/placeuse de théâtre |
| 72014.00 | climat | Les entrepreneurs et contremaîtres des autres métiers de la construction et des services de réparation et d'installation supervisent et coordonnent le travail d… | contremaître/contremaîtresse à l'isolation d'appareils de réfrigération et de climatisation |
| 72020.00 | climat | Les entrepreneurs et contremaîtres en mécanique supervisent et coordonnent les activités des travailleurs classés dans les groupes intermédiaires suivants: (72.… | contremaître/contremaîtresse de mécaniciens en chauffage, en ventilation et en climatisation (CVC) ; contremaître/contremaîtresse de mécaniciens en climatisation ; contremaître/contremaîtresse de mécaniciens en climatisation et en réfrigération |
| 72321.00 | climat | Les calorifugeurs installent des matériaux d'isolation aux systèmes de plomberie, de traitement de l'air, de chauffage, de refroidissement et de réfrigération, … | calorifugeur/calorifugeuse d'installations de réfrigération et de climatisation |
| 72402.00 | climat | Les mécaniciens en chauffage, réfrigération et climatisation installent, entretiennent, réparent et révisent des installations de climatisation centrale résiden… | apprenti mécanicien/apprentie mécanicienne en réfrigération et en climatisation ; compagnon mécanicien/compagne mécanicienne en réfrigération et en climatisation ; installateur/installatrice d'une climatisation centrale |
| 72421.01 | climat | Les réparateurs de petits appareils électroménagers entretiennent et réparent de petits appareils électroménagers. Cette profession inclut aussi les apprentis. | mécanicien/mécanicienne de climatiseurs ménagers pour fenêtres ; réparateur/réparatrice de climatiseurs ménagers pour fenêtres |
| 73200.00 | climat | Les travailleurs d'installation, d'entretien et de réparation d'équipement résidentiel et commercial installent et font l'entretien d'une grande variété de prod… | installateur/installatrice de climatiseur individuel - résidentiel ; installateur/installatrice de climatiseurs pour fenêtres ; installateur/installatrice de la climatisation individuelle - résidentiel |
| 73301.01 | tourisme | Les conducteurs d'autobus et de tramways assurent le transport de passagers selon des itinéraires établis. | conducteur/conductrice d'autocar de tourisme |
| 75119.00 | climat | Les autres manoeuvres et les aides de soutien de métiers aident le personnel de métier et accomplissent des tâches de manoeuvre en installation, en entretien et… | aide-mécanicien/aide-mécanicienne de climatiseurs ; aide-mécanicien/aide-mécanicienne de climatiseurs industriels ; aide-mécanicien/aide-mécanicienne en chauffage et en climatisation |
| 92023.00 | climat | Les surveillants dans la fabrication d'autres produits métalliques et de pièces mécaniques supervisent et coordonnent les activités des travailleurs qui fabriqu… |  |
