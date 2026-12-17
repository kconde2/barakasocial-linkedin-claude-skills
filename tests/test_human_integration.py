"""Exercise the installed workflow contract without accessing an account."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

NAME = "linkedin-image-meme-human"
SKILL = ROOT / "skills" / NAME


class HumanIntegration(unittest.TestCase):
    def test_routes_and_safety(self):
        for name in ("linkedin-image-finder", "linkedin-image-meme", NAME):
            folder = ROOT / "skills" / name
            with self.subTest(name=name):
                self.assertTrue((folder / "SKILL.md").is_file())
                text = (folder / "SKILL.md").read_text()
                for token in (NAME, "Visages humains", "::preview", "get_post_images", "private preview", "record"):
                    self.assertIn(token, text, token)
                self.assertIn("Visages humains", (folder / "scripts/flow.json").read_text())
                for page in ("README.md", "README.fr.md"):
                    self.assertIn(NAME, (folder / page).read_text())
                    self.assertIn(f"skills/{NAME}/{page}#install", (ROOT / page).read_text())

    def test_rights_checked_before_preparing_upload(self):
        for name in ("linkedin-image-finder", "linkedin-image-meme", NAME):
            with self.subTest(name=name):
                spec = ROOT / "skills" / name / "scripts/flow.json"
                steps = json.loads(spec.read_text())["steps"]
                self.assertIn("aperçu privé", steps["save"]["do"])
                self.assertIn("sans justificatif", steps["save"]["do"])
                for gate in ("save", "attach"):
                    self.assertTrue(steps[gate]["consent"])

    def test_reuse_follows_the_transfer_owner(self):
        folders = list((ROOT / "skills").glob("linkedin-image-*"))
        folders.append(ROOT / "skills/linkedin-post-writer-from-image")
        for folder in folders:
            with self.subTest(skill=folder.name):
                steps = json.loads((folder / "scripts/flow.json").read_text())["steps"]
                save = steps["save"]["do"]
                self.assertIn("**Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.**", save)
                for token in ("visuel exact", "continuer malgré l'incertitude", "changer", "annuler",
                              "sans justificatif", "aperçu privé", "incompatible"):
                    self.assertIn(token, save)
                self.assertNotIn("sans preuve des droits", save)
                self.assertTrue(steps["save"]["consent"] and steps["attach"]["consent"])
                self.assertIn("aperçu", steps["attach"]["do"])
                self.assertIn("Image reuse", (folder / "SKILL.md").read_text())
                self.assertIn("**Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.**", (folder / "references/process.md").read_text())

    def test_direct_and_routed_gates(self):
        engine = SKILL / "scripts/flow.py"
        self.assertTrue(engine.exists())
        with tempfile.TemporaryDirectory() as state:
            def call(*args, ok=True):
                result = subprocess.run([sys.executable, str(engine), *args], capture_output=True,
                                        env=dict(os.environ, BARAKASOCIAL_FLOW_DIR=state))
                self.assertEqual(result.returncode == 0, ok, (args, result.stderr, result.stdout))

            for mode in ("routed", "direct"):
                call("start", mode)
                call("author", "oui")
                for step in ("inputs", "search", "inspect", "rights", "gallery", "check"):
                    call("skip", step, "--reason", "test", ok=False)
                    call("done", step)
                if mode == "routed":
                    call("done", "save", "--answer", "oui", ok=False)
                    call("done", "handback")
                    continue
                call("done", "choice", "--answer", "oui", ok=False)
                call("done", "show")
                call("author", "2")
                call("done", "choice", "--answer", "2")
                call("done", "verify")
                for gate in ("save", "attach"):
                    call("done", gate, "--answer", "oui", ok=False)
                    call("author", "oui")
                    call("done", gate, "--answer", "oui")
                call("done", "readback")
                call("offer", "search", "stop")
                call("author", "go")
                call("done", "next", "--answer", "go", "--choice", "search", ok=False)
