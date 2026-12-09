"""linkedin-preferences: package, workflow (consent at decision, refine loop, declared next steps) and the remember choice in the writing skills."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

from workflow_lock import archive_names

ROOT = Path(__file__).resolve().parents[1]
NAME = "linkedin-preferences"
SKILL = ROOT / "skills" / NAME
FLOW = SKILL / "scripts/flow.py"
SHARED = ("personalization.md", "process.md", "profile-schema.md")
WRITERS = ("linkedin-post-writer", "linkedin-post-writer-sales", "linkedin-post-writer-from-image",
           "linkedin-hook-generator", "linkedin-takeaway-line", "linkedin-post-analyzer",
           "linkedin-post-compare-top", "linkedin-profile-optimizer")

sys.dont_write_bytecode = True
import importlib.util
spec = importlib.util.spec_from_file_location("package_skill", ROOT / "scripts/package_skill.py")
packaging = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packaging)


class PreferencesFlowTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = {**os.environ, "BARAKASOCIAL_FLOW_DIR": self.tmp.name}

    def tearDown(self):
        self.tmp.cleanup()

    def run_flow(self, *args):
        return subprocess.run([sys.executable, str(FLOW), *args], capture_output=True, text=True, env=self.env)

    def ok(self, *args):
        r = self.run_flow(*args)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def refused(self, *args):
        r = self.run_flow(*args)
        self.assertNotEqual(r.returncode, 0, r.stdout)
        return r.stderr

    def reach_decision(self, mode="direct"):
        self.ok("start", mode)
        self.ok("author", "retiens que je préfère les guillemets droits")
        for step in ("read", "collect", "check", "propose"):
            self.ok("done", step)

    def test_decision_needs_an_answer_given_after_the_proposal(self):
        self.reach_decision()
        self.refused("done", "decision", "--answer", "retiens que je préfère les guillemets droits")
        self.refused("done", "write")
        self.ok("author", "je valide")
        self.ok("done", "decision", "--answer", "je valide")
        self.assertIn("écriture ✓", self.ok("done", "write"))

    def test_refine_goes_back_to_collect_and_shows_the_rule_again(self):
        self.reach_decision()
        self.ok("author", "seulement pour les dialogues")
        out = self.ok("back", "collect", "--answer", "seulement pour les dialogues")
        self.assertIn("relevé", out)
        self.refused("done", "decision", "--answer", "seulement pour les dialogues")

    def test_direct_next_steps_are_declared_and_checked(self):
        self.reach_decision()
        self.ok("author", "oui")
        self.ok("done", "decision", "--answer", "oui")
        self.ok("done", "write")
        self.refused("offer", "schedule")
        out = self.ok("offer", "apply", "more")
        self.assertIn("1. Appliquer au post en cours (Post Writer) (recommandé)", out)
        self.ok("author", "applique-la au post")
        out = self.ok("done", "next", "--choice", "1", "--answer", "applique-la au post")
        self.assertIn("Relais vers linkedin-post-writer", out)

    def test_routed_mode_hands_back_without_a_question(self):
        self.reach_decision("routed")
        self.ok("author", "je refuse")
        self.ok("done", "decision", "--answer", "je refuse")
        self.ok("done", "write")
        self.assertIn("terminé", self.ok("done", "handback"))


class PreferencesSkillTest(unittest.TestCase):
    def test_skill_states_its_boundaries(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for needle in ("validate", "refuse", "refine", "preferences_refused", "never edits a post, a playbook",
                       "not a measured result" if False else "no measured proof", "One question block per rule",
                       "Never one \"validate all\" button"):
            self.assertIn(needle, text)

    def test_schema_and_process_describe_preferences(self):
        schema = (SKILL / "references/profile-schema.md").read_text(encoding="utf-8")
        self.assertIn("## Author preferences", schema)
        self.assertIn("`preferences_refused`", schema)
        process = (SKILL / "references/process.md").read_text(encoding="utf-8")
        self.assertIn("## Remember a preference", process)
        self.assertIn("| linkedin-preferences |", process)

    def test_writing_skills_offer_remember_before_stop(self):
        for name in WRITERS:
            with self.subTest(skill=name):
                flow = json.loads((ROOT / "skills" / name / "scripts/flow.json").read_text(encoding="utf-8"))
                choices = list(flow["steps"]["next"]["choices"])
                self.assertEqual(choices[-2:], ["remember", "stop"])
                remember = flow["steps"]["next"]["choices"]["remember"]
                self.assertEqual((remember["handoff"], remember["handoff_mode"], remember["returns"]),
                                 ("linkedin-preferences", "routed", True))

    def test_archive_ships_the_skill_and_its_shared_references(self):
        with tempfile.TemporaryDirectory() as directory:
            archive = packaging.package_skill(NAME, Path(directory) / "skill.zip")
            with zipfile.ZipFile(archive) as bundle:
                self.assertEqual(bundle.namelist(),
                                 archive_names(NAME, ["SKILL.md"] + [f"references/{ref}" for ref in SHARED]))


if __name__ == "__main__":
    unittest.main()
