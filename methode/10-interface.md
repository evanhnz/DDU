# 10. Interface qui n'a pas l'air générée

**Pourquoi :** une interface faite au fil de l'eau accumule effets, emojis, espacements au hasard et textes creux. Nettoyer ne suffit pas : l'écran doit n'appartenir qu'à ce produit.

Une charte ou un système de design imposé par le projet, `DESIGN.md` compris, prime sur cette fiche.

## Créer un écran

1. Pars du parcours validé et de contenus réels, pas de faux texte.
2. Liste les états : vide, chargement, erreur, rempli, très rempli.
3. Écris la direction en cinq lignes (étape 4 ci-dessous).
4. Fais valider une maquette de l'écran principal, états compris.
5. Fixe une fois les espacements, couleurs, tailles de texte et composants, dans `DESIGN.md` dès qu'il y a plus d'un écran (fiche [14](14-systeme-visuel.md)) ; les écrans s'en servent, sans valeur isolée.
6. Réalise un écran entier, vérifie-le avec la fiche [11](11-ux.md), puis décline les autres.
7. Relis l'ensemble avec les repères et les interdits ci-dessous.

## Reprendre un écran

1. **Regarde l'écran réel** (exécution ou capture), pas seulement le code.
2. **Liste les défauts**, un par ligne avec son emplacement.
3. **Mesure l'ampleur.** Défauts nombreux : déroulé complet. Défauts rares : ne corrige qu'eux. Aucun : dis-le et ne change rien.
4. **Écris la direction en cinq lignes** : produit et public ; caractère (deux ou trois mots concrets) ; univers du produit ; un ou deux endroits riches ; un détail signature.
5. **Fais valider** les défauts et la direction avant de modifier.
6. **Corrige en neuf passes**, chacune sur tout l'écran, dans l'ordre : espacement, couleur, icônes, texte, typographie, disposition, détails, visuels, mouvement.
7. **Vérifie** la liste des défauts sur l'écran rendu, puis rends compte.

## Repères par passe

| Passe | Attendu |
|---|---|
| Espacement | Grille de 4 px ; même élément, même taille ; l'espace marque les groupes |
| Couleur | Une gamme de neutres, trois rôles de texte, un seul accent ; contraste 4,5:1 ; ni dégradé de teintes ni halo |
| Icônes | Un seul jeu, une taille, un trait ; aucun emoji |
| Texte | Dit ce que fait le produit, pour qui ; ni slogan creux, ni point d'exclamation, ni salutation en titre |
| Typographie | Peu de tailles, deux graisses, chiffres alignés ; pas de capitales espacées |
| Disposition | En reprise, ordre des sections conservé ; une action principale, une secondaire au plus |
| Détails | Rayons imbriqués cohérents ; survol et focus clavier visibles |
| Visuels | Montrent le produit ou quelque chose de vrai ; aucun remplissage décoratif |
| Mouvement | Seulement s'il explique ; rien en boucle |

## Interdits

- Inventer une fonction, un chiffre, un témoignage ou une donnée.
- En reprise, changer le nom, les fonctions ou le contenu du produit.
- Remplacer une décoration par une autre à la mode.
- Lancer une génération d'image payante sans accord.

**Épreuve finale :** si l'écran convenait aussi à un autre produit, la direction n'est pas assez marquée.

## Source

Adapté de [unslop](https://github.com/heydamir/unslop) de Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Version condensée et traduite, avec des ajouts propres à cette méthode. Les valeurs détaillées et les exemples sont dans le dépôt d'origine.
