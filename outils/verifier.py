#!/usr/bin/env python3
"""Contrôle les liens de la méthode et les documents de suivi du projet.

Usage : python3 outils/verifier.py [racine du dépôt]
Code de sortie : 0 si rien n'est rouge, 1 sinon. Le « non mesurable » est
annoncé à part : il n'est ni vert ni rouge.

Le script contrôle la forme et la cohérence des documents. Il ne sait pas si
ce qu'ils affirment est vrai : c'est le rôle du relecteur.
"""
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

PHASES = ["cadrage", "planification", "réalisation", "livraison"]
DEPART = ["CADRAGE.md", "ETAT.md", "DECISIONS.md"]
PETIT = DEPART + ["PLAN.md"]
MOYEN = PETIT + ["REGLES.md", "HYPOTHESES.md", "LECONS.md"]
DOCUMENTS = {"petit": PETIT, "moyen": MOYEN, "critique": MOYEN + ["PANNES.md"]}

FINIS = {"répliquée", "répliquée sans exécution"}
RESULTATS = FINIS | {"en cours", "répliquée en partie", "abandonnée"}
STATUTS = {"observé", "déduit", "supposé", "inconnu"}
COMPARAISONS = {"conforme", "écart voulu", "écart à corriger", "non comparé"}
TYPES = {"normal", "refusé", "malformé", "limite", "interrompu"}
TYPES_EXIGES = ["normal", "refusé", "malformé", "limite"]
ORIGINES = {"exécution", "documentation", "description de l'humain", "règle lue"}
SANS_RESERVE = FINIS | {"conforme"}
VIDES = {"", "?", "-", "–", "—", "…", "...", "inconnu", "non comparé", "non vérifié", "à faire"}
ENTETE = ["Application et version", "Empreinte SHA-256 du fichier étudié", "Droit d'étudier", "Voie"]

CHEMIN = re.compile(r"`((?:methode|modeles)/[^`\s<>*…]*)`")
LIEN = re.compile(r"\]\((?!https?:|mailto:|#)([^)#\s]+)")
PROJET = re.compile(r"projet/([A-Z][A-Z-]*\.md)")


def lire(fichier):
    texte = unicodedata.normalize("NFC", fichier.read_text(encoding="utf-8-sig"))
    return texte.replace("’", "'")


def valeur(texte):
    """Texte utile d'une cellule ou d'un champ : sans gras, code ni point final."""
    return re.sub(r"^[\s*_`]+|[\s*_`.]+$", "", texte).lower()


def terme(texte, admis):
    """Le terme admis en tête de cellule, une précision pouvant suivre :
    « règle lue (app.js:3) ». Sinon, le texte tel quel. Un succès n'admet
    aucune réserve : « conforme, sauf… » n'est pas « conforme »."""
    texte = valeur(texte)
    for mot in set(admis) - SANS_RESERVE:
        if re.match(rf"{re.escape(mot)}\s*(?:[(:,;].*)?$", texte):
            return mot
    return texte


def vide(texte):
    return valeur(texte) in VIDES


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
            if not (racine / re.sub(r":\d+$", "", chemin)).exists():
                erreurs.append(f"{nom} : `{chemin}` n'existe pas")
        for lien in sorted(set(LIEN.findall(texte))):
            cible = unquote(lien)
            base = racine if cible.startswith("/") else fichier.parent
            if not (base / cible.lstrip("/")).exists():
                erreurs.append(f"{nom} : le lien {lien} est rompu")
        if fichier in fiches:
            for document in sorted(set(PROJET.findall(texte))):
                if not (racine / "modeles" / document).is_file():
                    erreurs.append(f"{nom} : projet/{document} n'a pas de modèle")
    return erreurs


def section(texte, titre):
    trouve = re.search(rf"^##[ \t]+{re.escape(titre)}[ \t]*$(.*?)(?=^##[ \t]|\Z)", texte, re.M | re.S)
    return trouve.group(1).strip() if trouve else ""


def champ(texte, nom):
    trouve = re.search(rf"^[-*][ \t]+\**{re.escape(nom)}[^:\n]*:\**[ \t]*(.*)$", texte, re.M)
    return trouve.group(1).strip() if trouve else ""


def lignes_de_tableau(texte):
    """Lignes des tableaux, sans en-tête ni trait de séparation.

    Les barres au bord sont facultatives en Markdown ; une barre échappée
    appartient à la cellule. Une phrase qui contient une barre n'est pas un
    tableau, mais une ligne isolée qui commence par une barre est gardée :
    l'ignorer cacherait un fait.
    """
    resultat = []
    for bloc in re.split(r"\n[ \t]*\n", texte):
        lignes = [l.strip() for l in bloc.splitlines() if "|" in l]
        cellules = []
        for ligne in lignes:
            ligne = re.sub(r"(?<!\\)\|$", "", ligne[1:] if ligne.startswith("|") else ligne)
            cellules.append([c.strip() for c in re.split(r"(?<!\\)\|", ligne)])
        if len(cellules) > 1 and all(re.fullmatch(r":?-+:?", c) for c in cellules[1]):
            resultat += cellules[2:]
        else:
            resultat += [c for l, c in zip(lignes, cellules) if l.startswith("|")]
    return resultat


