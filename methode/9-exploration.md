# 9. Explorer un code vaste ou inconnu

**Pourquoi :** lire tout un dépôt coûte cher et noie l'essentiel. Une carte mène au bon passage.

## Choisir l'outil

| Situation | Outil |
|---|---|
| Une recherche précise dans un dépôt ordinaire | Recherche de texte, puis lecture |
| Beaucoup de questions, gros dépôt ou dépôt inconnu | Graphe du code |
| Question de structure (qui appelle, qu'est-ce qui est touché, quel lien entre deux modules) | Graphe du code |

S'il existe déjà un graphe, interroge-le avant de parcourir les fichiers. Mets-le à jour après avoir modifié le code.

## Avec Graphify

```bash
uv tool install graphifyy==0.9.133   # version essayée ; note celle que tu retiens
graphify update .            # construit ou met à jour (analyse locale du code)
graphify query "question"
graphify path "A" "B"
graphify explain "Nom"
graphify callers Nom
graphify affected "nom()"
```

Le paquet s'appelle bien `graphifyy`, avec deux « y ». Un nom absent du graphe rend une erreur, pas une liste vide.

Avant de modifier une fonction partagée : appelants, éléments touchés et tests. En relecture : compare les fichiers modifiés à ce que le graphe dit touché.

## Limites

- **Le graphe est une carte, pas une preuve.** Lis le passage et lance l'essai.
- Une arête `EXTRACTED` vient du source ; une arête `INFERRED` est déduite et se vérifie.
- Une absence dans le graphe se confirme par une recherche de texte.
- Le code s'analyse en local. Les documents, images et médias passent par un modèle : demande avant d'envoyer un contenu privé à un service externe.
- N'installe ni ses crochets ni ses intégrations sans accord : ils modifient les consignes et la configuration du projet.
- Ne commite pas ses sorties (`graphify-out/`).

Source : [Graphify](https://github.com/Graphify-Labs/graphify), Graphify Labs, licence Apache 2.0.
