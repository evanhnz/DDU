# 4. Vérification

**Pourquoi :** Tu peux te tromper avec assurance. Seuls ce qui s'exécute et un regard extérieur le montrent.

## Preuve

- [ ] L'essai écrit avant le code échouait, puis passe.
- [ ] La suite complète, le lint et la compilation passent après la dernière modification, hormis les anomalies connues. Ce que le projet n'a pas s'écrit « sans objet ».
- [ ] Le critère d'acceptation est observé sur le projet qui s'exécute.
- [ ] Les cas d'erreur et les cas limites sont couverts.
- [ ] La liste « Avant fusion » de la fiche [13](13-securite.md) est passée.
- [ ] Ce qui n'a pas pu être essayé est écrit « non vérifié », avec la raison.

## Deux cadences

- **Socle** : quelques essais courts et transversaux, avec ceux du périmètre touché, avant chaque envoi.
- **Suite complète** : avant chaque fusion.

Un essai écrit avant son code reste rouge le temps du lot. Il n'empêche pas d'envoyer la branche du lot s'il est nommé dans `projet/ETAT.md`. Il empêche la fusion.

La liste du socle est écrite dans le code. La commande refuse de tourner si un de ses essais a disparu, et rend un code d'échec au premier rouge.

`python3 outils/verifier.py` fait partie du socle : il contrôle la forme et la cohérence des documents, pas leur vérité : le relecteur s'en charge.

Ce que ta machine contrôle, un autre endroit doit le rejouer : relance le socle à chaque envoi et la suite complète à chaque PR (modèle : `.github/workflows/controle.yml`). Un contrôle distant rouge interdit la fusion.

## Trois résultats : vert, rouge, non mesurable

Un essai qui ne peut pas s'exécuter (donnée, matériel ou service absent) le dit, avec la raison. Il est compté à part, jamais en vert.

## Anomalies connues

`projet/ANOMALIES.md` (modèle `modeles/ANOMALIES.md`) liste les échecs déjà diagnostiqués. Un rouge absent de la table est nouveau : il bloque jusqu'à correction, ou inscription avec sa cause mesurée. Retire la ligne quand la cause disparaît. Un essai affaibli pour passer au vert n'est pas une anomalie connue.

## Sabotage

Un vert ne prouve rien tant que le contrôle n'a jamais échoué. Pour chaque nouveau contrôle, casse ce qu'il surveille et vérifie qu'il vire au rouge. Fais-le dans un arbre de travail séparé, jamais commité.

## Relecture

Un autre agent attaque le livrable sans voir le raisonnement de l'auteur. Il ne corrige pas : il signale, avec fichier, ligne et scénario qui produit le résultat faux. Il contrôle aussi le périmètre, les tests affaiblis et les règles permanentes. Aucune fusion avec un constat bloquant.

Sans autre agent disponible, l'auteur écrit « non relu », ne fusionne pas et laisse l'humain trancher. En attendant, il continue sur la branche ou sur un lot indépendant.

## Fusion

L'agent fusionne lui-même seulement si l'humain le lui a confié (section « Fusion » de `projet/CADRAGE.md`), et si la relecture n'a laissé aucun constat bloquant. Sinon, il prépare la fusion et la demande.

## Leçons

Chaque erreur trouvée s'inscrit dans `projet/LECONS.md` : cause, correctif, contrôle ajouté. Un contrôle automatique vaut mieux qu'une consigne.
