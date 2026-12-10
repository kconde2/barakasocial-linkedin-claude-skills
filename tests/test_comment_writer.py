"""linkedin-comment-writer: first-comment flow, one question, one comment, loop until liked, shared copies, outside catalogues."""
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

NAME = "linkedin-comment-writer"
SKILL = ROOT / "skills" / NAME
MASTER = ROOT / "skills/linkedin-post-writer/references"
DOC = ROOT / "docs/processus/10-premier-commentaire.md"
SHARED = ("process.md", "profile-schema.md", "personalization.md")
STEPS = ("### 1. Read the post", "### 2. One question", "### 3. Write one comment",
         "### 4. Loop until the author likes it", "### 5. Save (optional)")
# No product of the maintainer other than BarakaSocial, no post id, no personal figure from a private profile.
PRIVATE = (re.compile(r"Baraka(?!Social)[A-Z]\w+"), re.compile(r"\b\d{5,}\b"), re.compile(r"\bTJM\b"))


def section(text, title):
    return text.split(title, 1)[1].split("\n#", 1)[0]


class CommentWriterTest(unittest.TestCase):
    def setUp(self):
        self.skill = (SKILL / "SKILL.md").read_text()

    def test_exists_with_ordered_steps(self):
        self.assertIn(f"name: {NAME}", self.skill)
        self.assertRegex(self.skill, r'version: "0\.1\.0-preview\.(2[3-9]|[3-9][0-9])"')
        positions = [self.skill.index(step) for step in STEPS]
        self.assertEqual(positions, sorted(positions))

    def test_three_flows_available_and_asked_first(self):
        flows = section(self.skill, "## Flows")
        self.assertIn("| **First comment** (default) |", flows)
        self.assertEqual(flows.count("| Available |"), 3)
        for flow in ("| **Second comment** |", "| **Reply to a comment** |"):
            self.assertIn(flow, flows)
        self.assertIn('"What do you want to do?"', flows)
        self.assertIn("Skip it when the request already says it", flows)
        self.assertIn("## Second comment", self.skill)
        self.assertIn("## Reply to a comment", self.skill)

    def test_reply_needs_the_pasted_comment_and_a_confirmed_type(self):
        reply = section(self.skill, "## Reply to a comment")
        for needle in ("BarakaSocial does not read LinkedIn comments", "never imagine it",
                       "ask the author to confirm it", "**Question**", "**Agreement or testimony**",
                       "**Disagreement, nuance or objection**", "**Joke**", "**Hostile criticism**",
                       "A reply is never saved to BarakaSocial"):
            self.assertIn(needle, reply)

    def test_second_comment_is_never_saved(self):
        second = section(self.skill, "## Second comment")
        self.assertIn("BarakaSocial stores only the first comment", second)
        self.assertIn("never save a second comment there", second)

    def test_announced_link_is_mandatory_and_never_invented(self):
        read = section(self.skill, "### 1. Read the post")
        for needle in ("in the comments", "the link is mandatory", "never invent a URL"):
            self.assertIn(needle, read)
        self.assertIn("The announced link goes in, on its own line", section(self.skill, "### 3. Write one comment"))

    def test_one_question_with_three_angles_and_optional_material(self):
        question = section(self.skill, "### 2. One question")
        for needle in ("one native question call", "What the post does not say", "A funny story, funny tone.",
                       "A funny story told seriously", "**Material**, optional", "no, stay on an observation"):
            self.assertIn(needle, question)
        self.assertLess(question.index("What the post does not say"), question.index("A funny story, funny tone."))

    def test_never_an_invented_anecdote(self):
        question = section(self.skill, "### 2. One question")
        self.assertIn("A story angle needs true material from the author", question)
        self.assertIn("never an anecdote", question)
        self.assertIn("Never present an invented memory", section(self.skill, "## Boundaries"))

    def test_one_comment_shown_in_a_copy_card_or_text_block(self):
        write = section(self.skill, "### 3. Write one comment")
        for needle in ("One comment only", "Copy button", "::preview", "fenced code block tagged `text`",
                       "never paraphrased in prose"):
            self.assertIn(needle, write)

    def test_loop_until_liked_asked_after_the_comment_is_shown(self):
        loop = section(self.skill, "### 4. Loop until the author likes it")
        for needle in ("End the turn right after showing the comment", "not with a question card", "Do you like it?",
                       "Stay in this loop until the author likes it", "show the full comment again"):
            self.assertIn(needle, loop)

    def test_saves_only_with_explicit_agreement(self):
        save = section(self.skill, "### 5. Save (optional)")
        for needle in ("only with explicit agreement", "never publish or schedule", "Verify the saved text"):
            self.assertIn(needle, save)

    def test_shared_references_are_identical_copies(self):
        for ref in SHARED:
            with self.subTest(reference=ref):
                self.assertEqual((SKILL / "references" / ref).read_bytes(), (MASTER / ref).read_bytes())
        process = (MASTER / "process.md").read_text()
        self.assertIn(f"| {NAME} |", process)
        self.assertIn(f"first comment (linkedin-comment-writer)", process)

    def test_archive_reproducible_with_its_update_helper(self):
        with tempfile.TemporaryDirectory() as folder:
            first = package_skill(NAME, Path(folder) / "a.zip")
            second = package_skill(NAME, Path(folder) / "b.zip")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as bundle:
                self.assertEqual(bundle.namelist(), archive_names(NAME, ["SKILL.md"] + [f"references/{ref}" for ref in SHARED]))

    def test_stays_out_of_catalogues_until_published(self):
        # public-skills.json is rebuilt by release.py at publication: not checked here.
        for catalogue in ("updates.json", "image-updates.json"):
            self.assertNotIn(NAME, (ROOT / catalogue).read_text())

    def test_no_private_data_and_no_em_dash(self):
        for path in list(SKILL.rglob("*.md")) + [DOC]:
            text = path.read_text()
            self.assertNotIn("\u2014", text, path)
            for marker in PRIVATE:
                self.assertIsNone(marker.search(text), (path, marker.pattern))

    def test_readmes_linked_docs_and_french_typography(self):
        for readme in ("README.md", "README.fr.md"):
            self.assertIn(f"skills/{NAME}/{readme}", (ROOT / readme).read_text())
            self.assertRegex((SKILL / readme).read_text(), r"releases/download/v0\.1\.0-preview\.(2[3-9]|[3-9][0-9])/linkedin-comment-writer\.zip")
        self.assertIn("#10-premier-commentaire", (ROOT / "docs/processus/01-systeme.md").read_text())
        self.assertIn("```mermaid", DOC.read_text())
        for path in (SKILL / "README.fr.md", DOC, ROOT / "docs/guide.fr.md"):
            french = path.read_text()
            self.assertNotIn("\u2019", french)
            self.assertIsNone(re.search(r", (et|ou|ni|mais|donc|or|car) ", french), path)


if __name__ == "__main__":
    unittest.main()
