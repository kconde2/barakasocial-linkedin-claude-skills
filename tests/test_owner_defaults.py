"""Two layers: public skills hold general rules and defaults to test; the author's private playbook overrides them.

Rules calibrated on one author's posts must not read as that author's measured style, carry their
numbers, or refer to the author as "he". Preferences derived from results are defaults that yield
to the author's playbook.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def read(rel):
    return (SKILLS / rel).read_text(encoding="utf-8")


def skill_texts():
    for path in SKILLS.rglob("*"):
        if path.is_file() and path.suffix in {".md", ".json", ".py"} and "__pycache__" not in path.parts \
                and path.name != "flow-map.md":
            yield path, path.read_text(encoding="utf-8")


class NoOwnerDataTest(unittest.TestCase):
    def test_no_measured_house_style_or_gendered_author(self):
        banned = (
            re.compile(r"house style", re.I),
            re.compile(r"measured on (his|her|the author's)", re.I),
            re.compile(r"\b(his|him|himself)\b"),
            re.compile(r"median about 40 characters"),
            re.compile(r"\b[x×] ?\d+[.,]\d+\b"),
            re.compile(r"rel(ative)? median \d", re.I),
        )
        for path, text in skill_texts():
            for pattern in banned:
                with self.subTest(file=str(path.relative_to(ROOT)), pattern=pattern.pattern):
                    self.assertIsNone(pattern.search(text))

    def test_no_owner_names(self):
        for path, text in skill_texts():
            for name in ("Kaba", "Ulrik", "Sanna", "Casey", "Condé"):
                with self.subTest(file=str(path.relative_to(ROOT)), name=name):
                    self.assertNotIn(name, text)


class DefaultsYieldToPlaybookTest(unittest.TestCase):
    def test_post_writer_layout_is_a_neutral_default(self):
        text = read("linkedin-post-writer/references/guided.md")
        self.assertIn("**Layout (default layout, adjusted by the author's playbook or preferences when they state another one):**", text)
        self.assertIn("at most two short linked sentences on one line, never three", text)

    def test_post_writer_measured_preferences_are_defaults(self):
        text = read("linkedin-post-writer/references/guided.md")
        self.assertEqual(text.count("This is a default to test; the author's private playbook overrides it when it states otherwise."), 2)
        self.assertIn("by default, prefer someone else when the material offers one", text)
        self.assertIn("are defaults to test: when the playbook confirms otherwise for this author, it overrides them", text)

    def test_hook_ranking_is_a_default_the_playbook_replaces(self):
        text = read("linkedin-hook-generator/SKILL.md")
        self.assertIn("Defaults to test, used only when the author's playbook says nothing (its confirmed ranking replaces them):", text)
        self.assertIn("- By default, put first a lived scene", text)
        self.assertIn("Drop the mark when the author's playbook confirms these types work for them.", text)
        flow = read("linkedin-hook-generator/scripts/flow.json")
        self.assertIn("sauf si le playbook de l'auteur classe les types autrement", flow)
        self.assertIn("sauf si le playbook de l'auteur confirme ces types", flow)

    def test_postures_order_yields_to_playbook(self):
        for skill in ("linkedin-post-writer", "linkedin-post-writer-sales"):
            with self.subTest(skill=skill):
                self.assertIn("follow its ranking instead", read(f"{skill}/references/voices.md"))

    def test_emotion_defaults_yield_to_playbook(self):
        for skill in ("linkedin-post-writer", "linkedin-post-writer-sales", "linkedin-post-writer-from-image"):
            with self.subTest(skill=skill):
                reviewer = read(f"{skill}/references/reviewer.md")
                self.assertIn("unless the author's playbook shows it works for them", reviewer)
                self.assertIn("unless the author's playbook shows otherwise", reviewer)
        self.assertIn("the author's playbook overrides them when it confirms otherwise", read("linkedin-post-analyzer/SKILL.md"))
        self.assertIn("the author's playbook overrides them when it confirms otherwise", read("linkedin-post-writer-sales/SKILL.md"))

    def test_takeaway_and_image_rankings_are_defaults(self):
        self.assertIn("unless the author's playbook confirms another device", read("linkedin-takeaway-line/SKILL.md"))
        for skill in ("linkedin-image-meme-programmerhumor", "linkedin-image-meme-imgflip"):
            with self.subTest(skill=skill):
                self.assertIn("it replaces this default order", read(f"{skill}/SKILL.md"))
                self.assertIn("remplacent cet ordre", read(f"{skill}/scripts/flow.json"))
        self.assertIn("skip the warning for a case the author's visual playbook confirms", read("linkedin-image-infographic/SKILL.md"))

    def test_reviewers_layout_is_neutral(self):
        for path in SKILLS.glob("*/references/reviewer.md"):
            with self.subTest(file=str(path.relative_to(ROOT))):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("as the author writes", text)


if __name__ == "__main__":
    unittest.main()
