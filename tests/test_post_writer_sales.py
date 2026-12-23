"""linkedin-post-writer-sales: 5 beats, routing from Post Writer, shared copies, no invented person, price or link."""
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

NAME = "linkedin-post-writer-sales"
SKILL = ROOT / "skills" / NAME
WRITER = ROOT / "skills/linkedin-post-writer"
SHARED = ("process.md", "profile-schema.md", "personalization.md", "voices.md")
BEATS = ("**Human story in tension.**", "**The why.**", "**The turn and the transformation.**",
         "**The proof.**", "**The offer.**")
# No product of the maintainer other than BarakaSocial, no post id, no personal figure from a private profile.
PRIVATE = (re.compile(r"Baraka(?!Social)[A-Z]\w+"), re.compile(r"\b\d{5,}\b"), re.compile(r"\bTJM\b"))


class PostSalesTest(unittest.TestCase):
    def setUp(self):
        self.skill = (SKILL / "SKILL.md").read_text()
        self.writer = (WRITER / "SKILL.md").read_text() + (WRITER / "references/guided.md").read_text()
        self.beats = self.skill.split("## The 5 beats", 1)[1].split("\n## ", 1)[0]

    def test_five_beats_in_order(self):
        positions = [self.beats.index(beat) for beat in BEATS]
        self.assertEqual(positions, sorted(positions))
        for needle in ("none is skipped", "that's me", "money, time, family, risk", "before and after",
                       "editorial.proof", "editorial.offers", "price", "link", "first comment",
                       "reduce reach", "sign-ups", "useful to a reader who never buys"):
            self.assertIn(needle, self.beats)

    def test_never_an_invented_person(self):
        self.assertIn("Never an invented person presented as real", self.beats)
        self.assertIn("agreed", self.beats)
        self.assertIn("Never fill a cell with an invented fact", self.skill)
        self.assertIn("Never present an invented person", self.skill)

    def test_price_link_and_proof_never_invented(self):
        self.assertIn("Never invent a price, a link", self.beats)
        self.assertIn("ask for it", self.beats)
        self.assertIn("Never invented, never rounded up", self.beats)
        self.assertIn("check it with the author", self.beats)
        self.assertIn("facts to confirm", self.skill)

    def test_choices_profile_and_series(self):
        for needle in ("2 or 3 human stories", "| Person", "| Tension", "| Transformation", "| Proof available",
                       "| To confirm", "several forms", "**Chronology**", "**Before / after in blocks**",
                       "**The number that falls**", "**Dialogue**", "3 versions", "copyable blocks",
                       "references/voices.md", "AskUserQuestion", "clarify", "one post at a time",
                       "Vary the human stories and the proofs", "~/.config/barakasocial/writing-playbook.md",
                       "Missing profile section", "linkedin-onboarding", "explicit agreement"):
            self.assertIn(needle, self.skill)
        next_step = self.skill.split("## End of writing", 1)[1]
        for needle in ("linkedin-image-finder", "linkedin-post-analyzer", "draft", "next sales post", "stop here"):
            self.assertIn(needle, next_step)

    def test_offer_sheet_angle_and_nine_types(self):
        section = self.skill.split("## 1. Offer sheet, angle and type", 1)[1].split("\n## ", 1)[0]
        for needle in ("**Offer sheet.**", "promise", "transformation (from → to)", "not for whom", "unique mechanism",
                       "price and link", "objections (with the beliefs behind them)", "triggers", "desires",
                       "social proof (with its source)", "`editorial.offers`", "marked inferred", "contradictions",
                       "is a candidate, not a fact", "**Angle.**", "ONE element of the sheet",
                       "never reuse the angle of a previous post", "**Type.**", "keeps the 5 beats as its spine",
                       "Ask angle and type in one call, one block each"):
            self.assertIn(needle, section)
        types = ("Human story / transformation", "Problem, agitation, solution", "Calculation / ROI", "Customer case",
                 "Behind the scenes", "Demonstration", "Objection", "Contrarian", "Announcement")
        rows = [line for line in section.splitlines() if line.startswith("| ") and not line.startswith("| Type")
                and not line.startswith("| ---")]
        self.assertEqual([row.split(" | ")[0][2:] for row in rows], list(types))
        self.assertLess(self.skill.index("## 1. Offer sheet"), self.skill.index("## 2. Human stories"))

    def test_material_is_collected_per_beat(self):
        section = self.skill.split("## 2b. Collect the material (interview)", 1)[1].split("\n## ", 1)[0]
        for needle in ("one question block per beat", "5 questions at most", "marked inferred", "multi-select",
                       "contradict", "names the conflict", "fixed core", "recap"):
            self.assertIn(needle, section)
        self.assertLess(self.skill.index("## 2b."), self.skill.index("## 3. Form"))

    def test_end_of_writing_saves_then_asks_for_an_image(self):
        section = self.skill.split("## End of writing: save, then image", 1)[1].split("\n## ", 1)[0]
        save, image = section.index("**Save?**"), section.index("**Image?**")
        self.assertLess(save, image)
        for needle in ("all versions", "only the chosen one", "without a date", "or stop",
                       "linkedin-image-finder", "confirmed by the author", "Campaigns, dates and scheduling are not part"):
            self.assertIn(needle, section)

    def test_post_writer_routes_sales_posts_here(self):
        routing = self.writer.split("## Post type and routing", 1)[1].split("\n## ", 1)[0]
        for needle in (NAME, "`opportunities`", "offer", "../linkedin-post-writer-sales/SKILL.md", "specialist is missing",
                       "rather than claiming to have run it", "may join this table later"):
            self.assertIn(needle, routing)
        self.assertLess(self.writer.index("## Post type and routing"), self.writer.index("## Find the story"))
        self.assertNotIn("## Opportunity and sales posts", self.writer)
        finished = self.writer.split("## Finished post supplied", 1)[1].split("\n## ", 1)[0]
        self.assertIn("5 beats of linkedin-post-writer-sales", finished)

    def test_topic_finder_and_process_point_here(self):
        finder = (ROOT / "skills/linkedin-topic-finder/SKILL.md").read_text()
        self.assertIn(NAME, finder.split("## Opportunity topics", 1)[1].split("\n## ", 1)[0])
        self.assertIn(NAME, finder.split("## Next step", 1)[1])
        process = (WRITER / "references/process.md").read_text()
        self.assertIn(f"| {NAME} |", process)
        self.assertIn("routes by post type", process)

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
        self.assertRegex(self.skill, r'version: "0\.1\.0-preview\.(2[0-9]|[3-9][0-9])"')

    def test_stays_out_of_catalogues_until_published(self):
        for catalogue in ("updates.json", "image-updates.json"):
            self.assertNotIn(NAME, (ROOT / catalogue).read_text())

    def test_no_private_data(self):
        texts = [p.read_text() for p in SKILL.rglob("*.md")] + [(ROOT / "docs/processus/08-post-de-vente.md").read_text()]
        for text in texts:
            for marker in PRIVATE:
                self.assertIsNone(marker.search(text), marker.pattern)

    def test_readmes_linked_and_french_typography(self):
        for readme in ("README.md", "README.fr.md"):
            self.assertIn(f"skills/{NAME}/{readme}", (ROOT / readme).read_text())
        for path in (SKILL / "README.fr.md", ROOT / "docs/processus/08-post-de-vente.md"):
            french = path.read_text()
            self.assertNotIn("\u2014", french)
            self.assertNotIn("\u2019", french)
            self.assertIsNone(re.search(r", (et|ou|ni|mais|donc|or|car) ", french), path)


if __name__ == "__main__":
    unittest.main()
