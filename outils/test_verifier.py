"""Essais de verifier.py : chaque contrôle est vu vert, puis rouge.

Usage : python3 outils/test_verifier.py
"""
import sys

sys.dont_write_bytecode = True

import contextlib
import io
import shutil
import tempfile
import unicodedata
import unittest
from pathlib import Path

import verifier

RACINE = Path(__file__).resolve().parent.parent

MODELE = (RACINE / "modeles/ETUDE.md").read_text(encoding="utf-8")


def completer(texte, *paires):
    for ancien, nouveau in paires:
        if ancien not in texte:
            raise AssertionError(f"{ancien!r} absent")
        texte = texte.replace(ancien, nouveau, 1)
    return texte


# L'étude d'essai part du vrai modèle : ses consignes doivent rester lisibles.
ETUDE = completer(
    MODELE,
    ("- Application et version :", "- Application et version : Exemple 1.0"),
    ("- Empreinte SHA-256 du fichier étudié :", "- Empreinte SHA-256 du fichier étudié : sans objet, application en ligne"),
    ("- Droit d'étudier (source, licence, accord) :", "- Droit d'étudier (source, licence, accord) : oui du propriétaire, 2026-01-01"),
    ("- Voie :", "- Voie : exécution autorisée"),
    ("- Résultat : en cours", "- Résultat : répliquée"),
    ("|---|---|---|---|---|\n", """|---|---|---|---|---|
| C1 | Arrondit | observé | cas 1 | conforme |
| C2 | Refuse le texte | observé | cas 2 | conforme |
"""),
    ("|---|---|---|---|---|---|---|\n", """|---|---|---|---|---|---|---|
| 1 | C1 | normal | 3 | 5 | exécution | 5 |
| 2 | C2 | refusé | -1 | refus | exécution | refus |
| 3 | C2 | malformé | abc | refus | exécution | refus |
| 4 | C1 | limite | 5 | 5 | exécution | 5 |
"""),
)


