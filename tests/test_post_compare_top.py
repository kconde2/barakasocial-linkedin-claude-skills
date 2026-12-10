"""linkedin-post-compare-top: a draft against the author's best posts of the same family, one priority fix, no prediction."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from package_skill import package_skill
from workflow_lock import archive_names

NAME = "linkedin-post-compare-top"
SKILL = ROOT / "skills" / NAME
MASTER = ROOT / "skills/linkedin-post-writer/references"
DOC = ROOT / "docs/processus/12-comparer-un-brouillon.md"
SHARED = ("process.md", "profile-schema.md", "personalization.md")
STEPS = ("## 1. Read the post", "## 2. Identify the family", "## 3. Find the reference posts",
         "## 4. Read the playbook", "## 5. Show the tables", "## 6. Verdict and one priority fix")
# No product of the maintainer other than BarakaSocial, no post id, no personal name or figure.
PRIVATE = (re.compile(r"Baraka(?!Social)[A-Z]\w+"), re.compile(r"\b\d{5,}\b"), re.compile(r"\bTJM\b"),
           re.compile(r"\bKaba\b"), re.compile(r"\bUlrik\b"), re.compile(r"\bSanna\b"))


def section(text, title):
    return text.split(title, 1)[1].split("\n## ", 1)[0]


def flow():
    return json.loads((SKILL / "scripts/flow.json").read_text(encoding="utf-8"))


class PostCompareTopSkillTest(unittest.TestCase):
    def setUp(self):
        self.skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")

    def test_exists_with_trigger_and_ordered_steps(self):
        self.assertIn(f"name: {NAME}", self.skill)
        self.assertRegex(self.skill, r'version: "0\.1\.0-preview\.(2[7-9]|[3-9][0-9])"')
        self.assertIn('"where does this draft stand against my best posts?"', self.skill)
        positions = [self.skill.index(step) for step in STEPS]
        self.assertEqual(positions, sorted(positions))

    def test_distinct_from_writer_analyzer_and_review(self):
        for needle in ("Distinct from linkedin-post-writer", "names no reference post", "linkedin-post-analyzer",
                       "linkedin-performance-review"):
            self.assertIn(needle, self.skill)

    def test_reads_only_the_named_post_and_published_posts(self):
        reading = section(self.skill, "## Account reading")
        for needle in ("direct request to read", "the named post", "published posts with their statistics",
                       "Nothing else", "writes nothing to the account"):
            self.assertIn(needle, reading)
        read = section(self.skill, "## 1. Read the post")
        for needle in ("`get_post`", "scheduled date", "within 48 hours", "pasted text"):
            self.assertIn(needle, read)

    def test_family_has_four_axes(self):
        family = section(self.skill, "## 2. Identify the family")
        for needle in ("**Topic**", "**Form**", "**Opening mechanism**", "**Posture**", "calculation", "scene",
                       "dialogue", "caricature", "news", "list", "inference"):
            self.assertIn(needle, family)

    def test_references_are_observations_not_causes(self):
        refs = section(self.skill, "## 3. Find the reference posts")
        for needle in ("3 to 5", "`find_reference_posts`", "read its current schema", "`list_posts`",
                       "favor the best posts", "**close by topic**", "**close by form**", "Never show an internal label such as `late`",
                       "never a cause", "No BarakaSocial connector"):
            self.assertIn(needle, refs)

    def test_only_confirmed_playbook_lines_are_ingredients(self):
        playbook = section(self.skill, "## 4. Read the playbook")
        for needle in ("~/.config/barakasocial/writing-playbook.md", "read-only, never package or publish it",
                       "**Confirmed**", "hypotheses stay hints", "A missing playbook is normal"):
            self.assertIn(needle, playbook)

    def test_two_tables_with_their_columns(self):
        tables = section(self.skill, "## 5. Show the tables")
        self.assertIn("| Post (start of the first line) | Impressions | Against the author's history | Date | What its opening does | Close by |", tables)
        self.assertIn("| Ingredient | Best / weakest (playbook) | In this post | Line quoted from this post |", tables)
        for needle in ("✅ present", "❌ absent", "⚠️ partial", "never as a forecast", "No reach prediction"):
            self.assertIn(needle, tables)

    def test_top_post_means_close_first_then_relative_performance(self):
        refs = section(self.skill, "## 3. Find the reference posts")
        for needle in ("Select by closeness first", "same opening mechanism", "never becomes a reference because it performed well",
                       "relative to the author's median for the same quarter", "the method the author's playbook states",
                       "only have raw impressions, say so", "Never use a universal threshold", "**close by opening**"):
            self.assertIn(needle, refs)
        self.assertNotRegex(refs.replace("over 1,000 or 2,000 impressions is a good post", ""), r"\b[12],?000 impressions")

    def test_discovery_path_is_read_on_references_and_on_the_draft(self):
        tables = section(self.skill, "## 5. Show the tables")
        self.assertIn("| Post | What the reader learns in the opening | What they still want to understand | Where the rest answers or adds (quoted line) |", tables)
        for needle in ("2 or 3 closest references and for the draft", "nowhere: the rest repeats the opening", "an observation, not a rule"):
            self.assertIn(needle, tables)
        verdict = section(self.skill, "## 6. Verdict and one priority fix")
        for needle in ("on the corrected version", "may give the result upfront", "explanation, a proof or a consequence",
                       "nothing to discover", "move up only what opens the question"):
            self.assertIn(needle, verdict)
        self.assertIn("its discovery path", section(self.skill, "## Next step"))

    def test_one_priority_fix_smallest_first_and_no_invention(self):
        verdict = section(self.skill, "## 6. Verdict and one priority fix")
        for needle in ("one sentence", "ONE priority fix", "smallest fix that needs no new fact",
                       "best line up to the opening", "only when it invents nothing", "`voice`, `avoid`",
                       "ask the exact question", "Never invent", "Regardez, puis dites go ou donnez votre choix",
                       "`flow.py offer"):
            self.assertIn(needle, verdict)

    def test_next_step_routes_without_writing(self):
        nxt = section(self.skill, "## Next step")
        for needle in ("references/process.md", "linkedin-post-writer", "`fix`", "`refine`", "postId",
                       "explicit yes", "Give the missing fact", "goes back to the verdict", "linkedin-post-analyzer",
                       "routed mode", "Stop here", "../<skill>/SKILL.md", "AskUserQuestion", "`clarify`",
                       "flow.py offer", "--choice", "never a direct write", "No other action is offered here"):
            self.assertIn(needle, nxt)
        boundaries = section(self.skill, "## Boundaries")
        self.assertIn("never writes to the account", boundaries)
        self.assertIn("predicts no reach", boundaries)


class PostCompareTopFlowTest(unittest.TestCase):
    def test_direct_and_routed_modes(self):
        spec = flow()
        self.assertEqual(set(spec["modes"]), {"direct", "routed"})
        direct, routed = spec["modes"]["direct"], spec["modes"]["routed"]
        self.assertEqual(direct["steps"], ["read", "family", "references", "playbook", "tables", "verdict", "next"])
        self.assertEqual(routed["steps"][:-1], direct["steps"][:-1])
        self.assertEqual(routed["steps"][-1], "handback")
        self.assertEqual(direct["loops"], {"next": ["verdict", "read"]})
        self.assertTrue(spec["steps"]["next"]["author"])
        self.assertFalse(spec["steps"]["next"]["skippable"])
        for step in ("references", "playbook"):
            self.assertTrue(spec["steps"][step]["skippable"])
        for step in ("read", "family", "tables", "verdict"):
            self.assertFalse(spec["steps"][step]["skippable"])
        self.assertIn("find_reference_posts", spec["steps"]["references"]["do"])
        self.assertIn("jamais une cause", spec["steps"]["references"]["do"])
        self.assertIn("lignes Confirmed", spec["steps"]["playbook"]["do"])
        self.assertIn("jamais une prévision", spec["steps"]["tables"]["do"])
        self.assertIn("UNE seule correction prioritaire", spec["steps"]["verdict"]["do"])
        self.assertIn("ce skill n'écrit jamais dans le compte", spec["steps"]["next"]["do"])
        self.assertEqual(list(spec["steps"]["next"]["choices"]), ["apply", "fact", "analyze", "remember", "stop"])
        self.assertEqual(spec["steps"]["next"]["choices"]["apply"]["handoff"], "linkedin-post-writer")
        self.assertEqual(spec["steps"]["next"]["choices"]["fact"]["loop"], "verdict")
        self.assertIn("flow.py offer", spec["steps"]["verdict"]["do"])
        self.assertIn("go n'est pas un choix", spec["steps"]["next"]["do"])

    def test_engine_is_the_shared_copy(self):
        self.assertEqual((SKILL / "scripts/flow.py").read_bytes(),
                         (ROOT / "skills/linkedin-post-writer/scripts/flow.py").read_bytes())


class PostCompareTopRealFlowTest(unittest.TestCase):
    """The real flow.py of the skill, on a temporary state folder (never ~/.cache/barakasocial/flow)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_flow(self, *args):
        env = dict(os.environ, BARAKASOCIAL_FLOW_DIR=self.tmp.name, PYTHONDONTWRITEBYTECODE="1")
        return subprocess.run([sys.executable, str(SKILL / "scripts/flow.py"), *args, "--id", "test-benchmark"],
                              capture_output=True, text=True, env=env)

    def ok(self, *args):
        result = self.run_flow(*args)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def refused(self, *args):
        result = self.run_flow(*args)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("GATE", result.stderr)

    def reach_verdict(self, mode="direct"):
        self.assertIn("Étape 1/7", self.ok("start", mode))
        self.ok("author", "Compare ce brouillon à mes meilleurs posts du même type")
        self.refused("done", "tables")
        for step in ("read", "family", "references"):
            self.ok("done", step)
        self.ok("skip", "playbook", "--reason", "pas de playbook")
        self.ok("done", "tables")
        self.assertIn("Étape 6/7 · verdict", self.ok("done", "verdict"))

    def test_next_needs_the_author_words_and_the_missing_fact_loops_to_the_verdict(self):
        self.reach_verdict()
        self.refused("done", "next")
        self.refused("done", "next", "--answer", "appliquer la correction")
        self.ok("author", "Le client a dit : on garde l'ancien devis")
        self.ok("back", "verdict", "--answer", "on garde l'ancien devis")
        self.refused("done", "next")
        self.ok("done", "verdict")
        self.refused("done", "next", "--choice", "apply", "--answer", "go")   # nothing offered yet
        offer = self.ok("offer", "apply", "stop", "analyze")
        self.assertIn("Suite possible : 1. Appliquer la correction (Post Writer) (recommandé)", offer)
        self.assertIn("3. Arrêter ici. Regardez, puis dites go ou donnez votre choix.", offer)   # stop always last
        self.ok("author", "go")
        self.refused("done", "next", "--choice", "1", "--answer", "go")   # go asks for the card, never picks
        self.ok("author", "applique la correction")
        out = self.ok("done", "next", "--choice", "1", "--answer", "applique la correction")
        self.assertIn("Relais vers linkedin-post-writer", out)
        self.assertIn("ne fait pas cette action lui-même", out)
        self.assertIn("terminé", out)
        self.assertTrue((Path(self.tmp.name) / "test-benchmark.json").exists())

    def test_only_declared_choices_can_be_offered_or_picked(self):
        self.reach_verdict()
        self.refused("offer", "schedule")
        self.refused("offer", "save", "apply")
        self.ok("offer", "fact", "apply")
        self.ok("author", "programme-le demain")
        self.refused("done", "next", "--choice", "schedule", "--answer", "programme-le demain")
        self.refused("done", "next", "--choice", "analyze", "--answer", "programme-le demain")   # not offered

    def test_fact_choice_loops_to_the_verdict_and_analysis_keeps_next_open(self):
        self.reach_verdict()
        self.ok("offer", "fact", "analyze")
        self.ok("author", "Le client a dit : on garde l'ancien devis")
        out = self.ok("done", "next", "--choice", "fact", "--answer", "on garde l'ancien devis")
        self.assertIn("retour à « verdict »", out)
        self.ok("done", "verdict")
        self.ok("offer", "apply", "analyze")
        self.ok("author", "lance l'analyse officielle")
        out = self.ok("done", "next", "--choice", "analyze", "--answer", "lance l'analyse officielle")
        self.assertIn("reste ouverte", out)
        self.refused("offer", "analyze")   # already done in this flow
        self.ok("offer", "apply")
        self.ok("author", "arrête là")
        self.assertIn("terminé", self.ok("done", "next", "--choice", "stop", "--answer", "arrête là"))

    def test_every_line_carries_the_trail(self):
        self.ok("start", "direct")
        out = self.ok("done", "read")
        self.assertIn("Étape 1/7 · post ✓ (✓ post › ● famille › ○ références", out)
        self.ok("done", "family")
        self.assertIn("✓ références › – playbook › ● tableaux › ○ verdict › ○ suite)", self.skip_refs())
        status = self.ok("status")
        self.assertIn("Parcours : ✓ post › ✓ famille", status)

    def skip_refs(self):
        self.ok("done", "references")
        return self.ok("skip", "playbook", "--reason", "pas de playbook")

    def test_routed_mode_hands_back_without_question(self):
        self.reach_verdict("routed")
        self.refused("done", "next")
        self.refused("back", "verdict", "--answer", "Compare ce brouillon")
        self.assertIn("terminé", self.ok("done", "handback"))


