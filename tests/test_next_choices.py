"""Declared next steps (choices): every locked skill with a `next` step declares them, and the
engine filters them by mode, refuses the others and handles loops, hand-offs and restarts."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from workflow_lock import LOCKED

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "skills" / LOCKED[0] / "scripts/flow.py"

FLOW = {
    "steps": {
        "a": {"label": "a", "do": "a"},
        "fix": {"label": "fix", "do": "fix"},
        "next": {"label": "suite", "do": "suite", "author": True, "choices": {
            "again": {"label": "Encore une correction", "loop": "fix"},
            "back": {"label": "Revenir au début", "loop": "a"},
            "write": {"label": "Écrire (Post Writer)", "handoff": "linkedin-post-writer"},
            "series": {"label": "Post suivant", "restart": "short"},
            "stop": {"label": "Arrêter ici", "stop": True},
        }},
    },
    "modes": {
        "long": {"label": "long", "steps": ["a", "fix", "next"], "loops": {"next": ["a", "fix"]}},
        "short": {"label": "court", "steps": ["a", "next"], "loops": {"next": ["a"]}},
    },
}


class DeclaredChoicesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        scripts = Path(self.tmp.name) / "skills" / "linkedin-test" / "scripts"
        scripts.mkdir(parents=True)
        shutil.copy(ENGINE, scripts / "flow.py")
        (scripts / "flow.json").write_text(json.dumps(FLOW, ensure_ascii=False))
        self.script = scripts / "flow.py"
        self.env = {**os.environ, "BARAKASOCIAL_FLOW_DIR": str(Path(self.tmp.name) / "state")}

    def tearDown(self):
        self.tmp.cleanup()

    def run_flow(self, *args):
        return subprocess.run([sys.executable, str(self.script), *args], capture_output=True, text=True, env=self.env)

    def ok(self, *args):
        r = self.run_flow(*args)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def refused(self, *args):
        r = self.run_flow(*args)
        self.assertNotEqual(r.returncode, 0, r.stdout)
        return r.stderr

    def test_a_loop_outside_the_mode_cannot_be_offered(self):
        self.ok("start", "short")
        self.ok("done", "a")
        self.assertIn("not available in mode 'short'", self.refused("offer", "again", "stop"))
        out = self.ok("offer", "back", "write")
        self.assertIn("1. Revenir au début (recommandé) · 2. Écrire (Post Writer) · 3. Arrêter ici", out)

    def test_a_declared_loop_goes_back_and_reopens_the_question(self):
        self.ok("start", "long")
        self.ok("done", "a")
        self.ok("done", "fix")
        self.ok("offer", "again", "write")
        self.ok("author", "encore une correction stp")
        self.assertIn("retour à « fix »", self.ok("done", "next", "--choice", "again", "--answer", "encore une correction"))
        self.refused("done", "next", "--choice", "again", "--answer", "encore une correction")   # must redo fix first
        self.ok("done", "fix")
        self.refused("done", "next", "--choice", "1", "--answer", "encore une correction")      # no fresh offer

    def test_restart_ends_the_flow_and_names_the_next_mode(self):
        self.ok("start", "short")
        self.ok("done", "a")
        self.ok("offer", "series")
        self.ok("author", "le suivant")
        out = self.ok("done", "next", "--choice", "series", "--answer", "le suivant")
        self.assertIn("flow.py start short", out)
        self.assertIn("terminé", out)


class EveryNextStepIsDeclaredTest(unittest.TestCase):
    def test_locked_skills_with_a_next_step_declare_choices_with_stop_last(self):
        for name in LOCKED:
            flow = json.loads((ROOT / "skills" / name / "scripts/flow.json").read_text(encoding="utf-8"))
            nxt = flow["steps"].get("next")
            if not nxt:
                continue
            with self.subTest(skill=name):
                choices = nxt.get("choices")
                self.assertTrue(choices, "declare the next steps as choices")
                self.assertEqual(list(choices)[-1], "stop")
                self.assertIn("flow.py offer", nxt["do"])
                self.assertIn("--choice", nxt["do"])
                skill = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("flow.py offer", skill)


if __name__ == "__main__":
    unittest.main()
