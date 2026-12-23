"""Emotion at the centre, customer quotes in sales posts, and the reviewer respecting the author's validated lines."""
import json
import unittest
from pathlib import Path

from workflow_lock import WITH_TEXT_CHECK

ROOT = Path(__file__).resolve().parents[1]
WRITERS = ("linkedin-post-writer", "linkedin-post-writer-sales", "linkedin-post-writer-from-image")


def read(skill, rel="SKILL.md"):
    return (ROOT / "skills" / skill / rel).read_text(encoding="utf-8")


class EmotionTest(unittest.TestCase):
    def test_writer_puts_the_emotion_in_the_brief(self):
        text = read("linkedin-post-writer", "references/guided.md")
        self.assertIn("## The emotion at the centre", text)
        self.assertIn("the target emotion the reader should feel", text)
        self.assertIn("who or what stands opposite (a person, a camp, a belief)", text)
        self.assertIn("It can be carried by the text or by the image.", text)
        self.assertIn("Generic hope or motivation", text)
        self.assertIn("A post whose emotion is absent or weak is not ready", text)
        self.assertIn("Emotion does not save a post about the author's own tool or a post with an external link", text)
        self.assertIn("pick 2 to 4 of the author's own validated posts that use the same mechanism", text)
        self.assertIn("never their wording", text)
        self.assertLess(text.index("## The emotion at the centre"), text.index("## Find the story"))

    def test_sales_and_from_image_keep_the_emotion_at_the_centre(self):
        sales = read("linkedin-post-writer-sales")
        self.assertIn("**Emotion at the centre, in every type.**", sales)
        self.assertIn("the target emotion and who or what stands opposite", sales)
        self.assertIn("emotion does not save a post about the author's own tool or with a link", sales)
        image = read("linkedin-post-writer-from-image")
        self.assertIn("**The emotion is at the centre**", image)
        self.assertIn("the image may carry it", image)

    def test_reviewers_flag_flat_without_inventing(self):
        for skill in (*WRITERS, "linkedin-comment-writer-external", "linkedin-comment-writer-own", "linkedin-comment-writer-reply"):
            with self.subTest(skill=skill):
                reviewer = read(skill, "references/reviewer.md")
                self.assertIn("**Emotion.**", reviewer)
                self.assertIn("`flat`", reviewer)
                self.assertIn("never an invented fact or feeling", reviewer)
                self.assertIn("a failed emotion check starts with `flat`", reviewer)

    def test_analyzer_reports_emotion_beside_the_score(self):
        text = read("linkedin-post-analyzer")
        self.assertIn("## Emotion", text)
        self.assertIn("as a separate signal next to the official score", text)
        self.assertIn("never send it for calculation unless the current tool schema has a field for it", text)
        self.assertIn("flagged `flat`", text)
        self.assertIn("the emotion signal (which, how strong, where it comes from) beside the score", text)


class CustomerQuotesTest(unittest.TestCase):
    def test_sales_quotes_reviews_word_for_word(self):
        text = read("linkedin-post-writer-sales")
        self.assertIn("**Customer quotes:**", text)
        self.assertIn("word for word from a source checked in this session", text)
        self.assertIn("first name by default", text)
        self.assertIn("« […] »", text)
        self.assertIn("never rephrase a quote", text)
        self.assertIn("written about another product than the one sold in the post", text)
        reviewer = read("linkedin-post-writer-sales", "references/reviewer.md")
        self.assertIn("a rephrased quote fails", reviewer)


class ValidatedLinesTest(unittest.TestCase):
    def test_every_reviewer_respects_the_author_lines(self):
        for skill in WITH_TEXT_CHECK:
            with self.subTest(skill=skill):
                reviewer = read(skill, "references/reviewer.md")
                self.assertIn("Always pass the reviewer the lines the author wrote or explicitly validated in this conversation", reviewer)
                self.assertIn("never ask to change them for style, tone", reviewer)
                self.assertIn("flag them only for a factual problem", reviewer)
                self.assertIn("passing it the lines the author wrote or explicitly validated in this conversation", read(skill))
                flow = json.loads(read(skill, "scripts/flow.json"))
                reviews = [s["do"] for s in flow["steps"].values() if s.get("do", "").startswith("relecture du contrat")]
                self.assertTrue(reviews)
                for do in reviews:
                    self.assertIn("lignes écrites ou validées par l'auteur", do)

    def test_no_private_data_or_em_dash(self):
        for skill in WITH_TEXT_CHECK:
            for rel in ("SKILL.md", "references/reviewer.md"):
                text = read(skill, rel).replace("no em dash (\u2014)", "")
                for private in ("BarakaPresence", "Kaba", "content-ops"):
                    self.assertNotIn(private, text, skill)
                self.assertNotIn("\u2014", text, skill)


if __name__ == "__main__":
    unittest.main()