class PostCompareTopPackagingTest(unittest.TestCase):
    def test_shared_references_are_identical_copies(self):
        for ref in SHARED:
            with self.subTest(reference=ref):
                self.assertEqual((SKILL / "references" / ref).read_bytes(), (MASTER / ref).read_bytes())
        process = (MASTER / "process.md").read_text(encoding="utf-8")
        self.assertIn(f"| {NAME} |", process)
        self.assertIn("Compare top = linkedin-post-compare-top", process)
        self.assertIn("compare with the author's best posts of the same family (linkedin-post-compare-top)", process)

    def test_archive_reproducible_with_its_update_helper(self):
        # Ships the more-updates.json helper (archive_names adds it), never the updates.json one.
        with tempfile.TemporaryDirectory() as folder:
            first = package_skill(NAME, Path(folder) / "a.zip")
            second = package_skill(NAME, Path(folder) / "b.zip")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as bundle:
                names = bundle.namelist()
                self.assertEqual(names, archive_names(NAME, ["SKILL.md"] + [f"references/{ref}" for ref in SHARED]))
                self.assertFalse(any("README" in n for n in names))

    def test_published_in_public_manifest_only(self):
        # Published since 0.1.0-preview.27: listed in the public manifest, never in the update catalogues.
        self.assertIn(NAME, (ROOT / "public-skills.json").read_text(encoding="utf-8"))
        for catalogue in ("updates.json", "image-updates.json"):
            self.assertNotIn(NAME, (ROOT / catalogue).read_text(encoding="utf-8"))

    def test_skill_md_in_english_and_no_private_data_or_em_dash(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for french in (" le post ", " avec ", " les posts ", " sans "):
            self.assertNotIn(french, skill.split("## Workflow lock", 1)[1].replace("Regardez, puis dites go ou donnez votre choix", ""))
        for path in list(SKILL.rglob("*.md")) + [DOC, SKILL / "scripts/flow.json"]:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, path)
            for marker in PRIVATE:
                self.assertIsNone(marker.search(text), (path, marker.pattern))

    def test_readmes_docs_and_french_typography(self):
        for readme in ("README.md", "README.fr.md"):
            self.assertIn(f"skills/{NAME}/{readme}", (ROOT / readme).read_text(encoding="utf-8"))
            self.assertRegex((SKILL / readme).read_text(encoding="utf-8"),
                             r"releases/download/v0\.1\.0-preview\.(2[7-9]|[3-9][0-9])/linkedin-post-compare-top\.zip")
        for doc in ("01-systeme.md", "02-ecrire-un-post.md"):
            self.assertIn("#12-comparer-un-brouillon", (ROOT / "docs/processus" / doc).read_text(encoding="utf-8"))
        self.assertIn("```mermaid", DOC.read_text(encoding="utf-8"))
        self.assertTrue((ROOT / "docs/processus/flows" / f"{NAME}.md").exists())
        for path in (SKILL / "README.fr.md", DOC, ROOT / "docs/guide.fr.md", ROOT / "README.fr.md"):
            french = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2019", french, path)
            self.assertIsNone(re.search(r", (et|ou|ni|mais|donc|or|car) ", french), path)


if __name__ == "__main__":
    unittest.main()
