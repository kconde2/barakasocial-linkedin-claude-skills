"""Third update family: more-updates.json for the 19 skills outside updates.json and image-updates.json.

Published helpers of the two older families raise "Unknown skill in catalog" for any name outside their
allowlist, which makes the whole catalog unavailable to them. So these skills never enter those catalogs:
they get their own catalog, helper copy and cache.
"""
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_more_update_catalog as more_builder
import image_skill_updates as image
import more_skill_updates as more
from package_skill import package_skill
import skill_updates as legacy
from workflow_lock import MORE_UPDATES

HELPER = ROOT / "scripts/more_skill_updates.py"
IMAGE_PUBLISHED_ALLOWLIST = ("linkedin-image-finder", "linkedin-meme-finder")
SECTION = ("## Updates\n\nFollow [the shared update workflow](references/updates.md) at invocation when client "
           "capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. "
           "Never block the requested work or replace files without the user's approval.")


def skill_files(name, version):
    return {"SKILL.md": f'---\nname: {name}\ndescription: Test\nmetadata:\n  version: "{version}"\n---\n'.encode(),
            "references/rules.md": b"rules"}


def zipped(name, files):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for path, value in files.items():
            archive.writestr(f"{name}/{path}", value)
    return buffer.getvalue()


def record(name, version, files, notes="Note"):
    data = zipped(name, files)
    return {"url": f"{more.REPOSITORY}/releases/download/v{version}/{name}.zip", "sha256": more.digest(data),
            "files": {p: more.digest(v) for p, v in files.items()}, "notes": notes}, data


