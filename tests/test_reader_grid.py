"""The writer writes and reviews against the reader grid; the checker flags a story told in the imparfait."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WRITER = ROOT / "skills" / "linkedin-post-writer"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("check_post_grid", WRITER / "scripts/check_post.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class ReaderGridTest(unittest.TestCase):
    def test_writer_writes_against_the_grid(self):
        text = (WRITER / "references/guided.md").read_text(encoding="utf-8")
        self.assertIn("Write against the reader grid", text)
        self.assertIn("a group named in general stays abstract", text)
        self.assertNotIn("if the second line answers it, reading stops there", text)
        self.assertIn("A direct answer can open the post", text)
        self.assertIn("Under the versions, show the reader grid", text)

    def test_reviewer_checks_dwell_and_reader_action_and_returns_the_grid(self):
        text = (WRITER / "references/reviewer.md").read_text(encoding="utf-8")
        self.assertIn("9. **Holds reading.**", text)
        self.assertIn("10. **Reader action.**", text)
        self.assertIn("Then the reader grid, one row per version", text)
        self.assertIn("A required ❌ sets `disposition: fix`", text)
        self.assertIn("A group named only in general", text)

    def test_flow_steps_carry_the_grid(self):
        steps = json.loads((WRITER / "scripts/flow.json").read_text(encoding="utf-8"))["steps"]
        self.assertIn("grille du lecteur", steps["versions"]["do"])
        self.assertIn("grille du lecteur", steps["review"]["do"])
        self.assertIn("grille du lecteur rendue par la relecture", steps["choice"]["do"])


class ImparfaitNarrationTest(unittest.TestCase):
    def test_story_told_in_the_imparfait_is_flagged(self):
        text = "Le modèle notait chaque demande.\n\nLes dossiers partaient chez un agent.\n\nIl voyait le score."
        findings = checker.check(text)
        self.assertEqual(len(findings), 1)
        self.assertIn("3 verbes à l'imparfait", findings[0])

    def test_setting_possession_conditional_and_quotes_pass(self):
        text = ("C'était un lundi. Il pleuvait.\n\nLe client a signé.\n\nIl serait parti sinon.\n\n"
                "Le devis avait 3 lignes.\n\nIl m'a dit \"je pensais que tu savais, je croyais que ça allait\".")
        self.assertEqual(checker.check(text), [])


if __name__ == "__main__":
    unittest.main()
