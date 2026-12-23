from pathlib import Path
import unittest


class WriterFormTest(unittest.TestCase):
    def test_form_follows_material_without_changing_voice(self):
        skill = Path(__file__).resolve().parents[1] / "skills/linkedin-post-writer/references/guided.md"
        section = skill.read_text(encoding="utf-8").split("## Choose the form\n", 1)[1].split("\n## ", 1)[0]
        for rule in (
            "Keep the author's voice whatever the structure",
            "concrete material in this post",
            "by reflex",
            "just for variety",
            "Recommend dialogue again",
            "Never invent quotes",
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, section)