def tableau(texte, titre):
    return lignes_de_tableau(section(texte, titre))


def numeros(cellule):
    """« C1, C2 », « C1/C2 » et « C1-C3 » désignent des comportements."""
    trouves = set()
    for morceau in re.split(r"[\s,;/]+", valeur(cellule).upper()):
        plage = re.fullmatch(r"([A-Z]*)(\d+)[-–]\1(\d+)", morceau)
        if plage:
            trouves |= {f"{plage[1]}{n}" for n in range(int(plage[2]), int(plage[3]) + 1)}
        elif morceau:
            trouves.add(morceau)
    return trouves


def verifier_etude(fichier, nom):
    texte, erreurs = lire(fichier), []

    def rouge(message):
        erreurs.append(f"{nom} : {message}")

    resultat = terme(champ(texte, "Résultat"), RESULTATS)
    if resultat not in RESULTATS:
        rouge(f"résultat « {resultat} » inconnu")
    fini = resultat in FINIS
    comportements, cas = tableau(texte, "Comportements"), tableau(texte, "Cas")
    ecarts_voulus, essayes, types, non_vus = set(), set(), set(), []
    connus = {valeur(l[0]).upper() for l in comportements}

    for ligne in cas:
        if len(ligne) != 7:
            rouge(f"cas {ligne[0]} : 7 colonnes attendues")
            continue
        numero, vises, type_, entree, original, origine, copie = ligne
        type_, origine = terme(type_, TYPES), terme(origine, ORIGINES)
        types.add(type_)
        if type_ not in TYPES:
            rouge(f"cas {numero} : type « {type_} » inconnu")
        if valeur(entree).startswith("sans objet"):
            if not re.match(r"sans objet\W+\w", valeur(entree)):
                rouge(f"cas {numero} : « sans objet » sans raison")
            continue
        essayes |= numeros(vises)
        if not numeros(vises):
            rouge(f"cas {numero} : ne vise aucun comportement")
        for inconnu in sorted(numeros(vises) - connus):
            rouge(f"cas {numero} : le comportement {inconnu} n'existe pas")
        if not vide(origine) and origine not in ORIGINES:
            rouge(f"cas {numero} : origine « {origine} » refusée ({', '.join(sorted(ORIGINES))})")
        if fini and (vide(original) or vide(origine) or vide(copie)):
            rouge(f"{resultat}, mais le cas {numero} n'a pas tous ses résultats")
        if origine != "exécution":
            non_vus.append(numero)

    if resultat == "répliquée" and non_vus:
        rouge(f"{len(non_vus)} cas jamais vus tourner (dont {non_vus[0]}) : écris « répliquée sans exécution »")

    for ligne in comportements:
        if len(ligne) != 5:
            rouge(f"comportement {ligne[0]} : 5 colonnes attendues")
            continue
        numero, _, statut, preuve, comparaison = ligne
        cle = valeur(numero).upper()
        statut, comparaison = terme(statut, STATUTS), terme(comparaison, COMPARAISONS)
        if statut not in STATUTS:
            rouge(f"comportement {numero} : statut « {statut} » inconnu")
        if statut in ("observé", "déduit") and vide(preuve):
            rouge(f"comportement {numero} : {statut} sans preuve")
        if comparaison and comparaison not in COMPARAISONS:
            rouge(f"comportement {numero} : comparaison « {comparaison} » inconnue")
        if comparaison == "écart voulu":
            ecarts_voulus.add(cle)
        if fini:
            if statut in ("supposé", "inconnu"):
                rouge(f"{resultat}, mais le comportement {numero} est {statut}")
            if comparaison not in ("conforme", "écart voulu"):
                rouge(f"{resultat}, mais le comportement {numero} est « {comparaison or 'non comparé'} »")
            if cle not in essayes:
                rouge(f"{resultat}, mais le comportement {numero} n'a aucun cas")

    if fini:
        if not comportements:
            rouge(f"{resultat} sans aucun comportement")
        for type_ in TYPES_EXIGES:
            if type_ not in types:
                rouge(f"{resultat} sans cas {type_} (ou une ligne « sans objet : raison »)")
        for nom_champ in ENTETE:
            if vide(champ(texte, nom_champ)):
                rouge(f"{resultat}, mais « {nom_champ} » est vide")
        for ligne in cas:
            if len(ligne) == 7 and not valeur(ligne[3]).startswith("sans objet"):
                if ligne[4].strip("` ") != ligne[6].strip("` ") and not numeros(ligne[1]) <= ecarts_voulus:
                    rouge(f"cas {ligne[0]} : original « {ligne[4]} », copie « {ligne[6]} », sans écart voulu")
    return erreurs


