"""Unit tests of the shared post checker scripts/check_post.py (form only, synthetic texts)."""
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import unittest

from workflow_lock import WITH_TEXT_CHECK

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / WITH_TEXT_CHECK[0] / "scripts/check_post.py"
sys.dont_write_bytecode = True  # never leave a __pycache__ inside a skill folder
spec = importlib.util.spec_from_file_location("check_post", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

CLEAN = """Lundi, un client m'a demandé une remise de 20 %.

J'ai dit non.

Il a signé quand même. Le devis n'avait pas bougé.

Ce que j'en retiens : un prix expliqué tient mieux qu'un prix baissé.

Et vous, vous baissez quand on vous le demande ?
"""


class CheckPostTest(unittest.TestCase):
    def findings(self, text, lang="fr"):
        return checker.check(text, lang)

    def test_clean_synthetic_post_passes(self):
        self.assertEqual(self.findings(CLEAN), [])
        result = subprocess.run([sys.executable, str(SCRIPT)], input=CLEAN, capture_output=True, text=True,
                                env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8"))
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("OK", result.stdout)

    def test_em_dash_is_flagged(self):
        self.assertTrue(any("tiret cadratin" in f for f in self.findings("Un prix \u2014 pas une remise.")))
        self.assertTrue(any("tiret cadratin" in f for f in self.findings("A price \u2014 not a discount.", "en")))

    def test_comma_before_a_conjunction_is_flagged(self):
        for conj in ("et", "ou", "ni", "mais", "donc", "or", "car"):
            with self.subTest(conj=conj):
                self.assertTrue(any(f"virgule avant « {conj} »" in f for f in self.findings(f"Il a signé, {conj} il a payé.")))
        self.assertEqual(self.findings("Il a signé, puis il a payé."), [])

    def test_curly_apostrophe_is_flagged_in_french(self):
        self.assertTrue(any("apostrophe courbe" in f for f in self.findings("J\u2019ai dit non.")))
        self.assertEqual(self.findings("J'ai dit non."), [])

    def test_hashtag_is_flagged(self):
        self.assertTrue(any("hashtag" in f for f in self.findings("Un prix tient. #freelance")))

    def test_three_sentences_on_one_long_line_are_flagged(self):
        line = "Le client a demandé une remise sur le devis. J'ai refusé sans me justifier. Il a signé le lendemain matin."
        self.assertGreater(len(line), 80)
        self.assertTrue(any("3 phrases sur une même ligne" in f for f in self.findings(line)))

    def test_two_short_linked_sentences_are_allowed(self):
        self.assertEqual(self.findings("Il a signé quand même. Le devis n'avait pas bougé."), [])

    def test_very_long_line_is_flagged(self):
        line = "Un " + "très " * 40 + "long paragraphe sans point"
        self.assertTrue(any("ligne de" in f for f in self.findings(line)))

    def test_empty_text_is_flagged(self):
        self.assertIn("texte vide", self.findings("   \n"))


if __name__ == "__main__":
    unittest.main()