class Verifier(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.racine = Path(dossier.name)
        shutil.copy(RACINE / "CLAUDE.md", self.racine)
        for nom in ("methode", "modeles"):
            shutil.copytree(RACINE / nom, self.racine / nom)

    def ecrire(self, nom, texte):
        fichier = self.racine / nom
        fichier.parent.mkdir(parents=True, exist_ok=True)
        fichier.write_text(texte, encoding="utf-8")

    def remplacer(self, nom, *paires):
        texte = (self.racine / nom).read_text(encoding="utf-8")
        for ancien, nouveau in paires:
            self.assertIn(ancien, texte)
            texte = texte.replace(ancien, nouveau, 1)
        self.ecrire(nom, texte)

    def projet(self, taille="petit", phase="réalisation"):
        shutil.rmtree(self.racine / "projet", ignore_errors=True)
        for nom in verifier.DOCUMENTS[taille]:
            modele = (self.racine / "modeles" / nom).read_text(encoding="utf-8")
            self.ecrire(f"projet/{nom}", modele + "\nRien à ce jour.\n")
        self.remplacer("projet/CADRAGE.md",
                       ("Quel problème, pour qui, en trois phrases au plus.", "Noter des durées."),
                       ("| N° | Exigence | Critère vérifiable | Lot | Preuve |\n|---|---|---|---|---|",
                        "| N° | Exigence | Critère vérifiable | Lot | Preuve |\n|---|---|---|---|---|\n| E1 | Saisir | 3 rend 5 | 1 | essai 1 |"),
                       ("À choisir : petit, moyen ou critique", taille.capitalize()))
        self.remplacer("projet/PLAN.md", ("|---|---|---|---|---|---|", "|---|---|---|---|---|---|\n| 1 | Saisir | lot-1 | a.py | vert | à faire |"))
        if taille == "critique":
            self.remplacer("projet/PANNES.md", ("|---|---|---|---|---|---|---|", "|---|---|---|---|---|---|---|\n| 1 | Capteur | arrêt | alarme | coupé | essai 2 | vert |"))
        self.remplacer("projet/ETAT.md", ("- Phase :", f"- Phase : {phase}"),
                       ("- Mis à jour le :", "- Mis à jour le : 2026-01-01"),
                       ("- Prochaine action :", "- Prochaine action : lot 1"))
        self.ecrire("projet/etudes/essai.md", ETUDE)

    def vert(self):
        self.assertEqual(verifier.verifier_projet(self.racine), [])

    def rouge(self, extrait, erreurs=None):
        erreurs = verifier.verifier_projet(self.racine) if erreurs is None else erreurs
        self.assertTrue(any(extrait in e for e in erreurs), f"{extrait!r} absent de {erreurs}")

    def lancer(self):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            code = verifier.main([str(self.racine)])
        return code, sortie.getvalue()

    def test_liens(self):
        self.assertEqual(verifier.verifier_liens(self.racine), [])
        (self.racine / "methode/13-securite.md").unlink()
        (self.racine / "modeles/PANNES.md").unlink()
        erreurs = verifier.verifier_liens(self.racine)
        self.rouge("CLAUDE.md : `methode/13-securite.md` n'existe pas", erreurs)
        self.rouge("le lien 13-securite.md est rompu", erreurs)
        self.rouge("projet/PANNES.md n'a pas de modèle", erreurs)

    def test_consignes_fusionnees_avec_celles_du_projet(self):
        self.ecrire("docs/a b.md", "x")
        self.remplacer("CLAUDE.md", ("# Consignes de l'agent",
                       "# Consignes\n`outils/build.py:12` `methode/0-principes.md:3` [a](docs/a%20b.md) [b](/docs/a%20b.md) `projet/API.md`"))
        self.assertEqual(verifier.verifier_liens(self.racine), [])

    def test_vert_pour_chaque_taille_et_phase(self):
        for taille in verifier.DOCUMENTS:
            for phase in verifier.PHASES:
                with self.subTest(taille=taille, phase=phase):
                    self.projet(taille, phase)
                    self.vert()

    def test_cadrage_en_cours(self):
        self.projet(phase="cadrage")
        (self.racine / "projet/PLAN.md").unlink()
        self.remplacer("projet/CADRAGE.md", ("Petit", "À choisir"))
        self.vert()
        self.remplacer("projet/ETAT.md", ("Phase : cadrage", "Phase : réalisation"))
        self.rouge("PLAN.md : absent")
        self.rouge("une seule taille")
        self.remplacer("projet/ETAT.md", ("Phase : réalisation", "Phase : bientôt"))
        self.rouge("phase « bientôt » inconnue")

    def test_documents_selon_la_taille(self):
        self.projet("petit")
        self.remplacer("projet/CADRAGE.md", ("Petit", "Moyen"))
        self.rouge("REGLES.md : absent")

    def test_ecritures_de_la_taille(self):
        for texte, attendue in [("**Petit**", "petit"), ("Taille : moyen.", "moyen"), ("Critique (argent)", "critique"), ("Moyenne", "moyen"),
                                ("Petit ou moyen, à voir", None), ("Petit, moyen ou critique", None), ("", None)]:
            with self.subTest(texte):
                self.assertEqual(verifier.taille_du_projet(f"## Taille du projet\n{texte}\n"), attendue)

    def test_documents_vides(self):
        self.projet("critique")
        for nom in verifier.DOCUMENTS["critique"]:
            with self.subTest(nom):
                garde = (self.racine / "projet" / nom).read_text(encoding="utf-8")
                self.ecrire(f"projet/{nom}", "")
                self.rouge(f"{nom} : jamais rempli")
                shutil.copy(self.racine / "modeles" / nom, self.racine / "projet" / nom)
                self.rouge(f"{nom} : jamais rempli")
                self.ecrire(f"projet/{nom}", garde)
        self.vert()

    def test_modele_d_etude_neuf(self):
        self.projet(phase="cadrage")
        self.ecrire("projet/etudes/essai.md", MODELE)
        self.vert()

    def test_plan_et_pannes_creux(self):
        self.projet("critique")
        for nom in ("PLAN.md", "PANNES.md"):
            self.ecrire(f"projet/{nom}", "Rien à ce jour.\n")
            self.rouge(f"{nom} : aucune ligne remplie")

    def test_systeme_visuel_a_moitie_rempli(self):
        self.projet()
        shutil.copy(self.racine / "modeles/DESIGN.md", self.racine)
        self.rouge("« À remplir » restants")
        self.ecrire("DESIGN.md", "# Système visuel")
        self.vert()

    def test_lot_commence_pendant_le_cadrage(self):
        self.projet(phase="cadrage")
        self.remplacer("projet/PLAN.md", ("| à faire |", "| en cours |"))
        self.rouge("un lot est commencé")

    def test_cadrage_presque_vide(self):
        self.projet()
        shutil.copy(self.racine / "modeles/CADRAGE.md", self.racine / "projet/CADRAGE.md")
        self.remplacer("projet/CADRAGE.md", ("À choisir : petit, moyen ou critique", "Petit"))
        self.rouge("« But » n'est pas rempli")
        self.rouge("aucune exigence")

    def test_etat_vide(self):
        self.projet()
        self.remplacer("projet/ETAT.md", ("lot 1", ""))
        self.rouge("« Prochaine action » est vide")

    def test_tracabilite_critique_a_la_livraison(self):
        self.projet("critique", "livraison")
        self.remplacer("projet/CADRAGE.md", ("| 1 | essai 1 |", "| 1 |  |"))
        self.rouge("exigence E1 sans")

    def test_etude_annoncee_absente(self):
        self.projet()
        self.remplacer("projet/CADRAGE.md", ("| Application | Fonction à reprendre | Droit d'usage | Étude |\n|---|---|---|---|",
                       "| Application | Fonction à reprendre | Droit d'usage | Étude |\n|---|---|---|---|\n| X | Y | oui | `projet/etudes/autre.md` |"))
        self.rouge("etudes/autre.md : annoncée")

    def test_fausses_replications(self):
        sabotages = [
            ("| 5 | exécution | 5 |", "| 5 | exécution | 99 |", "sans écart voulu"),
            ("| 5 | exécution | 5 |", "| inconnu | exécution | 5 |", "n'a pas tous ses résultats"),
            ("| 5 | exécution | 5 |", "| 5 | exécution | - |", "n'a pas tous ses résultats"),
            ("| 5 | exécution | 5 |", "| 5 | notre code | 5 |", "origine « notre code » refusée"),
            ("| 5 | exécution | 5 |", "| 5 | règle lue | 5 |", "répliquée sans exécution"),
            ("| 5 | exécution | 5 |", "| 5 | documentation | 5 |", "répliquée sans exécution"),
            ("| 5 | exécution | 5 |", "| OK | exécution | ok |", "sans écart voulu"),
            ("| 5 | exécution | 5 |", "| 5. | exécution | 5 |", "sans écart voulu"),
            ("| 1 | C1 | normal | 3 |", "| 1 | C1 | normal | sans objet |", "« sans objet » sans raison"),
            ("| 4 | C1 | limite | 5 | 5 | exécution | 5 |", "| 4 |  | limite | 5 | 5 | exécution | 99 |", "ne vise aucun comportement"),
            ("| cas 1 | conforme |", "| cas 1 | conforme, sauf les négatifs |", "comparaison « conforme, sauf les négatifs » inconnue"),
            ("- Résultat : répliquée", "- Résultat : répliquée (en partie)", "résultat « répliquée (en partie) » inconnu"),
            ("| 1 | C1 |", "| 1 | C1, C9 |", "le comportement C9 n'existe pas"),
            ("| 5 | exécution | 5 |", "| 5 | 5 |", "7 colonnes attendues"),
            ("| observé | cas 1 |", "| observé | ? |", "observé sans preuve"),
            ("| observé | cas 1 |", "| inconnu | cas 1 |", "est inconnu"),
            ("| observé | cas 1 |", "| sûr | cas 1 |", "statut « sûr » inconnu"),
            ("| conforme |", "|  |", "« non comparé »"),
            ("| conforme |", "| écart à corriger |", "écart à corriger"),
            ("| 1 | C1 | normal |", "| 1 | C1 | limite |", "sans cas normal"),
            ("| 1 | C1 | normal |", "| 1 | C1 | divers |", "type « divers » inconnu"),
            ("- Voie : exécution autorisée", "- Voie :", "« Voie » est vide"),
            ("- Droit d'étudier (source, licence, accord) : oui du propriétaire, 2026-01-01",
             "- Droit d'étudier (source, licence, accord) :", "« Droit d'étudier » est vide"),
            ("Résultat : répliquée", "Résultat : parfaite", "résultat « parfaite » inconnu"),
            ("cas 2 | conforme |", "cas 2 | conforme |\nC3 | Limite | inconnu |  | non comparé", "comportement C3 est inconnu"),
            ("cas 2 | conforme |", "cas 2 | conforme |\n| C3 | Limite | inconnu |  | non comparé |\n|---|---|---|---|---|", "comportement C3 est inconnu"),
            ("cas 2 | conforme |", "cas 2 | conforme |\n\n| C3 | Limite | inconnu |  | non comparé |", "comportement C3 est inconnu"),
            ("cas 2 | conforme |", "cas 2 | conforme |\n| C3 | Seuil | déduit | a.js:1 | conforme |", "C3 n'a aucun cas"),
        ]
        self.projet()
        for ancien, nouveau, attendu in sabotages:
            with self.subTest(nouveau):
                self.ecrire("projet/etudes/essai.md", ETUDE)
                self.remplacer("projet/etudes/essai.md", (ancien, nouveau))
                self.rouge(attendu)

    def test_ecritures_acceptees(self):
        variantes = [
            ("Résultat : répliquée", "**Résultat** : **Répliquée**."),
            ("Résultat : répliquée", "**Résultat :** `répliquée`"),
            ("Droit d'étudier", "Droit d’étudier"),
            ("| observé | cas 1 | conforme |", "| observé (deux fois) | cas 1 | conforme |"),
            ("| 5 | exécution | 5 |", '| "-" | exécution (à la main) | "-" |'),
            ("| 1 | C1 | normal |", "| 1 | C1/C2 | normal |"),
            ("| 1 | C1 | normal |", "| 1 | C1-C2 | normal |"),
            ("| 2 | C2 | refusé | -1 | refus | exécution | refus |", "| 2 |  | refusé | sans objet : rien n'est refusé |  |  |  |"),
        ]
        self.projet()
        for ancien, nouveau in variantes:
            with self.subTest(nouveau):
                self.ecrire("projet/etudes/essai.md", ETUDE)
                self.remplacer("projet/etudes/essai.md", (ancien, nouveau))
                self.vert()
        self.ecrire("projet/etudes/essai.md", unicodedata.normalize("NFD", ETUDE))
        self.ecrire("projet/etudes/README.md", "# Études")
        self.vert()

    def test_ecart_voulu_et_lecture(self):
        self.projet()
        self.remplacer("projet/etudes/essai.md", ("| cas 1 | conforme |", "| cas 1 | écart voulu |"),
                       ("| 5 | exécution | 5 |", "| 5 | exécution | 3 |"))
        self.vert()
        self.remplacer("projet/etudes/essai.md", ("| 1 | C1 |", "| 1 | C1, C2 |"))
        self.rouge("sans écart voulu")
        self.ecrire("projet/etudes/essai.md",
                    ETUDE.replace("| exécution |", "| description de l'humain |").replace("Résultat : répliquée", "Résultat : répliquée sans exécution"))
        self.vert()

    def test_etude_dans_un_sous_dossier(self):
        self.projet()
        self.ecrire("projet/etudes/lot/b.md", ETUDE.replace("| conforme |", "|  |"))
        self.rouge("etudes/lot/b.md")

    def test_sortie(self):
        code, sortie = self.lancer()
        self.assertEqual(code, 0)
        self.assertIn("NON MESURABLE  projet", sortie)
        self.assertNotIn("VERT  projet", sortie)
        self.projet()
        code, sortie = self.lancer()
        self.assertEqual(code, 0)
        self.assertIn("VERT  projet", sortie)
        (self.racine / "projet/etudes/latin.md").write_bytes("étude".encode("latin-1"))
        code, sortie = self.lancer()
        self.assertEqual(code, 1)
        self.assertIn("pas en UTF-8", sortie)

    def test_dossier_mal_ecrit(self):
        (self.racine / "Projet").mkdir()
        if (self.racine / "projet").exists():
            self.skipTest("système insensible à la casse")
        code, sortie = self.lancer()
        self.assertEqual(code, 1)
        self.assertIn("renomme ce dossier", sortie)


if __name__ == "__main__":
    unittest.main()