def taille_du_projet(cadrage):
    lignes = [l for l in section(cadrage, "Taille du projet").splitlines() if l.strip()]
    texte = re.sub(r"\bpetite\b", "petit", re.sub(r"\bmoyenne\b", "moyen", lignes[0].lower())) if lignes else ""
    mots = set(re.findall(r"\w+", texte)) & set(DOCUMENTS)
    return mots.pop() if len(mots) == 1 else None


def verifier_cadrage(racine, texte, phase, taille):
    erreurs, modele = [], racine / "modeles/CADRAGE.md"
    but = section(texte, "But")
    if not but or (modele.is_file() and but == section(lire(modele), "But")):
        erreurs.append("projet/CADRAGE.md : « But » n'est pas rempli")
    exigences = tableau(texte, "Première version")
    if not exigences:
        erreurs.append("projet/CADRAGE.md : aucune exigence dans « Première version »")
    if phase == "livraison" and taille == "critique":
        for ligne in exigences:
            if len(ligne) != 5 or any(vide(c) for c in ligne):
                erreurs.append(f"projet/CADRAGE.md : exigence {ligne[0]} sans critère, lot ou preuve")
    for ligne in tableau(texte, "Applications de référence"):
        lien = re.search(r"etudes/[^`)\s|]+\.md", ligne[-1])
        if lien and not (racine / "projet" / lien.group(0)).is_file():
            erreurs.append(f"projet/{lien.group(0)} : annoncée au cadrage, absente")
    return erreurs


def verifier_projet(racine):
    projet, erreurs = racine / "projet", []
    etat = lire(projet / "ETAT.md") if (projet / "ETAT.md").is_file() else ""
    cadrage = lire(projet / "CADRAGE.md") if (projet / "CADRAGE.md").is_file() else ""

    phase = terme(champ(etat, "Phase"), PHASES)
    if etat and phase not in PHASES:
        erreurs.append(f"projet/ETAT.md : phase « {phase} » inconnue ({', '.join(PHASES)})")
    lance = phase in ("réalisation", "livraison")
    taille = taille_du_projet(cadrage)
    if lance and taille is None:
        erreurs.append("projet/CADRAGE.md : choisis une seule taille (petit, moyen ou critique)")

    for nom in DOCUMENTS[taille or "petit"] if lance else DEPART:
        document, modele = projet / nom, racine / "modeles" / nom
        if not document.is_file():
            erreurs.append(f"projet/{nom} : absent, obligatoire à ce stade")
        elif not lire(document).strip() or (modele.is_file() and lire(document).strip() == lire(modele).strip()):
            erreurs.append(f"projet/{nom} : jamais rempli (écris « Rien à ce jour » si c'est le cas)")
    lots = lignes_de_tableau(lire(projet / "PLAN.md")) if (projet / "PLAN.md").is_file() else []
    if lance:
        for nom in ("PLAN.md", "PANNES.md"):
            if nom in DOCUMENTS[taille or "petit"] and (projet / nom).is_file():
                if not lignes_de_tableau(lire(projet / nom)):
                    erreurs.append(f"projet/{nom} : aucune ligne remplie")
    elif any(valeur(lot[-1]) in ("en cours", "à relire", "fait") for lot in lots):
        erreurs.append(f"projet/ETAT.md : un lot est commencé, mais la phase est « {phase} »")
    if lance and cadrage:
        erreurs += verifier_cadrage(racine, cadrage, phase, taille)
    for nom in ("Mis à jour le", "Prochaine action"):
        if etat and vide(champ(etat, nom)):
            erreurs.append(f"projet/ETAT.md : « {nom} » est vide")

    design = racine / "DESIGN.md"
    if lance and design.is_file():
        restes = lire(design).count("À remplir")
        if restes:
            erreurs.append(f"DESIGN.md : {restes} « À remplir » restants")

    for etude in sorted((projet / "etudes").rglob("*.md")):
        if etude.name.lower() != "readme.md":
            erreurs += verifier_etude(etude, etude.relative_to(racine))
    return erreurs


def casse_fausse(parent, nom):
    """Dossiers qu'un système sensible à la casse ne trouverait pas."""
    if not parent.is_dir():
        return []
    return [f"{d.name}/ : renomme ce dossier « {nom} »" for d in parent.iterdir()
            if d.is_dir() and d.name != nom and d.name.lower() == nom]


def main(arguments):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    racine = Path(arguments[0] if arguments else Path(__file__).parent.parent).resolve()
    controles = [("méthode", verifier_liens)]
    erreurs = casse_fausse(racine, "projet") + casse_fausse(racine / "projet", "etudes")
    if (racine / "projet").is_dir():
        controles.append(("projet", verifier_projet))
    elif not erreurs:
        print("NON MESURABLE  projet : pas de dossier projet/")
    for nom, controle in controles:
        try:
            trouvees = controle(racine)
        except UnicodeDecodeError as erreur:
            trouvees = [f"{nom} : un document n'est pas en UTF-8 ({erreur.reason})"]
        if not trouvees:
            print(f"VERT  {nom}")
        erreurs += trouvees
    for erreur in erreurs:
        print(f"ROUGE  {erreur}")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
