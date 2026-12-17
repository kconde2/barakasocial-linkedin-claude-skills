"""Image Meme routes the meme sources to four specialists: ProgrammerHumor, Imgflip, Human faces and Captioned montage."""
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

ROUTER = "linkedin-image-meme"
SPECIALISTS = ("linkedin-image-meme-programmerhumor", "linkedin-image-meme-imgflip", "linkedin-image-meme-human")
ALL_SOURCES = (*SPECIALISTS, "linkedin-image-meme-caption")
SHARED = ("panels.md", "process.md")
# No other product of the maintainer than BarakaSocial, no post id, no personal figure.
PRIVATE = (re.compile(r"Baraka(?!Social)[A-Z]\w+"), re.compile(r"\b\d{5,}\b"), re.compile(r"\bTJM\b"),
           re.compile(r"\bKaba\b"), re.compile(r"\d+ ?(€|k€|impressions)"))


def read(name, path="SKILL.md"):
    return (ROOT / "skills" / name / path).read_text()


class MemeSourcesTest(unittest.TestCase):
    def test_specialists_exist_and_are_named_after_the_router(self):
        for name in SPECIALISTS:
            with self.subTest(skill=name):
                self.assertTrue(name.startswith(ROUTER + "-"))
                text = read(name)
                self.assertIn(f"name: {name}\n", text)
                self.assertRegex(text, r'version: "0\.1\.0-preview\.(2[0-9]|[3-9][0-9])"')
                self.assertIn("search specialist of linkedin-image-meme", text)
                for readme in ("README.md", "README.fr.md"):
                    self.assertTrue((ROOT / "skills" / name / readme).exists())

    def test_router_lists_its_specialists(self):
        text = read(ROUTER)
        for name in ALL_SOURCES:
            self.assertIn(f"| {name} |", text)
        self.assertIn("../<specialist>/SKILL.md", text)
        self.assertIn("If a specialist is missing, say so and offer to install it", text)
        self.assertIn("Adding a source means adding one row and its specialist", text)

    def test_sources_are_a_multiple_choice_with_a_count_per_source(self):
        meme = read(ROUTER)
        sources = meme.split("## 1. Sources and count", 1)[1].split("\n## ", 1)[0]
        for needle in ("multiple-choice", "ProgrammerHumor first", "no separate \"both\" option",
                       "The count applies to EACH source ticked", "3 + 3 = 6",
                       "Never fill one source's quota with another's results", "Never pick a source silently"):
            self.assertIn(needle, sources)
        self.assertLess(meme.index("| ProgrammerHumor |"), meme.index("| Imgflip |"))
        finder = read("linkedin-image-finder")
        for needle in ("multiple-choice block", "**ProgrammerHumor**", "listed first", "**Imgflip**",
                       "there is no separate \"both\" option", "the count applies to each source ticked"):
            self.assertIn(needle, finder)
        self.assertLess(finder.index("**ProgrammerHumor**"), finder.index("**Imgflip** (blank"))

    def test_one_table_per_source_shown_before_choosing(self):
        meme = read(ROUTER)
        for needle in ("one table per source, ProgrammerHumor first", "Look, then go, then choose",
                       "::preview", "Never fall back to a list of large images"):
            self.assertIn(needle, meme)
        for name in ("linkedin-image-finder", "linkedin-image-infographic"):
            text = read(name)
            self.assertIn("::preview", text, name)
            self.assertIn("then say go", text, name)

    def test_no_repetition(self):
        meme = read(ROUTER)
        self.assertIn("No repeats across the tables", meme)
        self.assertIn("never one already used in the campaign or series", meme)
        self.assertIn("Never re-propose a rejected meme", meme)
        for name in SPECIALISTS:
            text = read(name)
            self.assertIn("already used in the same campaign or series", text, name)
            self.assertIn("last 30 days", text, name)
            self.assertIn("more than one very common classic per table", text, name)

    def test_specialists_search_only_their_source_and_hand_back(self):
        ph, imgflip, human = (read(name) for name in SPECIALISTS)
        self.assertIn("programmerhumor.io/search?q=", ph)
        self.assertNotIn("imgflip.com/memetemplates", ph)
        self.assertIn("imgflip.com/memetemplates", imgflip)
        self.assertIn("no Imgflip API", imgflip)
        self.assertIn("political, sexual", ph)
        self.assertIn("native web tools and authorized albums", human)
        for text in (ph, imgflip, human):
            self.assertIn("The router displays the table and asks", text)
            self.assertIn("## Next step", text)
            self.assertIn("references/process.md", text)
            self.assertRegex(text, r"explicit agreement|explicit yes|fresh yes|a yes given after")

    def test_shared_copies_are_identical(self):
        for name in SPECIALISTS:
            for ref in SHARED:
                with self.subTest(skill=name, reference=ref):
                    self.assertEqual((ROOT / "skills" / name / "references" / ref).read_bytes(),
                                     (ROOT / "skills" / ROUTER / "references" / ref).read_bytes())
        process = read("linkedin-post-writer", "references/process.md")
        for name in SPECIALISTS:
            self.assertIn(f"| {name} |", process)

    def test_archives_are_reproducible_and_complete(self):
        for name in SPECIALISTS:
            with self.subTest(skill=name), tempfile.TemporaryDirectory() as folder:
                first = package_skill(name, Path(folder) / "a.zip")
                second = package_skill(name, Path(folder) / "b.zip")
                self.assertEqual(first.read_bytes(), second.read_bytes())
                with zipfile.ZipFile(first) as bundle:
                    files = ["SKILL.md"] + [f"references/{ref}" for ref in SHARED]
                    if name == "linkedin-image-meme-human":
                        files.extend(["references/reaction-pairs.md", "scripts/human.py"])
                    self.assertEqual(bundle.namelist(), archive_names(name, files))

    def test_caption_renderer_is_scoped_to_its_own_archive(self):
        from package_skill import RENDERERS, SCRIPTS
        renderer = "scripts/caption.py"
        self.assertNotIn(renderer, SCRIPTS)
        self.assertEqual([name for name, script in RENDERERS.items() if script == renderer],
                         ["linkedin-image-meme-caption"])

    def test_stay_out_of_catalogues_until_published(self):
        for catalogue in ("updates.json", "image-updates.json"):
            text = (ROOT / catalogue).read_text()
            for name in ALL_SOURCES:
                self.assertNotIn(name, text, catalogue)

    def test_readmes_linked_and_french_typography(self):
        for readme in ("README.md", "README.fr.md"):
            root = (ROOT / readme).read_text()
            for name in SPECIALISTS:
                self.assertIn(f"skills/{name}/{readme}", root)
                self.assertIn(f"../{name}/{readme}", read(ROUTER, readme))
        french = [ROOT / "docs/processus/04-meme.md", ROOT / "README.fr.md"]
        french += [ROOT / "skills" / name / "README.fr.md" for name in (*SPECIALISTS, ROUTER)]
        for path in french:
            text = path.read_text()
            self.assertNotIn("\u2014", text, path)
            self.assertIsNone(re.search(r", (et|ou|ni|mais|donc|or|car) ", text), path)

    def test_process_doc_shows_the_routing(self):
        doc = (ROOT / "docs/processus/04-meme.md").read_text()
        for needle in ("```mermaid", "Image Meme ProgrammerHumor", "Image Meme Imgflip", "Image Meme Caption", "choix multiple",
                       "valable pour chaque source", "#03-trouver-une-image"):
            self.assertIn(needle, doc)

    def test_no_private_data(self):
        paths = [p for name in (*SPECIALISTS, ROUTER) for p in (ROOT / "skills" / name).rglob("*.md")]
        paths.append(ROOT / "docs/processus/04-meme.md")
        for path in paths:
            text = path.read_text()
            for marker in PRIVATE:
                self.assertIsNone(marker.search(text), (path, marker.pattern))


if __name__ == "__main__":
    unittest.main()
