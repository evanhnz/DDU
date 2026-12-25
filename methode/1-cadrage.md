# 1. Cadrage

**Pourquoi :** Une erreur de compréhension se paie sur tout ce qui est construit ensuite.

But : savoir quoi construire et reconnaître quand c'est fini.

1. Lis ce qui existe : demande, code, documents, historique. Cherche la documentation avant de concevoir.
2. Remplis `projet/CADRAGE.md` (modèle `modeles/CADRAGE.md`). Conserve les exigences de l'humain dans ses mots.
3. Raconte un parcours par rôle : une personne précise, sa tâche du début à la fin, échanges avec les autres compris.
4. Fais valider les maquettes des écrans avant le code.
5. Fixe une première version minimale. Le reste va dans « Plus tard ».
6. Note les hypothèses (`projet/HYPOTHESES.md`). Une hypothèse n'arrête pas le travail.
7. Relis le cadrage d'un œil critique : contradictions, manques, ambiguïtés, choix que tu devrais faire seul.
8. Donne le plan en une page et tes questions.

**Sortie :** exigences numérotées et testables, cadrage validé. Pas de code avant cet accord, même si l'humain est absent : avance alors sur la documentation, les maquettes et le plan.

## Valeurs et sources

Pour le matériel, le réglementaire ou tout paramètre externe, chaque valeur porte sa source et un niveau : `DOC` (documentation officielle), `RECOUPÉ` (deux sources), `MESURÉ`, `HYPOTHÈSE`. Une valeur susceptible de changer est un paramètre, pas une constante dans le code.
