# DDU

Méthode de travail pour un agent IA chargé de développer un projet.

## Utilisation

1. Copiez `CLAUDE.md`, `methode/` et `modeles/` dans le dépôt du projet. Si un `CLAUDE.md` existe déjà, fusionnez les deux.
2. Décrivez à l'agent le projet à réaliser.
3. L'agent lit `CLAUDE.md`, puis crée dans `projet/` ses documents de suivi à partir des modèles.

## Contenu

| Chemin | Rôle |
|---|---|
| `CLAUDE.md` | Point d'entrée et règles permanentes |
| `methode/1-cadrage.md` | Comprendre le besoin |
| `methode/2-planification.md` | Découper le travail |
| `methode/3-realisation.md` | Développer par incréments |
| `methode/4-verification.md` | Prouver que cela fonctionne |
| `methode/5-livraison.md` | Livrer et rendre compte |
| `methode/6-reprise.md` | S'interrompre et reprendre |
| `modeles/` | Modèles des documents de suivi |
