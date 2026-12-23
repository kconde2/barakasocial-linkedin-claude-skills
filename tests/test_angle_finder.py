"""linkedin-angle-finder: distinct angles from given material, author's criteria, choice asked, writer wiring, shared copies, outside catalogues."""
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

NAME = "linkedin-angle-finder"
SKILL = ROOT / "skills" / NAME
WRITER = ROOT / "skills/linkedin-post-writer"
MASTER = WRITER / "references"
DOC = ROOT / "docs/processus/11-trouver-un-angle.md"
SHARED = ("process.md", "profile-schema.md", "personalization.md")
OWN = ("leviers.md",)
LEVER_FAMILIES = ("## Émotion forte", "## Curiosité", "## Surprise", "## Pertinence", "## Valeur", "## Preuve",
                  "## Identité", "## Conflit / opinion")
STEPS = ("## 1. Read the material", "## 2. Find the angles", "## 3. Sort the angles",
         "## 4. Show the table and let the author choose", "## 5. Unlock the angle (when needed)",
         "## 6. Author position (when needed)", "## 7. Angle brief")
EMOTIONS = ("laughter", "recognition", "pride", "anger", "compassion", "curiosity", "surprise", "nostalgia",
            "fear or worry", "hope or inspiration", "indignation", "relief", "FOMO", "shame or embarrassment",
            "empathy", "admiration", "jealousy or envy", "frustration", "excitement")
# No product of the maintainer other than BarakaSocial, no post id, no personal figure from a private profile.
PRIVATE = (re.compile(r"Baraka(?!Social)[A-Z]\w+"), re.compile(r"\b\d{5,}\b"), re.compile(r"\bTJM\b"),
           re.compile(r"\bKaba\b"), re.compile(r"\bUlrik\b"), re.compile(r"\bSanna\b"))


def section(text, title):
    return text.split(title, 1)[1].split("\n## ", 1)[0]


def flow(skill_dir):
    return json.loads((skill_dir / "scripts/flow.json").read_text(encoding="utf-8"))


