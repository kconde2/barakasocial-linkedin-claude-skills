import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_public_manifest as manifest
from skill_updates import version_key


class PublicManifestTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "public-skills.json").read_text(encoding="utf-8"))
        self.names = manifest.skill_names()

    def test_exact_format(self):
        self.assertEqual(set(self.data), {"schema_version", "skills"})
        self.assertEqual(self.data["schema_version"], 1)
        for name, item in self.data["skills"].items():
            self.assertEqual(set(item), {"version"}, name)
        manifest.validate_manifest(self.data, set(self.names))

    def test_lists_every_published_skill(self):
        # A brand-new skill may stay out until its first release; today all ten are published.
        self.assertLessEqual(set(self.data["skills"]), set(self.names))
        self.assertGreaterEqual(len(self.data["skills"]), 10)

    def test_versions_match_source_or_are_earlier(self):
        for name, item in self.data["skills"].items():
            self.assertLessEqual(version_key(item["version"]), version_key(manifest.source_version(name)), name)

    def test_build_keeps_earlier_version_when_source_is_unpublished(self):
        previous = {"schema_version": 1, "skills": {n: {"version": "0.1.0-preview.1"} for n in self.names}}
        published = {manifest.asset_url(n, "0.1.0-preview.1") for n in self.names}
        result = manifest.build(previous, True, fetch=lambda url: b"old" if url in published else None, log=lambda *_: None)
        self.assertEqual(result["skills"], previous["skills"])

    def test_build_refuses_published_bytes_that_differ_from_source(self):
        with self.assertRaises(ValueError):
            manifest.build(None, True, fetch=lambda url: b"other bytes", log=lambda *_: None)

    def test_candidate_uses_source_versions_offline(self):
        result = manifest.build(None, False, fetch=None)
        self.assertEqual({n: i["version"] for n, i in result["skills"].items()},
                         {n: manifest.source_version(n) for n in self.names})


if __name__ == "__main__":
    unittest.main()
