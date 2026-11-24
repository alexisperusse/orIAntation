# Rejeu du 2026-11-23 : profil 7, 2 fois

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**

Modèle demandé : `mistralai/mistral-small-3.2-24b-instruct`, température 0. Généré par `profils_dev/rejouer.py`.

## Profil 7 : Contradictoire (répétition 1)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Fournisseur : DeepInfra ; modèle servi : mistralai/mistral-small-3.2-24b-instruct ; fin : stop ; jetons : 983 ; temps : 8.18 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "animer des ateliers et des formations",
      "citation": "animateur d'ateliers pour les nouveaux étudiants",
      "source": "expériences"
    },
    {
      "texte": "parler devant une foule",
      "citation": "j'adore aussi animer des groupes et parler devant une foule",
      "source": "intérêts"
    },
    {
      "texte": "travail concentré et autonome",
      "citation": "j'aime travailler seul, concentré, sans interruption",
      "source": "intérêts"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| animer des ateliers et des formations | animateur d'ateliers pour les nouveaux étudiants | expériences | oui | - |
| parler devant une foule | j'adore aussi animer des groupes et parler devant une foule | intérêts | oui | - |
| travail concentré et autonome | j'aime travailler seul, concentré, sans interruption | intérêts | oui | - |

**Pistes utilisées par la recherche :**

- animer des ateliers et des formations (expériences) : « animateur d'ateliers pour les nouveaux étudiants »
- parler devant une foule (intérêts) : « j'adore aussi animer des groupes et parler devant une foule »
- travail concentré et autonome (intérêts) : « j'aime travailler seul, concentré, sans interruption »

**20 candidates :**

1. Planificateur de congrès et d'événements (12103.00, Communications) : morceau, « animer des ateliers et des formations »
2. Interprète (51114.03, Communications) : morceau, « parler devant une foule »
3. Journaliste (51113.00, Communications) : morceau, « parler devant une foule »
4. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
5. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et des formations »
6. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
7. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : fusion, « animer des ateliers et des formations »
8. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « animer des ateliers et des formations »
9. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « parler devant une foule »
10. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « travail concentré et autonome »
11. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et des formations »
12. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « parler devant une foule »
13. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : fusion, « animer des ateliers et des formations »
14. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « animer des ateliers et des formations »
15. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « animer des ateliers et des formations »
16. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »
17. Superviseur de programmes de sports et de loisirs (41406.03, Sports et loisirs) : fusion, « animer des ateliers et des formations »
18. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « travail concentré et autonome »
19. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Communication orale, Leadership »
20. Coordonnateur de la logistique de la production (13201.01, Opérations et logistique) : fusion, « travail concentré et autonome »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Planificateur de congrès et d'événements (12103.00) | Communications | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 3 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 4 | Dans ta spécialisation | Agent des ressources humaines et de recrutement (12101.00) | Ressources humaines | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 5 | Piste moins évidente | Cadre supérieur, santé, enseignement et services sociaux (00013.00) | Santé et services sociaux | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Enseignant au collégial ou en formation professionnelle ; Directeur d'édition, de cinéma ou d'arts de la scène
- Seulement dans le rejeu : Planificateur de congrès et d'événements ; Cadre supérieur, santé, enseignement et services sociaux

## Profil 7 : Contradictoire (répétition 2)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Fournisseur : DeepInfra ; modèle servi : mistralai/mistral-small-3.2-24b-instruct ; fin : stop ; jetons : 984 ; temps : 8.13 s

**Réponse brute du modèle :**

````
```json
{
  "pistes": [
    {
      "texte": "animer des ateliers et former des groupes",
      "citation": "animateur d'ateliers pour les nouveaux étudiants",
      "source": "expériences"
    },
    {
      "texte": "parler devant une foule",
      "citation": "j'adore aussi animer des groupes et parler devant une foule",
      "source": "intérêts"
    },
    {
      "texte": "travailler seul et concentré",
      "citation": "j'aime travailler seul, concentré, sans interruption",
      "source": "intérêts"
    }
  ],
  "a_eviter": []
}
```
````

**Vérification de chaque piste de la réponse brute :**

| Piste | Citation | Source | Acceptée | Mots importants absents de la phrase la plus proche |
|---|---|---|---|---|
| animer des ateliers et former des groupes | animateur d'ateliers pour les nouveaux étudiants | expériences | oui | - |
| parler devant une foule | j'adore aussi animer des groupes et parler devant une foule | intérêts | oui | - |
| travailler seul et concentré | j'aime travailler seul, concentré, sans interruption | intérêts | oui | - |

**Pistes utilisées par la recherche :**

- animer des ateliers et former des groupes (expériences) : « animateur d'ateliers pour les nouveaux étudiants »
- parler devant une foule (intérêts) : « j'adore aussi animer des groupes et parler devant une foule »
- travailler seul et concentré (intérêts) : « j'aime travailler seul, concentré, sans interruption »

**20 candidates :**

1. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : morceau, « animer des ateliers et former des groupes »
2. Interprète (51114.03, Communications) : morceau, « parler devant une foule »
3. Journaliste (51113.00, Communications) : morceau, « parler devant une foule »
4. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « animer des ateliers et former des groupes »
5. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « parler devant une foule »
6. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
7. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
8. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « parler devant une foule »
9. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « travailler seul et concentré »
10. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et former des groupes »
11. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
12. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « Mes compétences : Communication orale, Leadership »
13. Comptable (11100.02, Comptabilité) : fusion, « parler devant une foule »
14. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
15. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »
16. Actuaire (21210.03, Finance) : fusion, « parler devant une foule »
17. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Communication orale, Leadership »
18. Directeur de programmes de sports et de loisirs (50012.00, Sports et loisirs) : fusion, « travailler seul et concentré »
19. Superviseur du service à la clientèle (sauf finance) (62023.02, Marketing et ventes) : fusion, « travailler seul et concentré »
20. Concepteur d'expositions (53123.03, Design) : fusion, « animer des ateliers et former des groupes »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Enseignant au collégial ou en formation professionnelle (41210.00) | Éducation | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 3 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | bloc des compétences (sans « D'après ») |
| 4 | Dans ta spécialisation | Agent des ressources humaines et de recrutement (12101.00) | Ressources humaines | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 5 | Piste moins évidente | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |

**Comparaison avec le navigateur :** mêmes 5 professions : oui ; même ordre : oui.
