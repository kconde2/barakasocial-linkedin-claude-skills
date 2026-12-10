"""linkedin-onboarding: profile sections, objectives table, shared copies, write only after validation."""
from pathlib import Path
import json
import re
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_skill import package_skill
from workflow_lock import archive_names

NAME = "linkedin-onboarding"
SKILL = ROOT / "skills" / NAME
MASTER = ROOT / "skills/linkedin-post-writer/references"
SECTIONS = ("who_i_am", "target", "proof", "offer", "references")
SCHEMA_SKILLS = sorted(p.parent.parent.name for p in (ROOT / "skills").glob("*/references/profile-schema.md"))


class OnboardingTest(unittest.TestCase):
    def setUp(self):
        self.skill = (SKILL / "SKILL.md").read_text()
        self.schema = (MASTER / "profile-schema.md").read_text()
        self.process = (MASTER / "process.md").read_text()

    def test_ships_identical_shared_references(self):
        self.assertIn(NAME, SCHEMA_SKILLS)
        self.assertEqual(len(SCHEMA_SKILLS), 13)
        for name in SCHEMA_SKILLS:
            for ref in ("profile-schema.md", "personalization.md", "process.md"):
                with self.subTest(skill=name, ref=ref):
                    self.assertEqual((ROOT / "skills" / name / "references" / ref).read_bytes(), (MASTER / ref).read_bytes())

    def test_archive_with_its_update_helper(self):
        # Ships the more-updates.json helper (archive_names adds it), never the updates.json one.
        with tempfile.TemporaryDirectory() as folder:
            first = package_skill(NAME, Path(folder) / "a.zip")
            second = package_skill(NAME, Path(folder) / "b.zip")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as bundle:
                self.assertEqual(bundle.namelist(), archive_names(NAME, ["SKILL.md", "references/personalization.md",
                                                                       "references/process.md", "references/profile-schema.md"]))
        self.assertRegex(self.skill, r'version: "0\.1\.0-preview\.(2[0-9]|[3-9][0-9])"')

    def test_schema_lists_every_section_and_its_fields(self):
        for key in SECTIONS:
            self.assertIn(f"(`{key}`)", self.schema)
            self.assertIn(f"`{key}`", self.skill)
        for field in ("`identity`", "`editorial.proof`", "`editorial.references`", "`onboarding`", "`editorial.objectives`",
                      "`not_borrowed`", "`mechanism`", "`buyer`", "`problem`", "`stake`"):
            self.assertIn(field, self.schema)
        for status in ('"done"', '"partial"', '"skipped"'):
            self.assertIn(status, self.schema)
        self.assertIn("`source` (required", self.schema)
        self.assertIn("A proof without a source is not saved", self.schema)

    def test_objectives_require_cumulative_sections(self):
        table = self.schema.split("### Objectives and required sections", 1)[1].split("###", 1)[0]
        rows = dict(re.findall(r"^\| `(\w+)` \| [^|]+ \| ([^|]+) \|$", table, re.M))
        expected = {"discovery": ["who_i_am"], "trust": ["who_i_am", "target"],
                    "expertise": ["who_i_am", "target", "proof"],
                    "opportunities": ["who_i_am", "target", "proof", "offer"]}
        self.assertEqual({k: [s.strip() for s in v.split(",")] for k, v in rows.items()}, expected)
        self.assertIn("`references` is optional for every objective", table)

    def test_schema_example_stays_version_1_json(self):
        example = json.loads(re.search(r"```json\n(.*?)```", self.schema, re.S)[1])
        self.assertEqual(example["schema_version"], 1)
        self.assertTrue(set(example["onboarding"]["sections"]) <= set(SECTIONS))
        for entry in example["editorial"]["proof"]:
            self.assertTrue(entry["source"])

    def test_writes_only_after_explicit_validation(self):
        write = self.skill.split("## 4. Validate, then write", 1)[1].split("\n## ", 1)[0]
        for needle in ("explicit agreement", "Silence", "Merge and verify", "onboarding.sections", "nothing was saved"):
            self.assertIn(needle, write)
        self.assertIn("at most 3 questions", self.skill.lower())
        self.assertIn("inferred", self.skill)
        self.assertIn("never invent", self.skill.lower())

    def test_just_in_time_mode_hands_back_to_the_caller(self):
        self.assertIn("**Just in time**", self.skill)
        self.assertIn("**Full**", self.skill)
        self.assertIn("hand back to the calling skill", self.skill)
        rule = self.process.split("## Missing profile section", 1)[1].split("\n## ", 1)[0]
        for needle in ("never a prerequisite", "continue without", "resume the interrupted task exactly where it stopped",
                       "3 questions at most", "linkedin-onboarding", "explicit agreement", "invented facts"):
            self.assertIn(needle, rule)
        self.assertIn("Onboarding (step 0)", self.process)

    def test_stays_out_of_catalogues_until_published(self):
        for catalogue in ("updates.json", "image-updates.json"):
            self.assertNotIn(NAME, (ROOT / catalogue).read_text())

    def test_readmes_linked_and_french_typography(self):
        for readme in ("README.md", "README.fr.md"):
            self.assertIn(f"skills/{NAME}/{readme}", (ROOT / readme).read_text())
        french = (SKILL / "README.fr.md").read_text()
        self.assertNotIn("\u2014", french)
        self.assertIsNone(re.search(r", (et|ou|ni|mais|donc|or|car) ", french))


if __name__ == "__main__":
    unittest.main()
