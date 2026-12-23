import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(skill, rel="SKILL.md"):
    return (ROOT / "skills" / skill / rel).read_text(encoding="utf-8")


class TenseAndActorsTest(unittest.TestCase):
    def test_writer_tells_the_action_as_if_it_were_happening_now_then_the_lesson(self):
        text = read("linkedin-post-writer", "references/guided.md")
        self.assertIn("## Tense and who acts", text)
        self.assertIn("narrate the action as if it were happening now", text)
        self.assertIn("the tense built on the present, the equivalent of the English present perfect", text)
        self.assertIn("« J'ai commenté le post d'un prospect. Il a répondu. On a continué en message. »", text)
        self.assertIn("Avoid the plus-que-parfait (the past perfect", text)
        self.assertIn("keep the imparfait for the setting and habits only", text)
        self.assertIn("draw the lesson in the present", text)
        self.assertIn("Let a real person act in the text", text)
        self.assertIn("never invent a memory", text)
        self.assertIn("putting the reader in a situation", text)
        self.assertLess(text.index("## Tense and who acts"), text.index("## Find the story"))

    def test_analyzer_flags_abstract_text_and_advice_to_the_reader(self):
        text = read("linkedin-post-analyzer")
        self.assertIn("## Who acts", text)
        self.assertIn("**Abstract, nobody acts:**", text)
        self.assertIn("**Advice to the reader:**", text)
        self.assertIn("do not hunt every \"you\"", text)
        self.assertIn("never changing the score", text)
        self.assertIn("who-acts warnings in a separate block", text)

    def test_sales_applies_it_to_every_type(self):
        text = read("linkedin-post-writer-sales")
        self.assertIn("**Tense and who acts, in every type.**", text)
        self.assertIn("narrate the action as if it were happening now", text)
        self.assertIn("even in the PAS and Objection types", text)
        self.assertIn("The Calculation type keeps its exception", text)

    def test_every_writing_skill_and_reviewer_drops_the_plus_que_parfait(self):
        for skill in ("linkedin-post-writer", "linkedin-post-writer-sales", "linkedin-post-writer-from-image",
                      "linkedin-comment-writer-external", "linkedin-comment-writer-own", "linkedin-comment-writer-reply"):
            with self.subTest(skill=skill):
                self.assertIn("plus-que-parfait", read(skill))
                self.assertNotIn("told in the past tense", read(skill))
                reviewer = (ROOT / "skills" / skill / "references/reviewer.md").read_text(encoding="utf-8")
                self.assertIn("never in the plus-que-parfait", reviewer)
                self.assertIn("the imparfait only for setting and habits", reviewer)

    def test_no_private_data_or_em_dash(self):
        for skill in ("linkedin-post-writer", "linkedin-post-writer-sales", "linkedin-post-analyzer"):
            text = read(skill)
            for private in ("BarakaPresence", "Costco", "Kaba"):
                self.assertNotIn(private, text, skill)
            self.assertNotIn("\u2014", text, skill)


if __name__ == "__main__":
    unittest.main()
