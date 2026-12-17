import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PHOTO = Path(__file__).resolve().parents[1] / "skills" / "linkedin-image-photo"
FLOW = PHOTO / "scripts" / "flow.py"


class ContextPhotoTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.env = dict(os.environ, BARAKASOCIAL_FLOW_DIR=tmp.name)

    def step(self, *args, blocked=False):
        self.assertTrue(FLOW.is_file(), "Missing photo workflow")
        result = subprocess.run([sys.executable, "-B", str(FLOW), *args], env=self.env,
                                capture_output=True, text=True)
        if blocked:
            self.assertNotEqual(result.returncode, 0, args)
            self.assertIn("GATE:", result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)

    def gallery(self, mode):
        self.step("start", mode)
        self.step("author", "Use the first photo")
        for step in ("inputs", "search", "rights", "gallery"):
            self.step("skip", step, "--reason", "shortcut", blocked=True)
            self.step("done", step)
        self.step("done", "choice", "--answer", "Use the first photo", blocked=True)

    def pick(self):
        self.step("author", "2")
        self.step("done", "choice", "--answer", "2")
        self.step("done", "verify")

    def test_direct_separates_pick_upload_attachment_and_next(self):
        self.gallery("direct")
        self.pick()
        self.step("done", "save", "--answer", "2", blocked=True)
        self.step("author", "Upload it")
        self.step("done", "save", "--answer", "Upload it")
        self.step("done", "attach", "--answer", "Upload it", blocked=True)
        self.step("author", "Attach that preview")
        self.step("done", "attach", "--answer", "Attach that preview")
        self.step("offer", "other", "type", "stop")
        self.step("author", "go")
        self.step("done", "next", "--choice", "other", "--answer", "go", blocked=True)
        self.step("author", "Another photo")
        self.step("done", "next", "--choice", "other", "--answer", "Another photo")
        self.step("done", "save", "--answer", "Another photo", blocked=True)
        self.step("done", "search")

    def test_routed_retry_rechecks_evidence_then_hands_back_without_writes(self):
        self.gallery("routed")
        self.step("author", "Try another place")
        self.step("back", "search", "--answer", "Try another place")
        self.step("done", "search")
        self.step("done", "gallery", blocked=True)
        self.step("done", "rights")
        self.step("done", "gallery")
        self.pick()
        for step in ("save", "attach", "next"):
            self.step("done", step, blocked=True)
        self.step("done", "handback")

    def test_routed_no_photo_still_returns(self):
        self.gallery("routed")
        self.step("author", "No photo")
        self.step("done", "choice", "--answer", "No photo")
        self.step("skip", "verify", "--reason", "No photo")
        self.step("done", "handback")
