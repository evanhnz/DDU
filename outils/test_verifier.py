"""Essais de verifier.py : chaque contrôle est vu vert, puis rouge.

Usage : python3 outils/test_verifier.py
"""
import shutil
import tempfile
import unittest
from pathlib import Path

import verifier

RACINE = Path(__file__).resolve().parent.parent

ETUDE = """# Étude : essai

- Résultat : répliquée

## Comportements

| N° | Comportement | Statut | Preuve | Comparaison |
|---|---|---|---|---|
| C1 | Arrondit | déduit | app.js:1 | conforme |

## Cas

| N° | Comportement | Type | Entrée | Résultat de l'original | D'où il vient | Résultat de la copie |
|---|---|---|---|---|---|---|
| 1 | C1 | limite | 3 | 5 | règle lue | 5 |
"""


class Verifier(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.racine = Path(dossier.name)
        shutil.copy(RACINE / "CLAUDE.md", self.racine)
        for nom in ("methode", "modeles", "outils"):
            shutil.copytree(RACINE / nom, self.racine / nom)

    def projet(self, taille="petit"):
        projet = self.racine / "projet"
        shutil.copytree(self.racine / "modeles", projet)
        self.remplacer("projet/CADRAGE.md", "À choisir : petit, moyen ou critique", taille.capitalize())
        self.remplacer("projet/PLAN.md", "États :", "| 1 | Essai | a.py | vert | à faire |\n\nÉtats :")
        self.remplacer("projet/ETAT.md", "- Mis à jour le :", "- Mis à jour le : 2026-01-01")
        self.remplacer("projet/ETAT.md", "- Prochaine action :", "- Prochaine action : lot 1")
        (projet / "etudes").mkdir()
        (projet / "etudes/essai.md").write_text(ETUDE, encoding="utf-8")

    def remplacer(self, nom, ancien, nouveau):
        fichier = self.racine / nom
        texte = fichier.read_text(encoding="utf-8")
        self.assertIn(ancien, texte)
        fichier.write_text(texte.replace(ancien, nouveau, 1), encoding="utf-8")

    def rouge(self, extrait, erreurs):
        self.assertTrue(any(extrait in e for e in erreurs), f"{extrait!r} absent de {erreurs}")

    def test_methode_verte(self):
        self.assertEqual(verifier.verifier_liens(self.racine), [])

    def test_liens_rouges(self):
        (self.racine / "methode/13-securite.md").unlink()
        (self.racine / "modeles/PANNES.md").unlink()
        erreurs = verifier.verifier_liens(self.racine)
        self.rouge("CLAUDE.md : `methode/13-securite.md` n'existe pas", erreurs)
        self.rouge("le lien 13-securite.md est rompu", erreurs)
        self.rouge("projet/PANNES.md n'a pas de modèle", erreurs)

    def test_projet_vert_pour_chaque_taille(self):
        for taille in verifier.DOCUMENTS:
            with self.subTest(taille):
                shutil.rmtree(self.racine / "projet", ignore_errors=True)
                self.projet(taille)
                self.assertEqual(verifier.verifier_projet(self.racine), [])

    def test_documents_selon_la_taille(self):
        self.projet("petit")
        (self.racine / "projet/REGLES.md").unlink()
        self.assertEqual(verifier.verifier_projet(self.racine), [])
        self.remplacer("projet/CADRAGE.md", "Petit", "Moyen")
        self.rouge("REGLES.md : absent", verifier.verifier_projet(self.racine))

    def test_taille_non_choisie(self):
        self.projet()
        self.remplacer("projet/CADRAGE.md", "Petit", "À choisir")
        self.rouge("taille à choisir", verifier.verifier_projet(self.racine))

    def test_modele_jamais_rempli_et_etat_vide(self):
        self.projet()
        shutil.copy(self.racine / "modeles/ETAT.md", self.racine / "projet/ETAT.md")
        erreurs = verifier.verifier_projet(self.racine)
        self.rouge("ETAT.md : modèle jamais rempli", erreurs)
        self.rouge("« Prochaine action » est vide", erreurs)

    def test_fausse_replication(self):
        sabotages = [
            ("| déduit |", "| inconnu |", "est inconnu"),
            ("| déduit |", "| sûr |", "statut « sûr » inconnu"),
            ("| app.js:1 |", "|  |", "déduit sans preuve"),
            ("| conforme |", "|  |", "« non comparé »"),
            ("| conforme |", "| écart à corriger |", "écart à corriger"),
            ("| 1 | C1 |", "| 1 | C2 |", "n'a aucun cas"),
            ("| règle lue | 5 |", "| règle lue |  |", "n'a pas tous ses résultats"),
            ("| limite |", "| divers |", "type « divers » inconnu"),
            ("répliquée", "parfaite", "résultat « parfaite » inconnu"),
        ]
        self.projet()
        for ancien, nouveau, attendu in sabotages:
            with self.subTest(attendu):
                (self.racine / "projet/etudes/essai.md").write_text(ETUDE, encoding="utf-8")
                self.remplacer("projet/etudes/essai.md", ancien, nouveau)
                self.rouge(attendu, verifier.verifier_projet(self.racine))

    def test_code_de_sortie(self):
        self.assertEqual(verifier.main([str(self.racine)]), 0)
        (self.racine / "methode/0-principes.md").unlink()
        self.assertEqual(verifier.main([str(self.racine)]), 1)


if __name__ == "__main__":
    unittest.main()
