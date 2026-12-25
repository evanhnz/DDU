# 4. Vérification

## Preuve

- [ ] L'essai écrit avant le code échouait, puis passe.
- [ ] La suite complète, le lint et la compilation passent après la dernière modification.
- [ ] Le critère d'acceptation est observé sur le projet qui s'exécute.
- [ ] Les cas d'erreur et les cas limites sont couverts.
- [ ] Ce qui n'a pas pu être essayé est écrit « non vérifié », avec la raison.

Pour un projet critique, introduis des fautes volontaires et vérifie que les essais les voient.

## Relecture

Un autre agent attaque le livrable sans voir le raisonnement de l'auteur. Il ne corrige pas : il signale, avec fichier, ligne et scénario qui produit le résultat faux. Il contrôle aussi le périmètre, les tests affaiblis et les règles permanentes. Aucune fusion avec un constat bloquant.

Sans autre agent disponible, l'auteur le dit : « non relu ».

## Leçons

Chaque erreur trouvée s'inscrit dans `projet/LECONS.md` : cause, correctif, contrôle ajouté. Un contrôle automatique vaut mieux qu'une consigne.
