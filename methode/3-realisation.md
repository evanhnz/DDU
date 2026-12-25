# 3. Réalisation

**Pourquoi :** Le projet doit rester utilisable après chaque lot, car la session peut s'arrêter à tout moment.

Pour chaque lot :

1. Lis l'état à jour et le code concerné.
2. Écris un essai qui **échoue**. Pour un défaut, reproduis-le d'abord.
3. Code le plus petit changement qui fait passer l'essai, dans le style existant.
4. Teste le comportement (action, puis résultat observé), pas le texte du code.
5. Vérifie et fais relire (`methode/4-verification.md`).
6. Mets à jour `projet/PLAN.md` et `projet/ETAT.md`, passe le socle, fais un commit qui contient le tout, pousse.

Une idée hors périmètre se note dans « Plus tard », sans être réalisée.

## Corriger un défaut

1. Pars de ce que l'utilisateur voit et remonte jusqu'au code qui décide le fait faux.
2. Corrige à cet endroit. Une réparation en aval ne rend pas une information jamais produite.
3. Cherche la même décision ailleurs (copies, branches parallèles) ; reproduis chaque cas avant de le corriger avec.
4. L'essai tire sa valeur attendue d'un fait indépendant, jamais de la fonction testée.
5. Retire ce que le correctif remplace : copies, solutions de repli, essais redondants.

Consigne la cause, les cas voisins contrôlés, la preuve et ce qui reste.

## Système réel inaccessible

Développe contre un simulateur qui reproduit son interface. Marque dans le code ce qui est supposé. Tiens dans `projet/A-OBTENIR.md` (modèle `modeles/A-OBTENIR.md`) la seule liste de ce qu'il faut relever ou recevoir. Un essai sur simulateur ne prouve rien du système réel : écris-le.

## Règles métier

Tiens-les dans un seul registre du code. Produis depuis ce registre la feuille qu'un expert humain valide, et contrôle qu'elle est à jour. La feuille ne se modifie pas à la main.

## Fichiers tiers

Un fichier repris d'ailleurs a une version figée, une provenance vérifiée et une empreinte enregistrée. Sa licence permet cet usage (fiche [13](13-securite.md)). La construction échoue si l'empreinte change.

## Écritures sensibles

Si le produit écrit dans un système qui compte : lecture seule par défaut, puis contrôle de cohérence, confirmation explicite de l'utilisateur et journal. Aucune écriture automatique sans ces étapes.
