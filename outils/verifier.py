#!/usr/bin/env python3
"""Contrôle les liens de la méthode et les documents obligatoires du projet.

Usage : python3 outils/verifier.py [racine du dépôt]
Code de sortie : 0 si rien n'est rouge, 1 sinon.
"""
import re
import sys
from pathlib import Path

PETIT = ["CADRAGE.md", "PLAN.md", "ETAT.md", "DECISIONS.md"]
MOYEN = PETIT + ["REGLES.md", "HYPOTHESES.md", "LECONS.md"]
DOCUMENTS = {"petit": PETIT, "moyen": MOYEN, "critique": MOYEN + ["PANNES.md"]}
A_REMPLIR = ("CADRAGE.md", "PLAN.md", "ETAT.md")

RESULTATS = {"en cours", "répliquée", "répliquée en partie", "abandonnée"}
STATUTS = {"observé", "déduit", "supposé", "inconnu"}
COMPARAISONS = {"conforme", "écart voulu", "écart à corriger", "non comparé"}
TYPES = {"normal", "refusé", "malformé", "limite", "interrompu"}

CHEMIN = re.compile(r"`((?:methode|modeles|outils)/[^`\s<>*…]*)`")
LIEN = re.compile(r"\]\((?!https?:|mailto:|#)([^)#\s]+)")
PROJET = re.compile(r"projet/([A-Z][A-Z-]*\.md)")


def lire(fichier):
    return fichier.read_text(encoding="utf-8")


def verifier_liens(racine):
    """Chaque chemin cité par la méthode existe, chaque document a son modèle."""
    erreurs = []
    fiches = sorted((racine / "methode").glob("*.md"))
    if not fiches:
        return ["methode/ : aucune fiche trouvée"]
    for fichier in [racine / "CLAUDE.md", *fiches]:
        if not fichier.is_file():
            erreurs.append(f"{fichier.name} : absent")
            continue
        nom, texte = fichier.relative_to(racine), lire(fichier)
        for chemin in sorted(set(CHEMIN.findall(texte))):
            if not (racine / chemin).exists():
                erreurs.append(f"{nom} : `{chemin}` n'existe pas")
        for lien in sorted(set(LIEN.findall(texte))):
            if not (fichier.parent / lien).exists():
                erreurs.append(f"{nom} : le lien {lien} est rompu")
        for document in sorted(set(PROJET.findall(texte))):
            if not (racine / "modeles" / document).is_file():
                erreurs.append(f"{nom} : projet/{document} n'a pas de modèle")
    return erreurs


def taille_du_projet(cadrage):
    trouve = re.search(r"^## Taille du projet\s*\n+\s*(\w+)", cadrage, re.M)
    mot = trouve.group(1).lower() if trouve else ""
    return mot if mot in DOCUMENTS else None


def champ(texte, nom):
    trouve = re.search(rf"^- {re.escape(nom)}[ \t]*:[ \t]*(.*)$", texte, re.M)
    return trouve.group(1).strip() if trouve else ""


def tableau(texte, titre):
    """Lignes du tableau placé sous un titre de niveau 2, sans son en-tête."""
    trouve = re.search(rf"^## {re.escape(titre)}\s*$(.*?)(?=^## |\Z)", texte, re.M | re.S)
    lignes = [l.strip() for l in (trouve.group(1) if trouve else "").splitlines()]
    lignes = [l for l in lignes if l.startswith("|")][2:]
    # Une barre échappée (\|) appartient à la cellule.
    return [[c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]] for l in lignes]


def verifier_etude(fichier, nom):
    texte, erreurs = lire(fichier), []
    resultat = champ(texte, "Résultat").lower().rstrip(".")
    if resultat not in RESULTATS:
        erreurs.append(f"{nom} : résultat « {resultat} » inconnu")
    comportements, cas = tableau(texte, "Comportements"), tableau(texte, "Cas")
    for ligne in comportements:
        if len(ligne) != 5:
            erreurs.append(f"{nom} : comportement {ligne[:1]} : 5 colonnes attendues")
            continue
        numero, _, statut, preuve, comparaison = ligne
        statut, comparaison = statut.lower(), comparaison.lower()
        if statut not in STATUTS:
            erreurs.append(f"{nom} : comportement {numero} : statut « {statut} » inconnu")
        if statut in ("observé", "déduit") and not preuve:
            erreurs.append(f"{nom} : comportement {numero} : {statut} sans preuve")
        if comparaison and comparaison not in COMPARAISONS:
            erreurs.append(f"{nom} : comportement {numero} : comparaison « {comparaison} » inconnue")
        if resultat == "répliquée":
            if statut in ("supposé", "inconnu"):
                erreurs.append(f"{nom} : répliquée, mais le comportement {numero} est {statut}")
            if comparaison not in ("conforme", "écart voulu"):
                erreurs.append(f"{nom} : répliquée, mais le comportement {numero} est « {comparaison or 'non comparé'} »")
            if not any(numero in re.split(r"[\s,;]+", c[1]) for c in cas if len(c) == 7):
                erreurs.append(f"{nom} : répliquée, mais le comportement {numero} n'a aucun cas")
    if resultat == "répliquée" and not comportements:
        erreurs.append(f"{nom} : répliquée sans aucun comportement")
    for ligne in cas:
        if len(ligne) != 7:
            erreurs.append(f"{nom} : cas {ligne[:1]} : 7 colonnes attendues")
            continue
        if ligne[2].lower() not in TYPES:
            erreurs.append(f"{nom} : cas {ligne[0]} : type « {ligne[2]} » inconnu")
        if resultat == "répliquée" and not (ligne[4] and ligne[5] and ligne[6]):
            erreurs.append(f"{nom} : répliquée, mais le cas {ligne[0]} n'a pas tous ses résultats")
    return erreurs


def verifier_projet(racine):
    projet, erreurs = racine / "projet", []
    cadrage = projet / "CADRAGE.md"
    if not cadrage.is_file():
        return ["projet/CADRAGE.md : absent"]
    taille = taille_du_projet(lire(cadrage))
    if taille is None:
        erreurs.append("projet/CADRAGE.md : taille à choisir (petit, moyen ou critique)")
    for nom in DOCUMENTS[taille or "petit"]:
        document, modele = projet / nom, racine / "modeles" / nom
        if not document.is_file():
            erreurs.append(f"projet/{nom} : absent, obligatoire pour un projet {taille or 'petit'}")
        elif nom in A_REMPLIR and modele.is_file() and lire(document).strip() == lire(modele).strip():
            erreurs.append(f"projet/{nom} : modèle jamais rempli")
    etat = projet / "ETAT.md"
    if etat.is_file():
        for nom in ("Mis à jour le", "Prochaine action"):
            if not champ(lire(etat), nom):
                erreurs.append(f"projet/ETAT.md : « {nom} » est vide")
    for etude in sorted((projet / "etudes").glob("*.md")):
        erreurs += verifier_etude(etude, etude.relative_to(racine))
    return erreurs


def main(arguments):
    racine = Path(arguments[0] if arguments else Path(__file__).parent.parent).resolve()
    erreurs = verifier_liens(racine)
    if (racine / "projet").is_dir():
        erreurs += verifier_projet(racine)
    else:
        print("NON MESURABLE  documents du projet : pas de dossier projet/")
    for erreur in erreurs:
        print(f"ROUGE  {erreur}")
    print(f"{len(erreurs)} rouge(s)" if erreurs else "VERT  contrôles passés")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
