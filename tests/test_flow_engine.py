"""Unit tests of the shared workflow engine scripts/flow.py, on a synthetic flow in a temporary state folder."""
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

FLOW_A = {
    "steps": {
        "intro": {"label": "intro", "do": "lire la demande", "skippable": False},
        "opt": {"label": "option", "do": "étape facultative", "skippable": True},
        "choice": {"label": "choix", "do": "l'auteur choisit", "skippable": False, "author": True},
        "material": {"label": "matière", "do": "qui, quoi, quand", "skippable": False, "material": True},
        "draft": {"label": "rédaction", "do": "écrire", "skippable": False},
        "save": {"label": "enregistrement", "do": "demander", "skippable": True, "author": True, "consent": True},
        "next": {"label": "suite", "do": "proposer la suite", "skippable": False, "author": True},
    },
    "modes": {
        "full": {
            "label": "parcours de test",
            "steps": ["intro", "opt", "choice", "material", "draft", "save", "next"],
            "loops": {"draft": ["choice", "save"], "save": ["draft", "choice"], "next": ["choice"]},
        }
    },
}
FLOW_B = {
    "steps": {"only": {"label": "unique", "do": "faire", "skippable": False}},
    "modes": {"other": {"label": "autre skill", "steps": ["only"]}},
}


class FlowEngineTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.state = self.tmp / "state"
        self.skill_a = self.make_skill("linkedin-test-a", FLOW_A)
        self.skill_b = self.make_skill("linkedin-test-b", FLOW_B)

    def make_skill(self, name, flow):
        scripts = self.tmp / name / "scripts"
        scripts.mkdir(parents=True)
        shutil.copy(ENGINE, scripts / "flow.py")
        (scripts / "flow.json").write_text(json.dumps(flow, ensure_ascii=False), encoding="utf-8")
        return scripts / "flow.py"

    def run_flow(self, *args, skill=None):
        env = dict(os.environ, BARAKASOCIAL_FLOW_DIR=str(self.state), PYTHONDONTWRITEBYTECODE="1")
        return subprocess.run([sys.executable, str(skill or self.skill_a), *args],
                              capture_output=True, text=True, env=env)

    def ok(self, *args, skill=None):
        result = self.run_flow(*args, skill=skill)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def gate(self, *args, skill=None, contains=""):
        result = self.run_flow(*args, skill=skill)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("GATE", result.stderr)
        self.assertIn(contains, result.stderr)
        return result.stderr

    def saved(self, flow_id="linkedin-test-a"):
        return json.loads((self.state / f"{flow_id}.json").read_text(encoding="utf-8"))

    def reach_draft(self):
        """Start and walk to the draft step (intro, opt skipped, choice, material done)."""
        out = self.ok("start", "full")
        self.assertIn("Étape 1/7", out)
        self.ok("done", "intro")
        self.ok("skip", "opt", "--reason", "pas utile ici")
        self.ok("author", "je prends la deuxième histoire")
        self.ok("done", "choice", "--answer", "la deuxième histoire")
        self.ok("author", "Mon client Paul m'a appelé lundi pour annuler la mission")
        self.ok("done", "material", "--who", "Paul", "--what", "annuler la mission", "--when", "lundi")

    def test_steps_must_be_done_in_order(self):
        self.ok("start", "full")
        self.gate("done", "choice", contains="Not done or skipped yet: intro, option")
        out = self.ok("done", "intro")
        self.assertIn("Étape 1/7 · intro ✓", out)
        self.assertIn("Étape 2/7 · option", out)

    def test_mandatory_step_cannot_be_skipped_and_skip_needs_a_reason(self):
        self.ok("start", "full")
        self.gate("skip", "intro", "--reason", "pressé", contains="cannot be skipped")
        self.ok("done", "intro")
        self.gate("skip", "opt", contains="needs --reason")
        self.assertIn("sautée : pas utile", self.ok("skip", "opt", "--reason", "pas utile"))

    def test_author_step_needs_a_recorded_quote(self):
        self.ok("start", "full")
        self.ok("done", "intro")
        self.ok("skip", "opt", "--reason", "pas utile")
        self.gate("done", "choice", contains="needs a quote")
        self.gate("done", "choice", "--answer", "la troisième", contains="is not in")
        self.ok("author", "je garde la troisième version")
        self.ok("done", "choice", "--answer", "la troisième version")
        self.assertEqual(self.saved()["steps"]["choice"]["answer"], "la troisième version")

    def test_consent_refuses_an_old_quote_and_accepts_a_fresh_one(self):
        self.reach_draft()
        self.ok("author", "oui enregistre-le")   # said before the save question was asked
        self.ok("done", "draft")
        self.gate("done", "save", "--answer", "oui enregistre-le", contains="since this question was asked")
        self.ok("author", "oui, enregistre en brouillon")
        self.ok("done", "save", "--answer", "oui, enregistre en brouillon")

    def test_short_reply_go_only_when_fresh(self):
        self.reach_draft()
        self.ok("author", "go")
        self.ok("done", "draft")
        self.gate("done", "save", "--answer", "go", contains="needs a quote")
        self.ok("author", "go")
        self.gate("done", "save", "--answer", "go")

    def test_latest_full_message_and_no_replay(self):
        self.reach_draft()
        self.ok("done", "draft")
        for words in ("B3", "non", "annule", "oui mais non"):
            self.ok("author", words)
            self.gate("done", "save", "--answer", words)
        self.ok("author", "oui")
        self.ok("author", "annule")
        self.gate("done", "save", "--answer", "oui")
        self.ok("author", "oui")
        self.ok("done", "save", "--answer", "oui")
        self.ok("author", "oui")
        self.gate("done", "save", "--answer", "oui")

    def test_keep_existing_image_is_no_media_action(self):
        import copy
        flow = copy.deepcopy(FLOW_A)
        flow["modes"]["full"]["steps"] = ["save", "image"]
        flow["steps"]["image"] = dict(flow["steps"]["save"], label="image")
        writer = self.make_skill("linkedin-test-writer", flow)
        reply = "Enregistre le texte et garde l'image actuelle"
        self.ok("start", "full", skill=writer)
        self.ok("author", reply, skill=writer)
        self.ok("done", "save", "--answer", reply, skill=writer)
        self.gate("done", "image", "--answer", reply, skill=writer)
        self.ok("done", "image", "--keep", "--answer", reply, skill=writer)
        self.assertTrue(self.saved("linkedin-test-writer")["steps"]["image"]["no_media_action"])

    def test_restart_has_no_previous_conversation(self):
        self.reach_draft()
        self.ok("start", "full")
        self.assertEqual(self.saved()["author"], [])

    def test_material_needs_who_what_when_from_messages_or_a_source(self):
        self.ok("start", "full")
        self.ok("done", "intro")
        self.ok("skip", "opt", "--reason", "pas utile")
        self.ok("author", "la première")
        self.ok("done", "choice", "--answer", "la première")
        self.gate("done", "material", contains="no 'who'")
        self.gate("done", "material", "--who", "Paul", "--what", "a signé", "--when", "hier",
                  contains="is not in")
        self.ok("source", "Rapport annuel 2025 de l'agence X : l'agence a fermé 30 bureaux en mars (exemple.org)")
        self.ok("done", "material", "--who", "l'agence", "--what", "a fermé 30 bureaux", "--when", "en mars")
        self.assertEqual(self.saved()["steps"]["material"]["who"], "l'agence")

    def test_back_needs_a_declared_loop_to_an_earlier_step_and_a_fresh_quote(self):
        self.reach_draft()
        self.ok("done", "draft")
        self.ok("author", "oui")
        self.ok("done", "save", "--answer", "oui")
        # Here: next (current step). Declared loops from next: choice only.
        self.gate("back", "draft", "--answer", "oui", contains="no loop")
        self.gate("back", "choice", "--answer", "je prends la deuxième histoire", contains="since this question was asked")
        self.ok("author", "reviens aux histoires")
        out = self.ok("back", "choice", "--answer", "reviens aux histoires")
        self.assertIn("Boucle : retour à « choix »", out)
        state = self.saved()
        self.assertEqual(sorted(state["steps"]), ["intro", "opt"])
        self.assertEqual(state["loops"][-1]["from"], "next")
        self.assertIn("Étape 3/7 · choix", out)

    def test_back_refuses_a_loop_that_does_not_go_back(self):
        self.reach_draft()
        self.ok("author", "passe à l'enregistrement")
        # Current step draft declares save as a target, but save comes after draft.
        self.gate("back", "save", "--answer", "passe à l'enregistrement", contains="earlier step")

    def test_default_id_is_the_skill_folder_so_two_skills_keep_their_flows(self):
        self.ok("start", "full")
        self.ok("start", "other", skill=self.skill_b)
        self.assertEqual(self.saved("linkedin-test-a")["mode"], "full")
        self.assertEqual(self.saved("linkedin-test-b")["mode"], "other")
        self.assertIn("Étape 1/7", self.ok("status"))

    def test_a_foreign_flow_id_is_refused(self):
        self.ok("start", "full")
        self.gate("done", "only", "--id", "linkedin-test-a", skill=self.skill_b, contains="belongs to another skill")
        self.gate("status", "--id", "linkedin-test-missing", contains="no flow")

    def test_done_and_skip_lines_carry_the_trail_of_the_mode(self):
        self.ok("start", "full")
        self.assertIn("Étape 1/7 · intro ✓ (✓ intro › ● option › ○ choix", self.ok("done", "intro"))
        self.assertIn("(✓ intro › – option › ● choix › ○ matière", self.ok("skip", "opt", "--reason", "pas utile"))

    def test_steps_without_declared_choices_keep_the_quote_rule(self):
        self.reach_draft()
        self.ok("done", "draft")
        self.gate("offer", "apply", contains="declares no choices")
        self.ok("author", "oui")
        self.ok("done", "save", "--answer", "oui")

    def test_stopped_flow_refuses_steps(self):
        self.ok("start", "full")
        self.gate("stop", contains="needs --reason")
        self.ok("stop", "--reason", "l'auteur arrête")
        self.gate("done", "intro", contains="flow stopped")


if __name__ == "__main__":
    unittest.main()