class AngleFinderSkillTest(unittest.TestCase):
    def setUp(self):
        self.skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")

    def test_exists_with_trigger_and_ordered_steps(self):
        self.assertIn(f"name: {NAME}", self.skill)
        self.assertRegex(self.skill, r'version: "0\.1\.0-preview\.(2[7-9]|[3-9][0-9])"')
        self.assertIn("Use when material exists and the author wants angles before writing.", self.skill)
        positions = [self.skill.index(step) for step in STEPS]
        self.assertEqual(positions, sorted(positions))

    def test_distinct_from_topic_finder(self):
        self.assertIn("Distinct from linkedin-topic-finder", self.skill)
        self.assertIn("finds what to talk about", self.skill)

    def test_an_angle_is_a_discussion_not_a_way_of_telling(self):
        angles = section(self.skill, "## 2. Find the angles")
        self.assertIn("open a different discussion, even with the same ending", angles)
        self.assertIn("are not angles", angles)
        self.assertIn("form and voice steps", angles)
        self.assertIn("Telling angle 1 as a dialogue or as a joke is the same angle", angles)

    def test_emotions_come_from_facts(self):
        angles = section(self.skill, "## 2. Find the angles")
        for emotion in EMOTIONS:
            self.assertIn(emotion, angles)
        self.assertIn("must arise from a fact in the material", angles)
        self.assertIn("Never manufacture outrage, an enemy or a false consensus", angles)

    def test_levers_catalogue_turns_the_material(self):
        angles = section(self.skill, "## 2. Find the angles")
        for needle in ("[the levers catalogue](references/leviers.md)", "is not an angle",
                       "The warnings of the author's playbook override the catalogue"):
            self.assertIn(needle, angles)
        levers = (SKILL / "references/leviers.md").read_text(encoding="utf-8")
        positions = [levers.index(family) for family in LEVER_FAMILIES]
        self.assertEqual(positions, sorted(positions))
        for needle in ("FOMO (peur de rater quelque chose)", "parcours problème → tentative → résultat",
                       "« Je ne suis pas d'accord avec… »", "« nous » plutôt que « vous »",
                       "Les avertissements du playbook de l'auteur l'emportent sur ce catalogue.",
                       "n'est pas un angle"):
            self.assertIn(needle, levers)

    def test_two_lists_possible_and_to_unlock(self):
        angles = section(self.skill, "## 2. Find the angles")
        for needle in ("**Possible angles**", "**Angles to unlock**", "exact question to ask the author",
                       "An angle to unlock is never written while its fact is missing",
                       "joins the possible angles", "what a third party felt or thought"):
            self.assertIn(needle, angles)
        sort = section(self.skill, "## 3. Sort the angles")
        for needle in ('"stronger with: <fact>"', "Show at most 3 angles to unlock", "5 to 6 possible angles"):
            self.assertIn(needle, sort)
        show = section(self.skill, "## 4. Show the table and let the author choose")
        self.assertIn("| Angle to unlock | What the post would really be about | Target emotion | "
                      "Missing fact (exact question to the author) | "
                      "Where the fact would come from (author or external source) |", show)
        self.assertIn('the angles to unlock (each marked "to unlock")', show)
        unlock = section(self.skill, "## 5. Unlock the angle (when needed)")
        for needle in ("end the turn and wait", "`--answer`", "becomes a possible angle", "`back choice`",
                       "Never write the angle on a guessed fact"):
            self.assertIn(needle, unlock)

    def test_one_second_rule_separates_understood_and_resolved(self):
        angles = section(self.skill, "## 2. Find the angles")
        for needle in ("*Understood immediately*", "*Resolved immediately*", "no ambiguous wording",
                       "no obligation to delay the answer", "only proven on the written text"):
            self.assertIn(needle, angles)

    def test_stance_angles_need_the_author_position(self):
        angles = section(self.skill, "## 2. Find the angles")
        self.assertIn("**to validate**", angles)
        self.assertIn("never write it as the author's view until the author confirms it", angles)
        self.assertIn("Without a yes", section(self.skill, "## 6. Author position (when needed)"))

    def test_provenance_and_gaps(self):
        read = section(self.skill, "## 1. Read the material")
        for needle in ("**Sourced fact**", "**Author experience**", "**Author position**", "**Inference**",
                       "central missing fact", "Never invent a scene, figure, quote"):
            self.assertIn(needle, read)

    def test_five_to_six_angles_in_a_table_with_the_columns(self):
        sort = section(self.skill, "## 3. Sort the angles")
        self.assertIn("Default to 5 to 6 possible angles", sort)
        self.assertIn("fewer when the material honestly supports fewer", sort)
        show = section(self.skill, "## 4. Show the table and let the author choose")
        self.assertIn("| Angle | What the post is really about | Target emotion (from which fact) | "
                      "Open question that holds reading | Reader action and likely comment | Risk or missing fact |", show)

    def test_recommendation_and_native_choice_after_reading(self):
        show = section(self.skill, "## 4. Show the table and let the author choose")
        for needle in ("recommend one angle with its reason in one line", "author's own real position",
                       "name the main angle and which others serve as contrast or proof",
                       "Regardez, puis dites go ou donnez votre choix", "AskUserQuestion", "request_user_input",
                       "`clarify`", '"other angles", "my own angle", "stop"', "Selection is not permission to draft"):
            self.assertIn(needle, show)

    def test_brief_carries_every_decision(self):
        brief = section(self.skill, "## 7. Angle brief")
        for needle in ("**Material** with provenance", "**Chosen angle**", "**Target emotion**", "**Open question**",
                       "**Reader action**", "**Author position**", "**Gaps**"):
            self.assertIn(needle, brief)

    def test_playbook_read_only_and_no_writes(self):
        self.assertIn("~/.config/barakasocial/writing-playbook.md", self.skill)
        self.assertIn("read-only, never package or publish it", self.skill)
        boundaries = section(self.skill, "## Boundaries")
        self.assertIn("never drafts, saves, schedules or publishes", boundaries)

    def test_next_step_writer_or_handback(self):
        nxt = section(self.skill, "## Next step")
        for needle in ("references/process.md", "linkedin-post-writer", "linkedin-post-writer-sales",
                       "Routed: hand the angle brief back", "stop here", "../<skill>/SKILL.md"):
            self.assertIn(needle, nxt)