class FamilyTest(unittest.TestCase):
    def test_family_is_the_nineteen_skills_and_disjoint_from_older_families(self):
        self.assertEqual(more.SKILLS, MORE_UPDATES)
        self.assertEqual(len(more.SKILLS), 19)
        self.assertFalse(set(more.SKILLS) & set(legacy.SKILLS))
        self.assertFalse(set(more.SKILLS) & set(IMAGE_PUBLISHED_ALLOWLIST))
        every = {p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists()}
        self.assertEqual(every, set(more.SKILLS) | set(legacy.SKILLS) | {"linkedin-image-finder"})

    def test_helper_copies_are_identical_within_each_family(self):
        for name in more.SKILLS:
            with self.subTest(skill=name):
                self.assertEqual((ROOT / "skills" / name / "scripts/skill_updates.py").read_bytes(), HELPER.read_bytes())
        for name in legacy.SKILLS:
            self.assertEqual((ROOT / "skills" / name / "scripts/skill_updates.py").read_bytes(),
                             (ROOT / "scripts/skill_updates.py").read_bytes())
        self.assertEqual((ROOT / "skills/linkedin-image-finder/scripts/skill_updates.py").read_bytes(),
                         (ROOT / "scripts/image_skill_updates.py").read_bytes())

    def test_catalog_and_cache_are_isolated(self):
        self.assertTrue(more.CATALOG_URL.endswith("/main/more-updates.json"))
        self.assertEqual(len({more.CATALOG_URL, legacy.CATALOG_URL, image.CATALOG_URL}), 3)
        source = HELPER.read_text()
        self.assertIn('".cache/barakasocial/more-skill-updates"', source)
        self.assertNotIn('".cache/barakasocial/skill-updates"', source)
        self.assertNotIn("image-skill-updates", source)

    def test_skill_md_and_reference_match_the_existing_workflow(self):
        reference = (ROOT / "skills/linkedin-post-writer/references/updates.md").read_text()
        expected = reference.replace("main/updates.json.", "main/more-updates.json.").replace(
            "~/.cache/barakasocial/skill-updates across all five skills",
            "~/.cache/barakasocial/more-skill-updates across the skills that use this catalog")
        self.assertNotEqual(expected, reference)
        for name in more.SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text()
                self.assertEqual(text.count(SECTION), 1)
                self.assertLess(text.index("## Updates"), text.index("## Workflow lock"))
                self.assertEqual((ROOT / "skills" / name / "references/updates.md").read_text(), expected)
                self.assertNotIn("\u2014", text)

    def test_packages_ship_the_helper(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in more.SKILLS:
                with self.subTest(skill=name):
                    path = package_skill(name, Path(folder) / f"{name}.zip")
                    more_builder.check_archive(name, path)


class LegacyClientsTest(unittest.TestCase):
    """The constraint that forces a third catalog, and the older catalogs left untouched."""

    def test_older_helpers_reject_a_catalog_naming_one_of_these_skills(self):
        for helper, catalog_file in ((legacy, "updates.json"), (image, "image-updates.json")):
            catalog = json.loads((ROOT / catalog_file).read_text())
            helper.validate_catalog(catalog)
            for name in ("linkedin-angle-finder", "linkedin-takeaway-line"):
                extended = json.loads(json.dumps(catalog))
                entry, _ = record(name, "0.1.0-preview.34", skill_files(name, "0.1.0-preview.34"))
                extended["skills"][name] = {"latest": "0.1.0-preview.34", "releases": {"0.1.0-preview.34": entry}}
                with self.assertRaisesRegex(ValueError, "Unknown skill in catalog"):
                    helper.validate_catalog(extended)

    def test_older_catalogs_keep_their_schema_and_names(self):
        updates = json.loads((ROOT / "updates.json").read_text())
        self.assertEqual(set(updates), {"schema_version", "skills"})
        self.assertEqual(updates["schema_version"], 1)
        self.assertEqual(set(updates["skills"]), set(legacy.SKILLS))
        images = json.loads((ROOT / "image-updates.json").read_text())
        self.assertEqual(set(images), {"schema_version", "skills"})
        self.assertEqual(images["schema_version"], 1)
        self.assertLessEqual(set(images["skills"]), set(IMAGE_PUBLISHED_ALLOWLIST))
        for catalog_file in ("updates.json", "image-updates.json"):
            text = (ROOT / catalog_file).read_text()
            for name in more.SKILLS:
                self.assertNotIn(f'"{name}"', text, (catalog_file, name))

    def test_older_helpers_keep_their_allowlists(self):
        self.assertEqual(legacy.SKILLS, ("linkedin-topic-finder", "linkedin-hook-generator", "linkedin-post-writer",
                                         "linkedin-post-analyzer", "linkedin-profile-optimizer"))
        self.assertEqual(image.SKILLS[:2], IMAGE_PUBLISHED_ALLOWLIST)


class CatalogTest(unittest.TestCase):
    def test_public_catalog_only_lists_releases_with_the_helper(self):
        catalog = json.loads((ROOT / "more-updates.json").read_text())
        self.assertEqual(set(catalog), {"schema_version", "skills"})
        more.validate_catalog(catalog)
        self.assertLessEqual(set(catalog["skills"]), set(more.SKILLS))
        for name, item in catalog["skills"].items():
            for version, release in item["releases"].items():
                self.assertIn("scripts/skill_updates.py", release["files"], (name, version))
                self.assertIn("references/updates.md", release["files"], (name, version))

    def test_helper_skips_unknown_names_but_checks_its_own(self):
        own, _ = record("linkedin-preferences", "0.1.0-preview.34", skill_files("linkedin-preferences", "0.1.0-preview.34"))
        catalog = {"schema_version": 1, "skills": {
            "linkedin-preferences": {"latest": "0.1.0-preview.34", "releases": {"0.1.0-preview.34": own}},
            "linkedin-future-skill": {"anything": True}}}
        more.validate_catalog(catalog)
        own["url"] = "https://example.org/linkedin-preferences.zip"
        with self.assertRaises(ValueError):
            more.validate_catalog(catalog)
        with self.assertRaises(ValueError):
            more.validate_catalog({"schema_version": 2, "skills": {}})

    def test_preview_38_allowlist_reads_candidate_and_verifies_router_zip(self):
        previous = json.loads((ROOT / 'more-updates.json').read_text())
        old_names = tuple(name for name, item in previous['skills'].items()
                          if '0.1.0-preview.38' in item['releases'])
        self.assertEqual(len(old_names), 16)
        with tempfile.TemporaryDirectory() as folder:
            archives = Path(folder)
            for name in more.SKILLS:
                package_skill(name, archives / f'{name}.zip')
            candidate = more_builder.build(previous, archives)
            # .39 only extends the helper's allowlist. Simulate an existing .38 reader.
            with patch.object(more, 'SKILLS', old_names):
                more.validate_catalog(candidate)
                name = 'linkedin-comment-writer'
                item = candidate['skills'][name]
                latest = item['latest']
                more.unpack((archives / f'{name}.zip').read_bytes(), name, latest,
                            item['releases'][latest], archives / 'checked')
                for suffix in ('own', 'reply', 'external'):
                    with self.assertRaises(ValueError):
                        more.read_identity(ROOT / 'skills' / (name + '-' + suffix))

    def test_candidate_lists_every_family_skill_with_its_helper(self):
        with tempfile.TemporaryDirectory() as folder:
            archives = Path(folder)
            for name in more.SKILLS:
                package_skill(name, archives / f"{name}.zip")
            candidate = more_builder.build({"schema_version": 1, "skills": {}}, archives)
            self.assertEqual(set(candidate["skills"]), set(more.SKILLS))
            more.validate_catalog(candidate)
            for name, item in candidate["skills"].items():
                release = item["releases"][item["latest"]]
                self.assertEqual(release["files"]["scripts/skill_updates.py"], more.digest(HELPER.read_bytes()))
            # Rebuilding keeps the history; a different archive for a recorded version is refused.
            self.assertEqual(more_builder.build(candidate, archives), candidate)
            changed = json.loads(json.dumps(candidate))
            name = more.SKILLS[0]
            changed["skills"][name]["releases"][changed["skills"][name]["latest"]]["sha256"] = "0" * 64
            with self.assertRaises(ValueError):
                more_builder.build(changed, archives)

    def test_builder_refuses_an_archive_without_the_helper_or_a_foreign_name(self):
        name = "linkedin-takeaway-line"
        with tempfile.TemporaryDirectory() as folder:
            archives = Path(folder)
            full = package_skill(name, archives / "full.zip")
            with zipfile.ZipFile(full) as source, zipfile.ZipFile(archives / f"{name}.zip", "w") as stripped:
                for entry in source.namelist():
                    if not entry.endswith("scripts/skill_updates.py"):
                        stripped.writestr(entry, source.read(entry))
            with self.assertRaisesRegex(ValueError, "lacks this family's update helper"):
                more_builder.build({"schema_version": 1, "skills": {}}, archives, skills=[name])
            with self.assertRaisesRegex(ValueError, "Not in the more-updates.json family"):
                more_builder.build({"schema_version": 1, "skills": {}}, archives, skills=["linkedin-post-writer"])

    def test_check_and_install_through_the_new_catalog(self):
        name = "linkedin-comment-writer"
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            install = root / "skills" / name
            for path, data in skill_files(name, "0.1.0-preview.34").items():
                (install / path).parent.mkdir(parents=True, exist_ok=True)
                (install / path).write_bytes(data)
            old, _ = record(name, "0.1.0-preview.34", skill_files(name, "0.1.0-preview.34"))
            new, archive = record(name, "0.1.0-preview.35", skill_files(name, "0.1.0-preview.35"), "Nouveautés en français")
            catalog = {"schema_version": 1, "skills": {
                name: {"latest": "0.1.0-preview.35", "releases": {"0.1.0-preview.34": old, "0.1.0-preview.35": new}},
                "linkedin-not-yet-known": {"latest": "x"}}}
            calls = []

            def download(url):
                calls.append(url)
                return json.dumps(catalog).encode() if url == more.CATALOG_URL else archive

            state = root / "state"
            result = more.run("check", install, state, downloader=download, now=1000000)
            self.assertEqual((result["status"], result["notify"], result["notes"]), ("available", True, "Nouveautés en français"))
            self.assertEqual(calls, [more.CATALOG_URL])
            installed = more.run("install", install, state, accept="0.1.0-preview.35", downloader=download)
            self.assertEqual(installed["status"], "installed")
            self.assertEqual(more.read_identity(install), (name, "0.1.0-preview.35"))


class ReleaseTest(unittest.TestCase):
    def test_release_knows_the_family_and_blocks_unbumped_skills(self):
        import release
        legacy_names, image_names, more_names, _ = release.catalogue_skills()
        self.assertEqual(more_names, more.SKILLS)
        self.assertEqual(tuple(legacy_names), legacy.SKILLS)
        self.assertEqual(tuple(image_names), ("linkedin-image-finder",))
        self.assertEqual(release.unpublished_more_skills(more_names, list(more_names)), [])
        catalog = json.loads((ROOT / "more-updates.json").read_text())
        expected = [n for n in more_names if release.manifest.source_version(n)
                    not in catalog["skills"].get(n, {}).get("releases", {})]
        self.assertEqual(release.unpublished_more_skills(more_names, []), expected)

    def test_release_activates_and_commits_the_new_catalog(self):
        source = (ROOT / "scripts/release.py").read_text()
        self.assertIn('"scripts/build_more_update_catalog.py", "--archives", str(staging),\n                "--verify-published"', source)
        self.assertIn('run("git", "add", "public-skills.json", "more-updates.json")', source)


if __name__ == "__main__":
    unittest.main()
