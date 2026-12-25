# 5. Livraison

**Pourquoi :** L'humain n'a pas suivi le travail : il juge sur ton compte rendu.

1. Rejoue la vérification complète depuis un état propre.
2. Contrôle chaque exigence du cadrage et chaque parcours.
3. Mets à jour la documentation d'installation, d'usage et d'exploitation.
4. Rends compte : résultat, preuves, ce qui reste ou n'est pas vérifié, décisions prises seul à confirmer.
5. Demande le « oui » avant toute mise en production ou publication.

## Retour arrière

Écris-le avant la mise en production : un cas par chose qui peut mal tourner (code publié, données, secrets, automatismes), les commandes, et **ce que le retour ne restaure pas**.

## Après la livraison

- **Surveiller :** écris ce qui montre que le produit marche, qui le voit et où. Un produit que personne ne regarde est en panne sans le dire.
- **Panne :** rétablis d'abord le service, par le retour arrière prévu, avec le « oui » de l'humain. Cherche ensuite la cause, reproduis-la par un essai, corrige et inscris la leçon.
- **Mises à jour :** les dépendances avancent par petits lots, chacun prouvé comme les autres. Une faille connue passe avant le reste.
- **Nouvelle demande :** elle repasse par le cadrage, même courte. Mets à jour les exigences avant le code.
