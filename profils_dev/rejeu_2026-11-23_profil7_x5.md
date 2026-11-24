# Rejeu du 2026-11-23 : profil 7, 5 fois

> **Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser pour l'évaluation finale.**

Modèle demandé : `mistralai/mistral-small-3.2-24b-instruct`, température 0. Généré par `profils_dev/rejouer.py`.

## Stabilité entre les répétitions

| Profil | Répétitions | Réponses brutes différentes | Découpages (pistes) différents | Jeux de 5 cartes différents | Fournisseurs | Plan B |
|---|---|---|---|---|---|---|
| 7 | 5 | 3 | 3 | 2 | DeepInfra, DeepInfra, DeepInfra, DeepInfra, DeepInfra | 0 |

## Profil 7 : Contradictoire (répétition 1)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 984 ; temps : 2.40 s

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
| animer des ateliers et former des groupes | animateur d'ateliers pour les nouveaux étudiants | expériences | oui | - |
| parler devant une foule | j'adore aussi animer des groupes et parler devant une foule | intérêts | oui | - |
| travail concentré et autonome | j'aime travailler seul, concentré, sans interruption | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- animer des ateliers et former des groupes (expériences) : « animateur d'ateliers pour les nouveaux étudiants »
- parler devant une foule (intérêts) : « j'adore aussi animer des groupes et parler devant une foule »
- travail concentré et autonome (intérêts) : « j'aime travailler seul, concentré, sans interruption »

**20 candidates :**

1. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : morceau, « animer des ateliers et former des groupes »
2. Interprète (51114.03, Communications) : morceau, « parler devant une foule »
3. Journaliste (51113.00, Communications) : morceau, « parler devant une foule »
4. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
5. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
6. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « animer des ateliers et former des groupes »
7. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
8. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « travail concentré et autonome »
9. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « parler devant une foule »
10. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « parler devant une foule »
11. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et former des groupes »
12. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « travail concentré et autonome »
13. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
14. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
15. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »
16. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « travail concentré et autonome »
17. Concepteur d'expositions (53123.03, Design) : fusion, « animer des ateliers et former des groupes »
18. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Communication orale, Leadership »
19. Agent d'administration (13100.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
20. Comptable (11100.02, Comptabilité) : fusion, « parler devant une foule »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Enseignant au collégial ou en formation professionnelle (41210.00) | Éducation | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 3 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | piste (intérêts) d'après « j'aime travailler seul, concentré, sans interruption » |
| 4 | Dans ta spécialisation | Agent des ressources humaines et de recrutement (12101.00) | Ressources humaines | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 5 | Piste moins évidente | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |

**Comparaison avec le navigateur :** mêmes 5 professions : oui ; même ordre : oui.

## Profil 7 : Contradictoire (répétition 2)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 984 ; temps : 3.53 s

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
| animer des ateliers et former des groupes | animateur d'ateliers pour les nouveaux étudiants | expériences | oui | - |
| parler devant une foule | j'adore aussi animer des groupes et parler devant une foule | intérêts | oui | - |
| travail concentré et autonome | j'aime travailler seul, concentré, sans interruption | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- animer des ateliers et former des groupes (expériences) : « animateur d'ateliers pour les nouveaux étudiants »
- parler devant une foule (intérêts) : « j'adore aussi animer des groupes et parler devant une foule »
- travail concentré et autonome (intérêts) : « j'aime travailler seul, concentré, sans interruption »

**20 candidates :**

1. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : morceau, « animer des ateliers et former des groupes »
2. Interprète (51114.03, Communications) : morceau, « parler devant une foule »
3. Journaliste (51113.00, Communications) : morceau, « parler devant une foule »
4. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
5. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
6. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « animer des ateliers et former des groupes »
7. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
8. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « travail concentré et autonome »
9. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « parler devant une foule »
10. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « parler devant une foule »
11. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et former des groupes »
12. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « travail concentré et autonome »
13. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
14. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
15. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »
16. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « travail concentré et autonome »
17. Concepteur d'expositions (53123.03, Design) : fusion, « animer des ateliers et former des groupes »
18. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Communication orale, Leadership »
19. Agent d'administration (13100.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
20. Comptable (11100.02, Comptabilité) : fusion, « parler devant une foule »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Enseignant au collégial ou en formation professionnelle (41210.00) | Éducation | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 3 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | piste (intérêts) d'après « j'aime travailler seul, concentré, sans interruption » |
| 4 | Dans ta spécialisation | Agent des ressources humaines et de recrutement (12101.00) | Ressources humaines | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 5 | Piste moins évidente | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |

**Comparaison avec le navigateur :** mêmes 5 professions : oui ; même ordre : oui.

## Profil 7 : Contradictoire (répétition 3)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 986 ; temps : 4.00 s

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
      "texte": "travailler de manière autonome et concentrée",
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
| travailler de manière autonome et concentrée | j'aime travailler seul, concentré, sans interruption | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- animer des ateliers et former des groupes (expériences) : « animateur d'ateliers pour les nouveaux étudiants »
- parler devant une foule (intérêts) : « j'adore aussi animer des groupes et parler devant une foule »
- travailler de manière autonome et concentrée (intérêts) : « j'aime travailler seul, concentré, sans interruption »

**20 candidates :**

1. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : morceau, « animer des ateliers et former des groupes »
2. Interprète (51114.03, Communications) : morceau, « parler devant une foule »
3. Journaliste (51113.00, Communications) : morceau, « parler devant une foule »
4. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « animer des ateliers et former des groupes »
5. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
6. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
7. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « travailler de manière autonome et concentrée »
8. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
9. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « parler devant une foule »
10. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et former des groupes »
11. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « parler devant une foule »
12. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « travailler de manière autonome et concentrée »
13. Comptable (11100.02, Comptabilité) : fusion, « parler devant une foule »
14. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »
15. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
16. Actuaire (21210.03, Finance) : fusion, « parler devant une foule »
17. Agent d'administration (13100.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
18. Concepteur d'expositions (53123.03, Design) : fusion, « animer des ateliers et former des groupes »
19. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Communication orale, Leadership »
20. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « travailler de manière autonome et concentrée »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Enseignant au collégial ou en formation professionnelle (41210.00) | Éducation | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 3 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | piste (intérêts) d'après « j'aime travailler seul, concentré, sans interruption » |
| 4 | Dans ta spécialisation | Professionnel en ressources humaines (11200.00) | Ressources humaines | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 5 | Piste moins évidente | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |

**Comparaison avec le navigateur :** mêmes 5 professions : non ; même ordre : non.
- Seulement dans le navigateur : Agent des ressources humaines et de recrutement
- Seulement dans le rejeu : Professionnel en ressources humaines

## Profil 7 : Contradictoire (répétition 4)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 984 ; temps : 2.06 s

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
| animer des ateliers et former des groupes | animateur d'ateliers pour les nouveaux étudiants | expériences | oui | - |
| parler devant une foule | j'adore aussi animer des groupes et parler devant une foule | intérêts | oui | - |
| travail concentré et autonome | j'aime travailler seul, concentré, sans interruption | intérêts | oui | - |

**Pistes rejetées par llm.py : 0**

**Pistes utilisées par la recherche :**

- animer des ateliers et former des groupes (expériences) : « animateur d'ateliers pour les nouveaux étudiants »
- parler devant une foule (intérêts) : « j'adore aussi animer des groupes et parler devant une foule »
- travail concentré et autonome (intérêts) : « j'aime travailler seul, concentré, sans interruption »

**20 candidates :**

1. Enseignant au collégial ou en formation professionnelle (41210.00, Éducation) : morceau, « animer des ateliers et former des groupes »
2. Interprète (51114.03, Communications) : morceau, « parler devant une foule »
3. Journaliste (51113.00, Communications) : morceau, « parler devant une foule »
4. Cadre supérieur, commerce et services à la clientèle (00014.00, Entrepreneuriat) : fusion, « Mes compétences : Communication orale, Leadership »
5. Cadre supérieur, santé, enseignement et services sociaux (00013.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
6. Planificateur de congrès et d'événements (12103.00, Communications) : fusion, « animer des ateliers et former des groupes »
7. Cadre supérieur, construction, transport et production (00015.00, Opérations et logistique) : fusion, « Mes compétences : Communication orale, Leadership »
8. Professeur et chargé de cours au niveau universitaire (41200.00, Éducation) : fusion, « travail concentré et autonome »
9. Professionnel en publicité, marketing et relations publiques (11202.00, Marketing et ventes) : fusion, « parler devant une foule »
10. Directeur d'édition, de cinéma ou d'arts de la scène (50011.00, Culture) : fusion, « parler devant une foule »
11. Expert-conseil en programmes sportifs et de loisirs (41406.01, Sports et loisirs) : fusion, « animer des ateliers et former des groupes »
12. Conseiller en développement de carrière et en orientation (41321.00, Ressources humaines) : fusion, « travail concentré et autonome »
13. Directeur des services sociaux et communautaires (40030.00, Santé et services sociaux) : fusion, « animer des ateliers et former des groupes »
14. Gestionnaire public en programmes sociaux et de santé (40010.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
15. Adjoint de direction (12100.00, Gestion et management) : fusion, « Mes compétences : Communication orale, Leadership »
16. Agent en approvisionnement et aux achats (12102.00, Opérations et logistique) : fusion, « travail concentré et autonome »
17. Concepteur d'expositions (53123.03, Design) : fusion, « animer des ateliers et former des groupes »
18. Directeur des relations publiques (10022.03, Communications) : fusion, « Mes compétences : Communication orale, Leadership »
19. Agent d'administration (13100.00, Gestion et management) : fusion, « animer des ateliers et former des groupes »
20. Comptable (11100.02, Comptabilité) : fusion, « parler devant une foule »

**5 professions affichées :**

| # | Étiquette | Profession | Domaine | Lien |
|---|---|---|---|---|
| 1 | Proche de ce que tu as écrit | Enseignant au collégial ou en formation professionnelle (41210.00) | Éducation | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 2 | Proche de ce que tu as écrit | Interprète (51114.03) | Communications | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |
| 3 | Dans ta spécialisation | Conseiller en développement de carrière et en orientation (41321.00) | Ressources humaines | piste (intérêts) d'après « j'aime travailler seul, concentré, sans interruption » |
| 4 | Dans ta spécialisation | Agent des ressources humaines et de recrutement (12101.00) | Ressources humaines | piste (expériences) d'après « animateur d'ateliers pour les nouveaux étudiants » |
| 5 | Piste moins évidente | Directeur d'édition, de cinéma ou d'arts de la scène (50011.00) | Culture | piste (intérêts) d'après « j'adore aussi animer des groupes et parler devant une foule » |

**Comparaison avec le navigateur :** mêmes 5 professions : oui ; même ordre : oui.

## Profil 7 : Contradictoire (répétition 5)

- Spécialisation : Gestion des ressources humaines
- Découpage : **modele**
- Plan B utilisé : non
- Fournisseur : DeepInfra ; fin : stop ; jetons : 984 ; temps : 2.41 s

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

**Pistes rejetées par llm.py : 0**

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