class AngleFinderFlowTest(unittest.TestCase):
    def test_direct_and_routed_modes(self):
        spec = flow(SKILL)
        self.assertEqual(set(spec["modes"]), {"direct", "routed"})
        self.assertEqual(spec["modes"]["direct"]["steps"][-1], "next")
        self.assertEqual(spec["modes"]["routed"]["steps"][-1], "handback")
        for mode in spec["modes"].values():
            self.assertLess(mode["steps"].index("sort"), mode["steps"].index("choice"))
            self.assertEqual(mode["loops"]["choice"], ["angles"])
        self.assertTrue(spec["steps"]["choice"]["author"])
        self.assertFalse(spec["steps"]["choice"]["skippable"])
        self.assertTrue(spec["steps"]["position"]["skippable"])
        for mode in spec["modes"].values():
            self.assertEqual(mode["steps"].index("choice") + 1, mode["steps"].index("unlock"))
            self.assertLess(mode["steps"].index("unlock"), mode["steps"].index("brief"))
            self.assertEqual(mode["loops"]["unlock"], ["choice"])
        unlock = spec["steps"]["unlock"]
        self.assertTrue(unlock["author"] and unlock["consent"] and unlock["autoskip"] and unlock["skippable"])
        for step in ("angles", "sort", "choice"):
            self.assertIn("angles à débloquer", spec["steps"][step]["do"])
        for needle in ("angles possibles", "question exacte", "d'où viendrait le fait"):
            self.assertIn(needle, spec["steps"]["choice"]["do"])
        self.assertIn("plus fort avec : <fait>", spec["steps"]["sort"]["do"])
        self.assertIn("references/leviers.md", spec["steps"]["angles"]["do"])

    def test_writer_finds_the_angle_before_the_story(self):
        spec = flow(WRITER)
        steps = spec["modes"]["full"]["steps"]
        self.assertEqual(steps.index("angle") + 1, steps.index("story"))
        self.assertLess(steps.index("material"), steps.index("angle"))
        rule = spec["steps"]["angle"]
        self.assertTrue(rule["author"] and rule["skippable"])
        for needle in ("linkedin-angle-finder", "mode routed", "../linkedin-angle-finder/SKILL.md",
                       "skill absent", "proposer de l'installer", "5 à 6 angles", "à valider", "--answer",
                       "sauter en citant ses mots"):
            self.assertIn(needle, rule["do"])
        self.assertIn("l'angle choisi", spec["steps"]["story"]["do"])
        self.assertIn("angle", spec["modes"]["full"]["loops"]["story"])


