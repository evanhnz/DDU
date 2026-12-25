"""Essais de garde.py : ce qui doit être arrêté l'est, le travail courant passe.

Usage : python3 outils/test_garde.py
"""
import sys

sys.dont_write_bytecode = True

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import garde

SCRIPT = Path(__file__).with_name("garde.py")

REFUSEES = [
    "git push --force", "git push -f origin main", "git push --force-with-lease", "git push origin +main",
    "git -C /tmp push -uf origin x", "cd a && git push --force", "git status; git push -f",
    'bash -c "git push --force"', 'echo "$(git push -f)"', "git push \\\n  --force", "FOO=1 sudo git push -f",
    "bash <<EOF\ngit push -f\nEOF", "git filter-branch --all", "git push --mirror",
    "npm publish && git push -f", "/usr/bin/git push --force",
]
DEMANDEES = [
    "npm publish", "npm --access public publish", "twine upload dist/*", "gh release create v1", "docker push x/y",
    "gh repo create x --public", "gh repo edit --visibility public", "gh api user/repos -F private=false",
    "vercel --prod", "npx vercel@latest deploy --prod", "npx -y wrangler deploy", "terraform apply -auto-approve",
    "kubectl delete pod x", "git reset --hard HEAD~1", "git clean -fdx", "git branch -D x", "git push origin --delete x",
    "git push origin :x", "git commit --no-verify -m x", "git commit -nm x", "git checkout -- .", "git restore .",
    "git stash drop", "rm -rf .", "rm -fr ~", "rm -r ../autre", "rm -rf .git/", "rm -rf /", "if true; then npm publish; fi",
]
PERMISES = [
    "git push", "git push -u origin ma-branche", "git push --follow-tags", "git status", "git log --format=%H",
    'echo "git push --force"', "grep -rn 'npm publish' docs", "git commit -m 'interdit git push --force'",
    "git commit -F - <<'EOF'\nn'utilise jamais git push --force\nEOF",
    "cat > guide.md <<'EOF'\ngit push --force\nnpm publish\nEOF", "npm install --save-exact x", "npm run build",
    "npm publish --dry-run", "kubectl apply --dry-run=client -f x", "terraform plan", "kubectl get pods", "vercel dev",
    "docker build .", "gh repo create x --private", "rm -rf node_modules", "rm fichier", "rm -rf /tmp/essai",
    "git clean -nfd", "git restore --staged .", "git checkout ma-branche", "git branch -d x", "git reset HEAD x",
    "python3 -c 'print(1)'", "ls 'guillemet", "", "# commentaire",
]


class Garde(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.depot = dossier.name
        self.git("init", "-q")

    def git(self, *args):
        subprocess.run(["git", "-C", self.depot, *args], check=True, capture_output=True)

    def ecrire(self, nom, texte):
        (Path(self.depot) / nom).write_text(texte, encoding="utf-8")

    def decision(self, commande):
        decision = garde.juger(commande, self.depot)
        return decision and decision[0]

    def test_refusees(self):
        for commande in REFUSEES:
            with self.subTest(commande):
                self.assertEqual(self.decision(commande), garde.REFUS)

    def test_demandees(self):
        for commande in DEMANDEES:
            with self.subTest(commande):
                self.assertEqual(self.decision(commande), garde.DEMANDE)

    def test_permises(self):
        for commande in PERMISES:
            with self.subTest(commande):
                self.assertIsNone(self.decision(commande))

    def test_secrets_selon_leur_etat(self):
        cle = "AKIA" + "Q" * 16
        self.ecrire("a.txt", f"cle={cle}\n")
        self.assertEqual(self.decision("git add . && git commit -m x"), garde.DEMANDE)
        self.assertEqual(garde.chercher_secrets(self.depot), [])
        self.git("add", ".")
        self.assertEqual(garde.chercher_secrets(self.depot), ["a.txt (clé AWS)"])
        self.assertNotIn(cle, garde.juger("git commit -m x", self.depot)[1])

    def test_types_de_secrets(self):
        for nom, texte in [("b", "ghp_" + "a" * 36), ("b", "sk-ant-" + "a1" * 20), ("b", "sk_live_" + "a" * 20),
                           ("b", "xoxb-" + "1" * 12), ("b", "AIza" + "b" * 35),
                           ("b", "-----BEGIN RSA " + "PRIVATE KEY-----"), (".env", "X=1"), (".env.local", "X=1"), ("s.pem", "x")]:
            with self.subTest(nom=nom, texte=texte[:5]):
                self.ecrire(nom, texte + "\n")
                self.assertEqual(self.decision("git commit -am x"), garde.DEMANDE)
                (Path(self.depot) / nom).unlink()
        self.ecrire(".env.example", "X=\n")
        self.ecrire("c", "task-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa risk-free\n")
        self.assertIsNone(self.decision("git commit -am x"))

    def test_secret_retire_ou_ignore(self):
        self.ecrire(".gitignore", ".env\n")
        self.ecrire(".env", "X=1\n")
        self.ecrire("a", "AKIA" + "Q" * 16 + "\n")
        self.git("add", ".")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x")
        self.ecrire("a", "propre\n")
        self.assertIsNone(self.decision("git commit -am x"))

    def appeler(self, entree, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=entree, capture_output=True, text=True, cwd=self.depot)

    def test_dialogue_avec_claude_code(self):
        def appel(outil, commande):
            return self.appeler(json.dumps({"tool_name": outil, "cwd": self.depot, "tool_input": {"command": commande}}))
        reponse = appel("Bash", "git push -f")
        sortie = json.loads(reponse.stdout)["hookSpecificOutput"]
        self.assertEqual((reponse.returncode, sortie["hookEventName"], sortie["permissionDecision"]), (0, "PreToolUse", "deny"))
        self.assertEqual(appel("Bash", "ls").stdout, "")
        self.assertEqual(appel("Read", "git push -f").stdout, "")
        self.assertNotEqual(self.appeler("pas du json").returncode, 0)

    def test_avant_commit(self):
        self.assertEqual(self.appeler("", "--commit").returncode, 0)
        self.ecrire(".env", "X=1\n")
        self.git("add", ".")
        reponse = self.appeler("", "--commit")
        self.assertEqual(reponse.returncode, 1)
        self.assertIn(".env", reponse.stderr)

    def test_modele_de_reglage(self):
        reglage = json.loads((SCRIPT.parent.parent / "modeles/claude-settings.json").read_text(encoding="utf-8"))
        crochet = reglage["hooks"]["PreToolUse"][0]
        self.assertEqual(crochet["matcher"], "Bash")
        self.assertEqual(crochet["hooks"][0]["onFailure"], "block")
        self.assertIn("${CLAUDE_PROJECT_DIR}/outils/garde.py", crochet["hooks"][0]["args"])


if __name__ == "__main__":
    unittest.main()
