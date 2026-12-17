from pathlib import Path
import unittest


SKILL = (Path(__file__).resolve().parents[1] / "skills/linkedin-topic-finder/SKILL.md").read_text(encoding="utf-8")


class TopicDiscussion(unittest.TestCase):
    def check_section(self, title, *checks):
        heading = "## " + title + "\n"
        self.assertEqual(SKILL.count(heading), 1)
        section = SKILL.split(heading)[1].split("\n## ")[0]
        for check in checks:
            with self.subTest(check=check):
                self.assertIn(check, section)

    def test_discussion_is_a_comparison_not_a_prediction(self):
        self.check_section("Rank for discussion", "authorized sources", "who bears the cost",
                           "never invent an enemy", "defensible case", "personal experience",
                           "comparable posts", "not predictions", "why it beats", "virality score")

    def test_recurrence_needs_a_fresh_test(self):
        self.check_section("Recurring convictions", "confirmed by the author", "new situation, decision or proof",
                           "scheduled posts", "duplicate", "missing evidence")
