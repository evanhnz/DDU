# 3. Réalisation

**Pourquoi :** Le projet doit rester utilisable après chaque lot, car la session peut s'arrêter à tout moment.

Pour chaque lot :

1. Lis l'état à jour et le code concerné.
2. Écris un essai qui **échoue**. Pour un défaut, reproduis-le d'abord.
3. Code le plus petit changement qui fait passer l'essai, dans le style existant.
4. Teste le comportement (action, puis résultat observé), pas le texte du code.
5. Vérifie et fais relire (`methode/4-verification.md`).
6. Fais un commit, passe le socle, pousse, mets à jour `projet/PLAN.md` et `projet/ETAT.md`.

Une idée hors périmètre se note dans « Plus tard », sans être réalisée.

## Système réel inaccessible

Développe contre un simulateur qui reproduit son interface. Marque dans le code ce qui est supposé. Tiens dans `projet/A-OBTENIR.md` (modèle `modeles/A-OBTENIR.md`) la seule liste de ce qu'il faut relever ou recevoir. Un essai sur simulateur ne prouve rien du système réel : écris-le.

## Règles métier

Tiens-les dans un seul registre du code. Produis depuis ce registre la feuille qu'un expert humain valide, et contrôle qu'elle est à jour. La feuille ne se modifie pas à la main.

## Fichiers tiers

Un fichier repris d'ailleurs a une version figée, une provenance vérifiée et une empreinte enregistrée. La construction échoue si l'empreinte change.

## Écritures sensibles

Si le produit écrit dans un système qui compte : lecture seule par défaut, puis contrôle de cohérence, confirmation explicite de l'utilisateur et journal. Aucune écriture automatique sans ces étapes.
