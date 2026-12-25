# 7. Travailler à plusieurs agents

**Pourquoi :** Chaque agent ajouté coûte du budget et des risques de collision : il doit se justifier.

## Taille du dispositif

| Projet | Organisation |
|---|---|
| Petit (quelques jours) | Un agent et un relecteur |
| Moyen (application) | Le précédent, avec hypothèses, maquettes, exigences testables et leçons |
| Critique (sécurité, matériel coûteux) | Pilote, titulaires, relecteurs, analyse des pannes, traçabilité |

## Rôles

| Rôle | Fait | Ne fait pas |
|---|---|---|
| Propriétaire (humain) | But, exigences, argent, essais réels, goûts | Trancher la technique |
| Pilote | Répartit, intègre, tient la mémoire, parle au propriétaire | Laisser les autres l'interroger directement |
| Titulaire | Un produit ou un module, sur sa branche | Toucher au commun |
| Relecteur | Attaque un livrable qu'il n'a pas produit | Corriger lui-même |

## Règles

- Un ou deux agents au travail à la fois. Davantage seulement avec l'accord du propriétaire. Annonce le nombre avant de lancer.
- Une branche et un dossier de travail par agent, sauf si le projet impose une branche commune.
- Fichiers partagés : ajouts courts seulement.
- Un agent sans humain en face applique la règle « humain non disponible » et remonte ses choix à son donneur d'ordre.
- Sa consigne donne : objectif, fichiers autorisés, ce qu'il doit lire, essais attendus, pièges connus, format du rapport.
- Rapport court : fait, non fait, commit, résultat des tests, choix pris seul, non vérifié, risques.
- Attends tous les rapports, puis fais une seule synthèse.