class AngleFinderUnlockPathTest(unittest.TestCase):
    """The real flow.py of the skill, on a temporary state folder: an angle to unlock needs a fresh answer."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_flow(self, *args):
        env = dict(os.environ, BARAKASOCIAL_FLOW_DIR=self.tmp.name, PYTHONDONTWRITEBYTECODE="1")
        return subprocess.run([sys.executable, str(SKILL / "scripts/flow.py"), *args, "--id", "test-unlock"],
                              capture_output=True, text=True, env=env)

    def ok(self, *args):
        result = self.run_flow(*args)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def refused(self, *args):
        result = self.run_flow(*args)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("GATE", result.stderr)

    def reach_choice(self, mode="direct"):
        self.ok("start", mode)
        self.ok("author", "Voici mon actu, trouve les angles")
        for step in ("read", "angles", "sort"):
            self.ok("done", step)
        self.ok("author", "angle à débloquer 2")
        self.ok("done", "choice", "--answer", "angle à débloquer 2")

    def test_unlock_needs_a_fresh_answer_before_the_brief(self):
        self.reach_choice()
        self.refused("done", "brief")
        self.refused("done", "unlock")
        self.refused("done", "unlock", "--answer", "angle à débloquer 2")
        self.ok("author", "Oui, je l'ai vécu en mars avec un client qui a refusé la facture")
        self.ok("done", "unlock", "--answer", "je l'ai vécu en mars avec un client qui a refusé la facture")
        self.ok("skip", "position", "--reason", "angle sans prise de position")
        self.ok("done", "brief")
        self.refused("offer", "schedule")
        self.assertIn("1. Écrire cet angle (Post Writer) (recommandé)", self.ok("offer", "write", "other", "stop"))
        self.ok("author", "go")
        self.refused("done", "next", "--choice", "write", "--answer", "go")
        self.ok("author", "écris-le")
        out = self.ok("done", "next", "--choice", "1", "--answer", "écris-le")
        self.assertIn("Relais vers linkedin-post-writer", out)
        self.assertIn("terminé", out)

    def test_no_fact_goes_back_to_the_choice(self):
        self.reach_choice("routed")
        self.ok("author", "Je n'ai pas cette scène, prends un autre angle")
        self.ok("back", "choice", "--answer", "prends un autre angle")
        self.refused("done", "unlock")
        self.ok("author", "angle 1")
        self.ok("done", "choice", "--answer", "angle 1")
        self.ok("skip", "unlock", "--reason", "angle possible choisi")
        self.ok("skip", "position", "--reason", "angle sans prise de position")
        self.ok("done", "brief")
        self.assertIn("terminé", self.ok("done", "handback"))


class WriterWiringTest(unittest.TestCase):
    def setUp(self):
        self.writer = (WRITER / "SKILL.md").read_text(encoding="utf-8") + (WRITER / "references/guided.md").read_text()

    def test_find_the_angle_section_before_the_story(self):
        self.assertLess(self.writer.index("## Find the angle"), self.writer.index("## Find the story"))
        angle = section(self.writer, "## Find the angle")
        for needle in ("linkedin-angle-finder", "`routed`", "../linkedin-angle-finder/SKILL.md",
                       "If the skill is missing, say so and offer to install it", "5 to 6 distinct angles",
                       "different discussion, even with the same ending", "quoting the author's words"):
            self.assertIn(needle, angle)
        self.assertIn("state the story for the chosen angle", section(self.writer, "## Find the story"))

    def test_one_second_readability_in_writer_and_reviewer(self):
        write = section(self.writer, "## Write")
        self.assertIn("understood on first reading", write)
        self.assertIn("Never delay an answer to create suspense", write)
        reviewer = (MASTER / "reviewer.md").read_text(encoding="utf-8")
        self.assertIn("**Understood in 1 second.**", reviewer)
        self.assertIn("no ambiguous wording", reviewer)
        self.assertIn("No minimum reveal position", reviewer)


class AngleFinderPackagingTest(unittest.TestCase):
    def test_shared_references_are_identical_copies(self):
        for ref in SHARED:
            with self.subTest(reference=ref):
                self.assertEqual((SKILL / "references" / ref).read_bytes(), (MASTER / ref).read_bytes())
        process = (MASTER / "process.md").read_text(encoding="utf-8")
        self.assertIn(f"| {NAME} |", process)
        self.assertIn("Angle = linkedin-angle-finder", process)
        self.assertIn("| Angle | linkedin-angle-finder", process)
        self.assertIn("angle first (linkedin-angle-finder, routed)", process)

    def test_archive_reproducible_with_its_update_helper(self):
        # Ships the more-updates.json helper (archive_names adds it), never the updates.json one.
        with tempfile.TemporaryDirectory() as folder:
            first = package_skill(NAME, Path(folder) / "a.zip")
            second = package_skill(NAME, Path(folder) / "b.zip")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as bundle:
                self.assertEqual(bundle.namelist(), archive_names(NAME, ["SKILL.md"] + [f"references/{ref}" for ref in SHARED + OWN]))

    def test_published_in_public_manifest_only(self):
        # Published since 0.1.0-preview.27: listed in the public manifest, never in the update catalogues.
        self.assertIn(NAME, (ROOT / "public-skills.json").read_text(encoding="utf-8"))
        for catalogue in ("updates.json", "image-updates.json"):
            self.assertNotIn(NAME, (ROOT / catalogue).read_text(encoding="utf-8"))

    def test_no_private_data_and_no_em_dash(self):
        for path in list(SKILL.rglob("*.md")) + [DOC, SKILL / "scripts/flow.json"]:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, path)
            for marker in PRIVATE:
                self.assertIsNone(marker.search(text), (path, marker.pattern))

    def test_readmes_linked_docs_and_french_typography(self):
        for readme in ("README.md", "README.fr.md"):
            self.assertIn(f"skills/{NAME}/{readme}", (ROOT / readme).read_text(encoding="utf-8"))
            self.assertRegex((SKILL / readme).read_text(encoding="utf-8"),
                             r"releases/download/v0\.1\.0-preview\.(2[7-9]|[3-9][0-9])/linkedin-angle-finder\.zip")
        self.assertIn("#11-trouver-un-angle", (ROOT / "docs/processus/01-systeme.md").read_text(encoding="utf-8"))
        self.assertIn("#11-trouver-un-angle", (ROOT / "docs/processus/02-ecrire-un-post.md").read_text(encoding="utf-8"))
        self.assertIn("```mermaid", DOC.read_text(encoding="utf-8"))
        for path in (SKILL / "README.fr.md", DOC, ROOT / "docs/guide.fr.md", ROOT / "README.fr.md"):
            french = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2019", french, path)
            self.assertIsNone(re.search(r", (et|ou|ni|mais|donc|or|car) ", french), path)


if __name__ == "__main__":
    unittest.main()
