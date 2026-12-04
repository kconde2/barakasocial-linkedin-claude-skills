from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import release

BASE = "https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/"


class ReleaseLinkTests(unittest.TestCase):
    def test_released_skill_link_and_label_move_to_new_version(self):
        text = f"Download [Topic Finder preview.19]({BASE}v0.1.0-preview.19/linkedin-topic-finder.zip) now."
        self.assertEqual(release.update_links(text, {"linkedin-topic-finder"}, "0.1.0-preview.20"),
                         f"Download [Topic Finder preview.20]({BASE}v0.1.0-preview.20/linkedin-topic-finder.zip) now.")

    def test_other_skills_and_former_names_stay(self):
        text = (f"[ZIP preview.19]({BASE}v0.1.0-preview.19/linkedin-image-meme.zip). "
                f"[Meme Finder preview.16]({BASE}v0.1.0-preview.16/linkedin-meme-finder.zip) "
                f"[linkedin-post-writer]({BASE}v0.1.0-preview.19/linkedin-post-writer.zip)")
        result = release.update_links(text, {"linkedin-image-meme"}, "0.1.0-preview.20")
        self.assertIn(f"[ZIP preview.20]({BASE}v0.1.0-preview.20/linkedin-image-meme.zip)", result)
        self.assertIn(f"[Meme Finder preview.16]({BASE}v0.1.0-preview.16/linkedin-meme-finder.zip)", result)
        self.assertIn(f"[linkedin-post-writer]({BASE}v0.1.0-preview.19/linkedin-post-writer.zip)", result)

    def test_guide_sentence_names_the_shared_version(self):
        text = "All five skills are on preview.19. Les cinq skills sont en preview.19."
        self.assertEqual(release.update_legacy_sentence(text, "0.1.0-preview.20"),
                         "All five skills are on preview.20. Les cinq skills sont en preview.20.")

    def test_current_documentation_links_point_to_existing_skills_or_former_names(self):
        skills = set(release.manifest.skill_names())
        for path in release.link_files():
            for match in release.LINK.finditer(path.read_text(encoding="utf-8")):
                self.assertTrue(match["skill"] in skills or match["skill"] == "linkedin-meme-finder", path)


if __name__ == "__main__":
    unittest.main()
