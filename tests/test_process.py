from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "linkedin-topic-finder", "linkedin-hook-generator", "linkedin-post-writer", "linkedin-takeaway-line",
    "linkedin-post-analyzer", "linkedin-profile-optimizer", "linkedin-performance-review",
    "linkedin-image-finder", "linkedin-image-meme", "linkedin-image-infographic", "linkedin-onboarding",
    "linkedin-post-writer-sales", "linkedin-image-meme-programmerhumor", "linkedin-image-meme-imgflip",
    "linkedin-post-writer-from-image", "linkedin-comment-writer", "linkedin-angle-finder",
    "linkedin-comment-writer-external", "linkedin-comment-writer-own", "linkedin-comment-writer-reply",
    "linkedin-image-photo", "linkedin-image-meme-caption",
    "linkedin-post-compare-top", "linkedin-preferences", "linkedin-image-meme-human",
)
SOURCE = ROOT / "skills/linkedin-post-writer/references/process.md"


class SharedProcessTest(unittest.TestCase):
    def test_every_skill_ships_an_identical_process_map(self):
        self.assertEqual(sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir()), sorted(SKILLS))
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertEqual((ROOT / "skills" / name / "references/process.md").read_bytes(), SOURCE.read_bytes())

    def test_process_map_covers_every_skill_and_the_save_rules(self):
        text = SOURCE.read_text()
        for name in SKILLS:
            self.assertIn(name, text)
        for needle in ("## End of every run", "## Save to BarakaSocial", "stop here", "explicit agreement",
                       "Never schedule, never publish", "../<skill>/SKILL.md", "AskUserQuestion", "not installed"):
            self.assertIn(needle, text)

    def test_process_explains_how_to_show_a_post(self):
        text = SOURCE.read_text()
        self.assertIn("## Showing a post", text)
        section = text.split("## Showing a post", 1)[1].split("\n## ", 1)[0]
        for needle in ("label outside", "alone inside a code block", "exactly as it will be published",
                       "One block per version", "side by side", "Copy button", "::preview", "terminal client",
                       "A single post always goes in a code block"):
            self.assertIn(needle, section)

    def test_every_skill_points_to_the_process_and_has_a_next_step(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text()
                self.assertIn("references/process.md", text)
                self.assertIn("next step", text.lower())
                self.assertRegex(text, r'version: "0\.1\.0-preview\.(2[0-9]|[3-9][0-9])"')

    def test_post_writer_has_a_finished_post_entry(self):
        text = (ROOT / "skills/linkedin-post-writer/SKILL.md").read_text()
        section = text.split("## Finished post supplied", 1)[1].split("\n## ", 1)[0]
        for needle in ("do not rewrite it", "No invented scene or memory", "Who speaks", "opposite the reader",
                       "Punchline", "Takeaway line", "No external link, no promotion", "writing playbook",
                       "Rewrite nothing until the user picks"):
            self.assertIn(needle, section)

    def test_image_finder_recommends_saving_and_drops_the_default_journal(self):
        text = (ROOT / "skills/linkedin-image-finder/SKILL.md").read_text()
        step = text.split("## 7.", 1)[1].split("\n## ", 1)[0]
        self.assertIn("save the post and its image as a draft in BarakaSocial", step)
        self.assertIn("references/process.md", step)
        self.assertIn("only when the user asks", step)
        self.assertIn("never schedule or publish", step)

    def test_skills_that_offer_saving_require_explicit_agreement(self):
        for name in SKILLS:
            text = (ROOT / "skills" / name / "SKILL.md").read_text()
            if "as a draft in BarakaSocial" in text:
                with self.subTest(skill=name):
                    self.assertRegex(text, r"explicit agreement|explicit yes|fresh yes|a yes given after")
                    self.assertNotIn("schedule the post", text.lower())

if __name__ == "__main__":
    unittest.main()