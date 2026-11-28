# Essai F6 : protocole

## But
Dans l'évaluation des 30 profils, la ronde de questions de précision (F6) a été générée pour les profils 1, 2, 3, 5 et 6, mais la réponse était toujours simulée par « Passer ». L'essai mesure si de vraies réponses d'étudiant améliorent les cartes de ces profils.

## Les 5 profils
1, 2, 3, 5 et 6 de `evaluation/profils_evaluation.json` (tous de statut « mince »).

## Règle de rédaction des réponses
Les réponses sont écrites par un humain, à partir des questions réellement posées, sans avoir vu de cartes de cet essai, sans viser une profession précise. La réponse peut être « je ne sais pas » si l'étudiant fictif ne saurait pas. Les réponses sont committées avant le lancement de l'essai.

## Questions utilisées
Celles du passage 1 de l'évaluation (ce qu'un étudiant aurait vu). Les versions des passages 2 et 3 diffèrent légèrement (ordre des rôles proposés) pour les profils 1, 2, 3, 5 et 6, mais pas sur le fond. Les mêmes questions et les mêmes réponses servent aux 3 passages.

## Méthode
- Mêmes profils, 3 passages chacun, même grille (`evaluation/grille_jugement.md`), même juge automatique que le lot 8e.
- Aucune modification de l'outil, des consignes ni de la recherche.
- Les réponses entrent dans le profil comme dans l'application : lignes non vides jointes par un saut de ligne, envoyées sous « - Précisions : » (maximum 1 500 caractères par réponse).
- Comparaison avant et après sur les mêmes profils : les résultats déjà mesurés ne sont pas modifiés ni refaits.

## Engagement
Le résultat est publié tel quel, même s'il est neutre ou négatif.

## Limite
5 profils, un seul juge automatique : un indice, pas une preuve.

## Mesures comparées (avant / après)
- Nombre de cartes pertinentes, acceptables et non pertinentes selon le juge automatique.
- Fidélité des explications.
- Nombre de cartes qui changent.
