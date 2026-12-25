# DDU

Jeu de consignes destiné à une IA chargée de développer un projet. En le lisant, elle doit s'approprier la méthode, raisons comprises.

**Si tu es cette IA :** commence par `CLAUDE.md`.

> Un humain fixe le but et les limites. Des agents conçoivent, réalisent, écrivent tout dans le dépôt et prouvent ce qu'ils annoncent.

## Utilisation

1. Copiez `CLAUDE.md`, `methode/`, `modeles/` et `outils/` dans le dépôt du projet. Si un `CLAUDE.md` existe déjà, fusionnez les deux. Ajoutez `.env` et `__pycache__/` au `.gitignore` du projet.
2. Décrivez le but, les utilisateurs, la première version, les principes intangibles et la taille du projet.
3. L'agent lit `CLAUDE.md`, puis crée dans `projet/` ses documents de suivi à partir des modèles.
4. `python3 outils/verifier.py` contrôle les liens de la méthode et les documents de suivi.
5. Avec Claude Code, copiez `modeles/claude-settings.json` vers `.claude/settings.json` (ou fusionnez les deux). `outils/garde.py` refuse alors la réécriture de l'historique publié, et vous demande votre accord avant une publication, une mise en production, une destruction ou un secret commité. Il faut Python 3 et Claude Code 2.1.295 ou plus récent.
6. Avec un autre agent, appelez au moins `python3 outils/garde.py --commit` depuis `.git/hooks/pre-commit`, pour bloquer les secrets.
7. Sur GitHub, copiez `.github/workflows/controle.yml` pour relancer ces contrôles à chaque envoi.

## Contenu

| Chemin | Rôle |
|---|---|
| `CLAUDE.md` | Point d'entrée et règles permanentes |
| `methode/0-principes.md` | Comprendre pourquoi, trancher les cas non prévus |
| `methode/1-cadrage.md` | Fixer ce qu'il faut construire |
| `methode/2-planification.md` | Découper en lots |
| `methode/3-realisation.md` | Réaliser un lot |
| `methode/4-verification.md` | Prouver et faire relire |
| `methode/5-livraison.md` | Livrer, rendre compte, maintenir |
| `methode/6-reprise.md` | S'interrompre et reprendre |
| `methode/7-agents.md` | Travailler à plusieurs agents |
| `methode/8-cas.md`, `methode/8-reponses.md` | Épreuve pour vérifier sa compréhension, et son corrigé |
| `methode/9-exploration.md` | Explorer un code vaste avec un graphe (Graphify) |
| `methode/10-interface.md` | Créer ou reprendre une interface (adapté de unslop, CC BY 4.0) |
| `methode/11-ux.md` | Référentiel UX : règles vérifiables, seuils, points à trancher |
| `methode/12-repliquer.md` | Répliquer une fonction d'une autre application (avec REA) |
| `methode/13-securite.md` | Sécurité, dépendances et licences |
| `methode/14-systeme-visuel.md` | Fixer l'apparence dans `DESIGN.md` (format de Google Labs, exemples de awesome-design-md) |
| `methode/ux/` | Référentiel UX complet : 866 règles, sources, tableau CSV |
| `modeles/` | Modèles des documents de suivi |
| `outils/verifier.py` | Contrôle des liens et des documents ; essais dans `outils/test_verifier.py` |
| `outils/garde.py` | Garde-fou sur les commandes ; essais dans `outils/test_garde.py` |
| `.github/workflows/controle.yml` | Contrôle automatique à chaque envoi |

## Licence

DDU est sous [licence MIT](LICENSE), sauf `methode/10-interface.md`, adapté de [unslop](https://github.com/heydamir/unslop) et diffusé sous [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). En copiant DDU dans un projet, gardez le texte de la licence, par exemple sous `methode/LICENSE`, et le crédit de cette fiche.
