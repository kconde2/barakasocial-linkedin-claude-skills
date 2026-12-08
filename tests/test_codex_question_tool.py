import glob
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CodexQuestionToolOrderTest(unittest.TestCase):
    """request_user_input (blocking) comes first; the async tool is only a fallback with the question repeated."""

    def files(self):
        return [Path(p) for p in glob.glob(str(ROOT / "skills/*/SKILL.md")) + glob.glob(str(ROOT / "skills/*/references/*.md")) + glob.glob(str(ROOT / "skills/*/scripts/flow.json"))]

    def test_async_never_preferred(self):
        bad = []
        for path in self.files():
            text = path.read_text(encoding="utf-8")
            if re.search(r"request_user_input_async`? (dans Codex quand|in Codex when|when available)", text):
                bad.append(str(path.relative_to(ROOT)))
            if "request_user_input_async` or `request_user_input_async" in text:
                bad.append(str(path.relative_to(ROOT)) + " (duplicate)")
        self.assertEqual(bad, [])

    def test_every_flow_step_asking_names_the_blocking_tool_first(self):
        for path in glob.glob(str(ROOT / "skills/*/scripts/flow.json")):
            for name, step in json.loads(Path(path).read_text(encoding="utf-8"))["steps"].items():
                text = step.get("do", "")
                if "request_user_input" in text:
                    with self.subTest(path=path, step=name):
                        self.assertIn("request_user_input dans Codex quand il est disponible", text)
                        self.assertIn("recopiant la question", text)

    def test_shared_process_explains_the_vanishing_card(self):
        for path in glob.glob(str(ROOT / "skills/*/references/process.md")):
            text = Path(path).read_text(encoding="utf-8")
            with self.subTest(path=path):
                self.assertIn("its card can vanish when the turn ends", text)
                self.assertIn("do not assume it is missing because the session is in Default mode", text)


if __name__ == "__main__":
    unittest.main()
