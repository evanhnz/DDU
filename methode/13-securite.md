# 13. Sécurité, dépendances et licences

**Pourquoi :** une faille ou une licence mal choisie ne se voit pas à l'écran. Elle se découvre après la publication, quand elle coûte le plus.

## Code

- Toute entrée extérieure est contrôlée là où elle arrive, puis passée comme donnée, jamais assemblée dans une requête, une commande ou une page.
- Le droit d'accès se vérifie côté serveur à chaque action, sur l'objet demandé. Masquer un bouton n'est pas un contrôle.
- Refus par défaut ; droits les plus faibles possibles pour les comptes, les clés et les agents.
- Mots de passe, chiffrement, sessions : une bibliothèque reconnue, jamais une invention.
- Aucun secret dans le code, les journaux, les messages d'erreur ou l'historique. Un secret publié se remplace ; l'effacer ne suffit pas. `outils/garde.py` repère les formes courantes avant le commit, pas toutes.

## Données personnelles

Ne collecte que le nécessaire. Écris où va chaque donnée, combien de temps elle reste et comment elle s'efface.

## Dépendances

Avant d'en ajouter une : est-elle utile, maintenue, au bon nom (les noms voisins sont un piège) et sous une licence compatible ? Verrouille sa version. Lance l'outil d'audit de l'écosystème (`npm audit`, `pip-audit`…).

## Licences

| Licence | Conduite |
|---|---|
| MIT, BSD | Reprise possible ; garde la notice et le texte de licence |
| Apache 2.0 | De même, avec le fichier `NOTICE` s'il existe ; signale les fichiers modifiés |
| CC BY | Reprise possible ; crédite l'auteur et signale les changements |
| MPL, EPL, LGPL | Partage obligatoire de certaines parties : demande avant |
| GPL, AGPL, CC BY-SA | Peut obliger à diffuser notre travail sous la même licence : demande avant |
| Usage non commercial, licence maison | Demande avant |
| Aucune licence | Tous droits réservés : ne copie pas |

Ce tableau oriente, il ne remplace pas la lecture de la licence.

## Avant fusion

- [ ] Entrées hostiles et accès au compte d'un autre essayés : refusés.
- [ ] Aucun secret dans les changements.
- [ ] Audit des dépendances lancé ; chaque alerte est corrigée ou consignée avec sa raison.
- [ ] Licence et provenance notées pour tout élément repris.

Le résultat s'écrit dans `projet/ETAT.md`. Ce qui ne s'applique pas y est noté « sans objet », avec la raison.
