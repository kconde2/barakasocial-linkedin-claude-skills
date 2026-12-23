import importlib.util
from pathlib import Path
import tempfile
import unittest
import zipfile
from workflow_lock import archive_names

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("package_skill", ROOT / "scripts/package_skill.py")
packaging = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packaging)

NAME = "linkedin-takeaway-line"


class TakeawayLineTest(unittest.TestCase):
    def test_archive_is_reproducible_with_its_update_helper(self):
        # Ships the more-updates.json helper (archive_names adds it), never the updates.json one.
        with tempfile.TemporaryDirectory() as directory:
            first = packaging.package_skill(NAME, Path(directory) / "a.zip")
            second = packaging.package_skill(NAME, Path(directory) / "b.zip")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as bundle:
                self.assertEqual(bundle.namelist(), archive_names(NAME, ["SKILL.md", "references/personalization.md", "references/process.md", "references/profile-schema.md"]))
                text = bundle.read(f"{NAME}/SKILL.md").decode()
        self.assertRegex(text, r'version: "0\.1\.0-preview\.(2[0-9]|[3-9][0-9])"')
        self.assertIn("~/.config/barakasocial/writing-playbook.md", text)
        self.assertIn("Never rewrite the whole post", text)
        self.assertIn("AskUserQuestion", text)

    def test_shares_the_personalization_contract(self):
        for ref in ("personalization.md", "profile-schema.md"):
            with self.subTest(reference=ref):
                self.assertEqual((ROOT / "skills" / NAME / "references" / ref).read_bytes(), (ROOT / "skills/linkedin-post-writer/references" / ref).read_bytes())

    def test_stays_out_of_published_update_catalogues(self):
        for catalogue in ("updates.json", "image-updates.json"):
            self.assertNotIn(NAME, (ROOT / catalogue).read_text())

    def test_post_writer_only_flags_and_points_here(self):
        text = (ROOT / "skills/linkedin-post-writer/references/guided.md").read_text()
        section = text.split("## Takeaway line", 1)[1].split("\n\n", 2)[1]
        self.assertIn(NAME, section)
        self.assertNotIn("propose 3 candidates", section)

    def test_readmes_are_linked_from_the_catalogue(self):
        for readme, page in (("README.md", "README.md"), ("README.fr.md", "README.fr.md")):
            self.assertIn(f"skills/{NAME}/{page}", (ROOT / readme).read_text())
        french = (ROOT / "skills" / NAME / "README.fr.md").read_text()
        self.assertNotIn("\u2014", french)


if __name__ == "__main__":
    unittest.main()
