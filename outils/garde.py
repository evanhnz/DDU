#!/usr/bin/env python3
"""Garde-fou : arrête une commande interdite ou à autorisation obligatoire.

Deux usages :
  garde.py            appelé par Claude Code avant chaque commande Bash
                      (réglage : modeles/claude-settings.json)
  garde.py --commit   cherche des secrets dans ce qui va être commité ;
                      à appeler depuis .git/hooks/pre-commit, pour tout agent

Il refuse la réécriture de l'historique publié. Il demande l'accord de
l'humain avant une publication, une mise en production, une destruction ou un
secret commité. C'est un filet, pas un coffre : une commande déguisée passe
au travers. Les règles de CLAUDE.md restent donc entières.
"""
import json
import os
import re
import shlex
import subprocess
import sys

REFUS, DEMANDE = "deny", "ask"

SECRETS = [
    ("clé privée", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("clé AWS", r"\bAKIA[0-9A-Z]{16}\b"),
    ("jeton GitHub", r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})"),
    ("clé d'IA", r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{24,}"),
    ("clé Stripe", r"\b[rs]k_live_[A-Za-z0-9]{16,}"),
    ("jeton Slack", r"\bxox[abprs]-[A-Za-z0-9-]{10,}"),
    ("clé Google", r"\bAIza[0-9A-Za-z_-]{35}"),
]
FICHIERS_SECRETS = re.compile(
    r"(?:^|/)(?:\.env(?!\.(?:example|sample|template|exemple)$)(?:\.[^/]+)?|id_(?:rsa|ed25519|ecdsa)|"
    r"credentials\.json|[^/]+\.(?:pem|p12|pfx|key))$")

# Programme, puis mots à trouver dans l'ordre parmi ses arguments.
PUBLICATIONS = [
    ("npm", "publish"), ("pnpm", "publish"), ("yarn", "publish"), ("bun", "publish"),
    ("twine", "upload"), ("uv", "publish"), ("poetry", "publish"), ("cargo", "publish"), ("gem", "push"),
    ("docker", "push"), ("podman", "push"), ("gh", "release", "create"),
]
PRODUCTIONS = [
    ("vercel", "--prod"), ("netlify", "deploy", "--prod"), ("firebase", "deploy"),
    ("wrangler", "deploy"), ("wrangler", "publish"), ("fly", "deploy"), ("flyctl", "deploy"),
    ("terraform", "apply"), ("terraform", "destroy"), ("tofu", "apply"), ("tofu", "destroy"),
    ("pulumi", "up"), ("pulumi", "destroy"), ("kubectl", "apply"), ("kubectl", "delete"),
    ("helm", "install"), ("helm", "upgrade"), ("helm", "uninstall"), ("eas", "submit"),
]
SEPARATEURS = set(";&|()\n")
LANCEURS = {"sudo", "env", "time", "command", "exec", "nohup", "npx", "bunx", "xargs", "then", "do", "else", "if", "!", "{"}
COQUILLES = {"bash", "sh", "zsh", "dash"}
CIBLES_LARGES = {"", "/", "~", ".", "..", "*", "./*", "/*", "~/*", ".git", "projet", "methode", "$HOME"}


def sans_heredoc(commande):
    """Le corps d'un « heredoc » est du texte, sauf s'il alimente une coquille."""
    motif = re.compile(r"^([^\n]*)<<-?[ \t]*(['\"]?)(\w+)\2([^\n]*)\n(.*?)^[ \t]*\3[ \t]*$", re.M | re.S)

    def remplacer(m):
        garde = re.search(r"(?:^|[\s;|&])(?:%s)\b" % "|".join(COQUILLES), m[1])
        return f"{m[1]} {m[4]}\n" + (m[5] if garde else "")
    return motif.sub(remplacer, commande)


def decouper(commande):
    """Liste des commandes simples, chacune étant une liste de mots."""
    texte = sans_heredoc(commande).replace("\\\n", " ").replace("\n", " ; ")
    lecteur = shlex.shlex(texte, posix=True, punctuation_chars=";&|()")
    lecteur.whitespace_split, lecteur.commenters = True, ""
    try:
        mots = list(lecteur)
    except ValueError:  # guillemets non fermés : lecture grossière plutôt que rien
        mots = re.sub(r"([;&|()])", r" \1 ", texte).replace('"', " ").replace("'", " ").split()
    simples, courante = [], []
    for mot in mots:
        if mot and set(mot) <= SEPARATEURS:
            simples.append(courante)
            courante = []
        else:
            courante.append(mot)
    simples.append(courante)
    return [s for s in simples if s]


def denuder(mots):
    """Retire les affectations et les lanceurs placés devant le programme."""
    mots = list(mots)
    while mots:
        if re.match(r"\w+=", mots[0]) or os.path.basename(mots[0]) in LANCEURS:
            mots.pop(0)
            while mots and mots[0].startswith("-"):
                mots.pop(0)
        elif mots[0] in ("pnpm", "yarn") and mots[1:2] in (["dlx"], ["exec"]):
            mots = mots[2:]
        elif mots[0] == "npm" and mots[1:2] in (["exec"], ["x"]):
            mots = [m for m in mots[2:] if m != "--"]
        else:
            break
    return [re.sub(r"@[\w.^~-]+$", "", os.path.basename(mots[0]))] + mots[1:] if mots else []


def suit(mots, motif):
    """Vrai si les mots du motif apparaissent dans l'ordre."""
    reste = iter(m.split("=")[0] if m.startswith("--") else m for m in mots)
    return all(voulu in reste for voulu in motif)


def court(option, lettre):
    return bool(re.fullmatch(r"-[A-Za-z]*%s[A-Za-z]*" % lettre, option))


def juger_git(args, dossier):
    while args and args[0].startswith("-"):
        if args[0] in ("-C", "-c", "--git-dir", "--work-tree") and len(args) > 1:
            if args[0] == "-C":
                dossier = os.path.join(dossier, os.path.expanduser(args[1]))
            args = args[2:]
        else:
            args = args[1:]
    if not args:
        return None
    action, options = args[0], args[1:]
    if action == "push":
        if any(o.startswith("--force") or o == "--mirror" or court(o, "f") for o in options) or \
                any(o.startswith("+") for o in options):
            return REFUS, "l'historique publié n'est jamais réécrit (règle 7). Fusionne, ou envoie sur une nouvelle branche"
        if "--delete" in options or "-d" in options or any(re.match(r":\w", o) for o in options):
            return DEMANDE, "suppression d'une branche ou d'une étiquette distante"
    if action in ("filter-branch", "filter-repo"):
        return REFUS, "l'historique n'est jamais réécrit (règle 7)"
    if action in ("commit", "push", "merge") and ("--no-verify" in options or (action == "commit" and any(court(o, "n") for o in options))):
        return DEMANDE, "les contrôles d'envoi seraient sautés"
    if action == "reset" and "--hard" in options:
        return DEMANDE, "perte possible de travail non commité (git reset --hard)"
    if action == "clean" and any(o == "--force" or court(o, "f") for o in options) and not any(o == "--dry-run" or court(o, "n") for o in options):
        return DEMANDE, "suppression de fichiers non suivis (git clean)"
    if action == "branch" and "-D" in options:
        return DEMANDE, "suppression d'une branche peut-être non fusionnée"
    if action == "stash" and options[:1] in (["drop"], ["clear"]):
        return DEMANDE, "suppression de travail mis de côté"
    if action in ("checkout", "restore") and "." in options and "--staged" not in options:
        return DEMANDE, "perte possible de travail non commité"
    if action == "commit":
        trouves = chercher_secrets(dossier, tout=True)
        if trouves:
            return DEMANDE, "secret possible dans ce qui va être commité : " + ", ".join(trouves)
    return None


def juger_simple(mots, dossier):
    mots = denuder(mots)
    if not mots:
        return None
    programme, args = mots[0], mots[1:]
    if programme in COQUILLES:
        for i, option in enumerate(args):
            if court(option, "c") and i + 1 < len(args):
                return juger(args[i + 1], dossier)
        return None
    if programme == "eval":
        return juger(" ".join(args), dossier)
    if programme == "git":
        return juger_git(args, dossier)
    if any(a.split("=")[0] == "--dry-run" and a not in ("--dry-run=none", "--dry-run=false") for a in args):
        return None
    for liste, raison in ((PUBLICATIONS, "publication"), (PRODUCTIONS, "mise en production")):
        for motif in liste:
            if programme == motif[0] and suit(args, motif[1:]):
                return DEMANDE, f"{raison} ({' '.join(motif)})"
    if programme == "gh":
        texte = " ".join(args)
        if (suit(args, ("repo", "create")) or suit(args, ("repo", "edit"))) and re.search(r"--public|--visibility[ =]public", texte):
            return DEMANDE, "publication (dépôt rendu public)"
        if args[:1] == ["api"] and re.search(r"visibility=public|private=false", texte):
            return DEMANDE, "publication (dépôt rendu public)"
        if suit(args, ("repo", "delete")):
            return DEMANDE, "suppression d'un dépôt"
    if programme == "rm" and any(o == "--recursive" or court(o, "[rR]") for o in args):
        for cible in (a for a in args if not a.startswith("-")):
            normale = cible if cible == "/" else cible.rstrip("/")
            if normale in CIBLES_LARGES or normale.startswith("../"):
                return DEMANDE, f"suppression large (rm -r {cible})"
    return None


def juger(commande, dossier):
    """Décision la plus sévère parmi toutes les commandes trouvées, ou None."""
    decisions = []
    for mots in decouper(commande):
        nu = denuder(mots)
        if nu[:1] == ["cd"] and len(nu) > 1:
            dossier = os.path.join(dossier, os.path.expanduser(nu[1]))
        decisions.append(juger_simple(mots, dossier))
        for mot in mots:  # commandes imbriquées dans des guillemets
            for interieur in re.findall(r"\$\((.+?)\)|`([^`]+)`", mot, re.S):
                decisions.append(juger("".join(interieur), dossier))
    decisions = [d for d in decisions if d]
    return min(decisions, key=lambda d: d[0] != REFUS) if decisions else None


def git(dossier, *args):
    sortie = subprocess.run(["git", "-C", dossier, *args], capture_output=True, timeout=20)
    return sortie.stdout.decode("utf-8", "replace") if sortie.returncode == 0 else ""


def chercher_secrets(dossier, tout=False):
    """Noms de fichiers et type de secret, jamais la valeur.

    tout=False : l'index seul. tout=True : aussi ce qu'un « git add » lancé
    dans la même commande pourrait ajouter.
    """
    options = ["diff", "--no-color", "--no-ext-diff", "-U0"]
    noms = git(dossier, "diff", "--cached", "--name-only", "--diff-filter=d", "-z")
    texte = git(dossier, *options, "--cached")
    if tout:
        noms += git(dossier, "diff", "--name-only", "--diff-filter=d", "-z")
        texte += git(dossier, *options)
        racine = git(dossier, "rev-parse", "--show-toplevel").strip()
        for nom in filter(None, git(racine or dossier, "ls-files", "--others", "--exclude-standard", "-z").split("\0")):
            noms += nom + "\0"
            chemin = os.path.join(racine, nom)
            if os.path.isfile(chemin) and os.path.getsize(chemin) < 1_000_000:
                with open(chemin, encoding="utf-8", errors="replace") as fichier:
                    texte += f"\n+++ b/{nom}\n" + "".join("+" + l for l in fichier)
    trouves = {f"{nom} (fichier de secrets)" for nom in noms.split("\0") if FICHIERS_SECRETS.search(nom)}
    fichier = "?"
    for ligne in texte.splitlines():
        if ligne.startswith("+++ "):
            fichier = ligne[4:].removeprefix("b/").strip()
        elif ligne.startswith("+"):
            trouves |= {f"{fichier} ({quoi})" for quoi, motif in SECRETS if re.search(motif, ligne)}
    return sorted(trouves)


def main(arguments):
    if arguments == ["--commit"]:
        trouves = chercher_secrets(os.getcwd())
        for secret in trouves:
            print(f"ROUGE  secret possible : {secret}", file=sys.stderr)
        return 1 if trouves else 0
    appel = json.load(sys.stdin)
    if appel.get("tool_name") != "Bash":
        return 0
    decision = juger(appel["tool_input"]["command"], appel.get("cwd") or os.getcwd())
    if decision:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decision[0],
            "permissionDecisionReason": f"DDU : {decision[1]}.",
        }}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
