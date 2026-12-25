# 1. Cadrage

**Pourquoi :** Une erreur de compréhension se paie sur tout ce qui est construit ensuite.

But : savoir quoi construire et reconnaître quand c'est fini.

1. Lis ce qui existe : demande, code, documents, historique. Cherche la documentation avant de concevoir.
2. Crée `projet/` avec `ETAT.md`, `DECISIONS.md` et `CADRAGE.md` à partir des modèles, puis remplis le cadrage. Conserve les exigences de l'humain dans ses mots.
3. Demande quelles applications servent de référence et quelles fonctions en reprendre (fiche [12](12-repliquer.md)).
4. Fixe la taille du projet : elle décide des documents à tenir (tableau ci-dessous).
5. Raconte un parcours par rôle : une personne précise, sa tâche du début à la fin, échanges avec les autres compris.
6. S'il y a des écrans, fais valider leurs maquettes avant le code. Pour un petit projet, un croquis suffit.
7. Fixe une première version minimale. Le reste va dans « Plus tard ».
8. Note les hypothèses (`projet/HYPOTHESES.md`). Une hypothèse n'arrête pas le travail.
9. Relis le cadrage d'un œil critique : contradictions, manques, ambiguïtés, choix que tu devrais faire seul.
10. Donne le plan en une page et tes questions.

**Sortie :** exigences numérotées et testables, cadrage validé. Pas de code avant cet accord, même si l'humain est absent : avance alors sur la documentation, les maquettes et le plan. Un accord donné d'avance suffit si le cadrage reste dans la demande : cite sa phrase dans `projet/DECISIONS.md`. Il ne couvre pas les actions à autorisation obligatoire.

## Documents selon la taille

| Taille | Exemple | Documents obligatoires dans `projet/` |
|---|---|---|
| Petit | Quelques jours, sans donnée sensible | `CADRAGE.md`, `PLAN.md`, `ETAT.md`, `DECISIONS.md` |
| Moyen | Une application | Les précédents, `REGLES.md`, `HYPOTHESES.md`, `LECONS.md` |
| Critique | Sécurité des personnes, argent, matériel coûteux | Les précédents, `PANNES.md` ; chaque exigence du cadrage renvoie à son lot et à sa preuve |

Ces documents sont exigés à partir de la réalisation. Avant, `CADRAGE.md`, `ETAT.md` et `DECISIONS.md` suffisent. Un document obligatoire qui n'a rien à dire contient « Rien à ce jour », sauf le cadrage, le plan et l'analyse des pannes, toujours remplis. La phase en cours s'écrit dans `ETAT.md`.

Les autres (`QUESTIONS.md`, `ANOMALIES.md`, `A-OBTENIR.md`, `etudes/`) naissent à leur première entrée, quelle que soit la taille. Il en va de même d'un document obligatoire seulement pour une taille supérieure. En cas de doute entre deux tailles, prends la plus grande. Pour un très petit projet, chaque document tient en quelques lignes.

## Valeurs et sources

Pour le matériel, le réglementaire ou tout paramètre externe, chaque valeur porte sa source et un niveau : `DOC` (documentation officielle), `RECOUPÉ` (deux sources), `MESURÉ`, `HYPOTHÈSE`. Une valeur susceptible de changer est un paramètre, pas une constante dans le code.
