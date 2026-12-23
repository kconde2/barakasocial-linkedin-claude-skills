"""The opening is checked against what LinkedIn likely shows before "see more"."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("linkedin-post-writer", "linkedin-hook-generator", "linkedin-post-analyzer")
SCRIPT = ROOT / "skills" / SKILLS[0] / "scripts/check_post.py"


def run(text, *args):
    return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], input=text, capture_output=True, text=True)


class VisibleHookTest(unittest.TestCase):
    def test_three_short_lines_fit(self):
        r = run("Un client appelle.\nIl veut une remise.\nVous dites quoi ?\n\nLa suite.", "--hook")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("Un client appelle. / Il veut une remise. / Vous dites quoi ?", r.stdout)
        self.assertNotIn("La suite", r.stdout)

    def test_one_long_sentence_that_wraps_fits(self):
        text = "Une boulangerie a affiché en vitrine l'adresse de son concurrent pour ses clients du lundi matin.\n\nLa suite."
        self.assertEqual(run(text, "--hook").returncode, 0)

    def test_blank_lines_take_space(self):
        r = run("Un client appelle.\n\nIl veut une remise.\n\nVous dites quoi ?", "--hook")
        self.assertIn("Un client appelle. / (ligne vide) / Il veut une remise.", r.stdout)
        self.assertNotIn("Vous dites quoi", r.stdout)

    def test_a_block_that_overflows_is_flagged(self):
        r = run("Un client appelle.\nIl veut une remise.\nIl insiste.\nVous dites quoi ?\n\nLa suite.", "--hook")
        self.assertEqual(r.returncode, 1)
        self.assertIn("accroche : le premier bloc prend environ 4 lignes", r.stdout)

    def test_without_the_flag_nothing_changes(self):
        r = run("Un.\nDeux.\nTrois.\nQuatre.")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "OK : aucun défaut mécanique"))

    def test_skills_state_the_estimate_and_the_network(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                for part in ("LinkedIn publishes no threshold", "check_post.py --hook", "**LinkedIn only.**", "not adapted to it"):
                    self.assertIn(part, text)
                flow = json.dumps(json.loads((ROOT / "skills" / name / "scripts/flow.json").read_text(encoding="utf-8")), ensure_ascii=False)
                self.assertIn("check_post.py --hook", flow)
                self.assertNotIn("check_post.py sur", flow)


if __name__ == "__main__":
    unittest.main()
