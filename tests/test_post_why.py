import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def read(skill, rel="SKILL.md"):
    return (SKILLS / skill / rel).read_text(encoding="utf-8")


class PostWhyTest(unittest.TestCase):
    def test_writer_finds_the_why_or_asks_one_optional_question(self):
        text = read("linkedin-post-writer", "references/guided.md")
        self.assertIn("## The why (why me, why this)", text)
        self.assertIn("What made you think of this? Did you live it, see it or hear it?", text)
        self.assertIn("none, write without it", text)
        self.assertIn("Never invent a scene or a memory", text)
        self.assertIn("Never make the author's product or offer the why", text)
        self.assertIn("A raw calculation or a hard figure can stand in for the why", text)

    def test_why_now_is_optional(self):
        self.assertIn("only when one exists, why now", read("linkedin-post-writer", "references/guided.md"))
        sales = read("linkedin-post-writer-sales")
        self.assertIn("only when one exists, why now", sales)
        self.assertIn("why tell it now only if a current fact exists", sales)

    def test_sales_why_is_the_scene_never_the_product(self):
        sales = read("linkedin-post-writer-sales")
        self.assertIn("The why is the scene", sales)
        self.assertIn("never the product", sales)

    def test_analyzer_warns_without_touching_the_score(self):
        text = read("linkedin-post-analyzer")
        self.assertIn("## The why", text)
        self.assertIn("**No why:**", text)
        self.assertIn("**Product why:**", text)
        self.assertIn("never let them change the score", text)
        self.assertIn('Do not flag timing ("why now")', text)

    def test_no_private_examples_or_em_dash(self):
        for skill in ("linkedin-post-writer", "linkedin-post-writer-sales", "linkedin-post-analyzer"):
            text = read(skill)
            for private in ("metro", "BarakaPresence", "Kaba"):
                self.assertNotIn(private, text, skill)
            self.assertNotIn("\u2014", text, skill)

    def test_why_may_stay_implicit(self):
        writer = read("linkedin-post-writer", "references/guided.md")
        self.assertIn("Always write the why in the brief, on its own line, marked said or implicit", writer)
        self.assertIn("do not force an explicit why", writer)
        self.assertIn("the why (the scene, said or implicit)", read("linkedin-post-writer-sales"))
        analyzer = read("linkedin-post-analyzer")
        self.assertIn("the reader cannot even guess why", analyzer)
        self.assertIn("An implicit why the reader can guess is not flagged", analyzer)


if __name__ == "__main__":
    unittest.main()
