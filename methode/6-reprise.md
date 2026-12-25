# 6. Interruption et reprise

**Pourquoi :** La session suivante ne sait que ce que le dépôt contient.

Une session peut s'arrêter à tout moment. Le dépôt doit suffire à la reprendre à froid.

## Pendant le travail

- Mets `projet/ETAT.md` à jour après chaque lot.
- Écris toute question en attente dans `projet/QUESTIONS.md`.
- Pousse chaque commit : un travail non poussé peut être perdu. Si l'envoi est impossible, écris-le dans `ETAT.md` et dis-le à l'humain.

## À la reprise

1. Lis `ETAT.md`, `CADRAGE.md`, `PLAN.md`, `REGLES.md` et `QUESTIONS.md` s'ils existent, les dernières entrées de `DECISIONS.md`, puis `git status` et `git log`.
2. Une question a reçu sa réponse : consigne la décision, puis retire la question.
3. Si le dépôt contredit un document, le dépôt fait foi pour l'état du code : corrige le document.
4. Relance les tests avant d'ajouter du code.
5. Donne un état des lieux court, puis reprends à la prochaine action.

## Décisions

`projet/DECISIONS.md` est le journal daté. `projet/REGLES.md` contient les règles en vigueur, courtes, une par sujet ; un petit projet peut s'en passer tant que le journal se lit d'un coup. Au moment de décider, liste les documents et le code touchés, puis mets-les à jour.
