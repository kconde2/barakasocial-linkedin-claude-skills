"""linkedin-post-writer-from-image: routing from Post Writer, key rules, shared copies, outside catalogues, no private data."""
from pathlib import Path
import re
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_skill import package_skill
from workflow_lock import archive_names

NAME = "linkedin-post-writer-from-image"
SKILL = ROOT / "skills" / NAME
WRITER = ROOT / "skills/linkedin-post-writer"
DOC = ROOT / "docs/processus/09-post-depuis-une-image.md"
SHARED = ("process.md", "profile-schema.md", "personalization.md")
STEPS = ("## 1. Read the image", "## 2. Check the image", "## 3. Link it to the author", "## 4. Three angles",
         "## 5. One question for true material", "## 6. Write", "## 7. Adapt the image (optional)")
# No product of the maintainer other than BarakaSocial, no post id, no personal figure from a private profile.
PRIVATE = (re.compile(r"Baraka(?!Social)[A-Z]\w+"), re.compile(r"\b\d{5,}\b"), re.compile(r"\bTJM\b"))


def section(text, title):
    return text.split(title, 1)[1].split("\n## ", 1)[0]


class PostFromImageTest(unittest.TestCase):
    def setUp(self):
        self.skill = (SKILL / "SKILL.md").read_text()
        self.writer = (WRITER / "SKILL.md").read_text()

    def test_exists_and_follows_the_naming(self):
        self.assertTrue(NAME.startswith("linkedin-post-writer-"))
        self.assertIn(f"name: {NAME}", self.skill)
        self.assertRegex(self.skill, r'version: "0\.1\.0-preview\.(2[2-9]|[3-9][0-9])"')
        self.assertIn("specialist of linkedin-post-writer", self.skill)
        positions = [self.skill.index(step) for step in STEPS]
        self.assertEqual(positions, sorted(positions))

    def test_post_writer_routes_images_here(self):
        routing = section(self.writer, "## Post type and routing")
        self.assertIn(f"| **From an image** |", routing)
        self.assertIn(f"| {NAME} |", routing)
        self.assertIn(f"../{NAME}/SKILL.md", routing)
        process = (WRITER / "references/process.md").read_text()
        self.assertIn(f"| {NAME} |", process)
        self.assertIn(f"from an image the author has ──> {NAME}", process)

    def test_text_does_not_describe_the_image(self):
        write = section(self.skill, "## 6. Write")
        for needle in ("**The text tells what the image does not show**", "Never \"In this image we see",
                       "never re-list the image's labels", "refer to the image lightly",
                       "not in both with the same words"):
            self.assertIn(needle, write)

    def test_one_optional_question_and_no_invented_memory(self):
        question = section(self.skill, "## 5. One question for true material")
        for needle in ("ONE optional question", "in the same call as the angles", "no, write it as an observation",
                       "as if it were happening now", "never the plus-que-parfait", "Never invent a scene, a quote, a figure or a date"):
            self.assertIn(needle, question)
        self.assertIn("Never present an invented memory", section(self.skill, "## Boundaries"))

    def test_original_post_is_credited_and_never_copied(self):
        check = section(self.skill, "## 2. Check the image")
        for needle in ("look for that original post", "credit its author", "first comment", "agreement",
                       "pick another one", "Never copy the original post's text", "keep its credits and watermarks"):
            self.assertIn(needle, check)

    def test_three_angles_include_a_tribute_and_the_why_is_never_the_product(self):
        self.assertIn("a tribute to the people the image depicts", section(self.skill, "## 4. Three angles"))
        why = section(self.skill, "## 3. Link it to the author")
        self.assertIn("said or implicit", why)
        self.assertIn("is never the why", why)

    def test_adapting_the_image_is_optional_and_next_step(self):
        adapt = section(self.skill, "## 7. Adapt the image (optional)")
        self.assertIn("Keeping it unchanged is a valid choice", adapt)
        self.assertIn("linkedin-image-meme", adapt)
        nxt = self.skill.split("## Next step", 1)[1]
        for needle in ("references/process.md", "linkedin-post-analyzer", "no date",
                       "linkedin-takeaway-line", "stop here"):
            self.assertIn(needle, nxt)
        self.assertRegex(nxt, r"explicit agreement|explicit yes|fresh yes|a yes given after")

    def test_shared_references_are_identical_copies(self):
        for ref in SHARED:
            with self.subTest(reference=ref):
                self.assertEqual((SKILL / "references" / ref).read_bytes(), (WRITER / "references" / ref).read_bytes())

    def test_archive_reproducible_with_its_update_helper(self):
        with tempfile.TemporaryDirectory() as folder:
            first = package_skill(NAME, Path(folder) / "a.zip")
            second = package_skill(NAME, Path(folder) / "b.zip")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as bundle:
                self.assertEqual(bundle.namelist(), archive_names(NAME, ["SKILL.md"] + [f"references/{ref}" for ref in SHARED]))

    def test_stays_out_of_catalogues_until_published(self):
        for catalogue in ("updates.json", "image-updates.json"):
            self.assertNotIn(NAME, (ROOT / catalogue).read_text())

    def test_no_private_data_and_no_em_dash(self):
        paths = list(SKILL.rglob("*.md")) + [DOC]
        for path in paths:
            text = path.read_text()
            self.assertNotIn("\u2014", text, path)
            for marker in PRIVATE:
                self.assertIsNone(marker.search(text), (path, marker.pattern))

    def test_readmes_linked_docs_and_french_typography(self):
        for readme in ("README.md", "README.fr.md"):
            self.assertIn(f"skills/{NAME}/{readme}", (ROOT / readme).read_text())
            self.assertIn(f"../{NAME}/{readme}", (WRITER / readme).read_text())
        self.assertIn("#09-post-depuis-une-image", (ROOT / "docs/processus/02-ecrire-un-post.md").read_text())
        self.assertIn("```mermaid", DOC.read_text())
        for path in (SKILL / "README.fr.md", DOC):
            french = path.read_text()
            self.assertNotIn("\u2019", french)
            self.assertIsNone(re.search(r", (et|ou|ni|mais|donc|or|car) ", french), path)


if __name__ == "__main__":
    unittest.main()
