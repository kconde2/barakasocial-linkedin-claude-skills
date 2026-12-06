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

    def tense(self, text):
        return [f for f in self.findings(text) if f.startswith("temps")]

    def test_plus_que_parfait_action_with_avoir_is_flagged(self):
        for text in ("J'avais commenté le post d'un prospect.", "Il avait répondu le soir.",
                     "On avait continué en message.", "Ils avaient déjà signé.", "Nous avions pris le train.",
                     "Elle avait écrit au client.", "Le post que j'avais publié la veille."):
            with self.subTest(text=text):
                self.assertTrue(any("plus-que-parfait" in f for f in self.tense(text)), text)

    def test_passe_simple_of_common_verbs_is_flagged(self):
        for text in ("Il demanda une remise.", "Je signai le contrat.", "Il fut surpris.",
                     "Elle prit son téléphone.", "Les clients signèrent.", "Nous signâmes vite."):
            with self.subTest(text=text):
                self.assertTrue(any("passé simple" in f for f in self.tense(text)), text)

    def test_passe_compose_and_narrative_present_pass(self):
        story = "J'ai commenté le post d'un prospect.\n\nIl a répondu.\n\nOn a continué en message.\n"
        self.assertEqual(self.findings(story), [])
        self.assertEqual(self.findings("Un client m'appelle.\n\nIl demande une remise.\n"), [])

    def test_possession_cetait_and_imparfait_habits_are_not_flagged(self):
        for text in ("J'avais 3 clients.", "J'avais un client fidèle.", "C'était lundi.",
                     "Je découvrais leurs posts 3 jours plus tard.", "Il y avait du monde.",
                     "Le devis n'avait pas bougé.", "Si j'avais su, je serais venu.", "Il avait raison.",
                     "J'avais peu de temps.", "La réunion avait lieu le lundi.", "Il avait du mal à suivre.",
                     "Ils avaient accès au fichier.", "Ils espèrent signer.", "Ils gèrent tout.",
                     "Il dit non.", "Il vit à Lyon.", "Il va signer.", "Il sera là.", "Je serai là.",
                     "Il m'a dit « j'avais prévenu »."):
            with self.subTest(text=text):
                self.assertEqual(self.tense(text), [], text)

    def test_tense_check_is_french_only(self):
        self.assertEqual(self.findings("J'avais commenté. Il avait répondu.", "en"), [])

    def test_every_copy_of_the_checker_is_identical(self):
        copies = {(ROOT / "skills" / name / "scripts/check_post.py").read_bytes() for name in WITH_TEXT_CHECK}
        self.assertEqual(len(copies), 1)


if __name__ == "__main__":
    unittest.main()
