"""Post Writer: the opening and the paragraph after it are read together so the rest keeps something to discover."""
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/linkedin-post-writer"


class DiscoveryPathTest(unittest.TestCase):
    def test_story_is_not_a_request_to_invent_a_plot(self):
        writer = (SKILL / "references/guided.md").read_text(encoding="utf-8")
        reviewer = (SKILL / "references/reviewer.md").read_text(encoding="utf-8")
        steps = json.loads((SKILL / "scripts/flow.json").read_text(encoding="utf-8"))["steps"]
        self.assertIn("Tell what happens directly", writer)
        self.assertIn("without knowing the ending", reviewer)
        self.assertIn("sans retournement obligatoire", steps["story"]["do"])
        self.assertNotIn("pas de réponse dès la 2e ligne", steps["versions"]["do"])
        self.assertNotIn("jusqu'à la chute", steps["brief"]["do"])

    def test_write_reads_opening_and_next_paragraph_together(self):
        text = (SKILL / "references/guided.md").read_text(encoding="utf-8")
        for needle in ("Read the opening and the paragraph that follows it together", "rests on a discovery",
                       "Do not pack the surprising fact, its cause and what the person does about it into the opening",
                       "may give the result upfront", "move up only what opens the question"):
            self.assertIn(needle, text)

    def test_fix_and_versions_steps_carry_the_rule(self):
        steps = json.loads((SKILL / "scripts/flow.json").read_text(encoding="utf-8"))["steps"]
        for step in ("fix", "versions"):
            self.assertIn("relire ensemble l'ouverture et le paragraphe qui suit", steps[step]["do"])
        self.assertIn("parcours de découverte transmis", steps["fix"]["do"])

    def test_reviewer_accepts_an_upfront_result_only_when_the_rest_brings_more(self):
        reviewer = (SKILL / "references/reviewer.md").read_text(encoding="utf-8")
        for needle in ("makes a result given upfront acceptable", "Read the opening and the paragraph after it together",
                       "repeats the opening in other words"):
            self.assertIn(needle, reviewer)


if __name__ == "__main__":
    unittest.main()
