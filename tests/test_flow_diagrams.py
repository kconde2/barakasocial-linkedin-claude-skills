"""Locked workflows: generated diagrams match flow.json, every flow.json is valid, shared scripts stay identical."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import unittest

from workflow_lock import LOCKED, NOT_LOCKED, WITH_TEXT_CHECK

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("build_flow_diagrams", ROOT / "scripts/build_flow_diagrams.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)

FLOWS_DIR = ROOT / "docs/processus/flows"
STEP_KEYS = {"label", "do", "skippable", "author", "consent", "material", "autoskip", "choices"}


def skills_with(relative):
    return sorted(p.relative_to(ROOT / "skills").parts[0] for p in (ROOT / "skills").glob(f"*/{relative}"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class FlowDiagramsTest(unittest.TestCase):
    def test_committed_pages_equal_the_generator_output(self):
        expected = builder.render()
        committed = {p.name: p.read_text(encoding="utf-8") for p in FLOWS_DIR.glob("*.md")}
        self.assertEqual(sorted(committed), sorted(expected),
                         "Run python3 scripts/build_flow_diagrams.py and commit docs/processus/flows/.")
        for name, content in expected.items():
            with self.subTest(page=name):
                self.assertEqual(committed[name], content,
                                 f"docs/processus/flows/{name} drifted from flow.json: run python3 scripts/build_flow_diagrams.py")

    def test_every_mode_has_a_statechart_with_numbered_steps_marks_loops_and_choices(self):
        for name, flow in builder.flows():
            page = (FLOWS_DIR / f"{name}.md").read_text(encoding="utf-8")
            for mode, spec in flow["modes"].items():
                with self.subTest(skill=name, mode=mode):
                    self.assertIn(f"## Mode `{mode}` · {spec['label']} ({len(spec['steps'])} étape", page)
                    chart = builder.diagram(flow, mode, name)
                    self.assertTrue(chart.startswith("stateDiagram-v2\n"))
                    self.assertIn(chart, page)
                    self.assertIn(f'state "{builder.short(name)} · {mode}" as skill {{', chart)
                    optional = next((l for l in chart.splitlines() if l.strip().startswith("class ")), "")
                    for index, step in enumerate(spec["steps"], 1):
                        rule = flow["steps"][step]
                        node = next(l for l in chart.splitlines() if l.strip().endswith(f" as {builder.node_id(step)}"))
                        self.assertIn(f"{index}. ", node)
                        self.assertEqual(builder.node_id(step) in optional.replace(",", " ").split(),
                                         rule.get("skippable", True), node)
                        self.assertEqual(builder.AUTHOR in node, bool(rule.get("author")), node)
                        self.assertEqual(builder.MATERIAL in node, bool(rule.get("material")), node)
                    for source, targets in spec.get("loops", {}).items():
                        for target in targets:
                            self.assertIn(f"{builder.node_id(source)} --> {builder.node_id(target)} : boucle", chart)
                    choices = builder.available(flow, mode)
                    self.assertEqual("state suite <<choice>>" in chart, bool(choices))
                    for choice in choices.values():
                        if choice.get("handoff"):
                            self.assertIn(f"suite --> {builder.skill_id(choice['handoff'])} : ", chart)

    def test_system_map_groups_every_skill_by_stage(self):
        index = (FLOWS_DIR / "README.md").read_text(encoding="utf-8")
        chart = builder.system_diagram(builder.flows())
        self.assertIn(chart, index)
        grouped = [n for _, names in builder.stages() for n in names]
        self.assertEqual(sorted(grouped), skills_with("SKILL.md"))
        self.assertEqual(len(grouped), len(set(grouped)))
        stage = {n: s for s, names in builder.stages() for n in names}
        self.assertEqual(stage["linkedin-post-writer"], "Rédaction")
        self.assertEqual(stage["linkedin-image-finder"], "Image")
        self.assertEqual(stage["linkedin-post-compare-top"], "Verdict")
        edges = builder.system_edges(builder.flows())
        self.assertIn(("linkedin-post-compare-top", "linkedin-post-writer", "Appliquer la correction (Post Writer)"), edges)
        self.assertIn(("linkedin-image-finder", "linkedin-image-meme", ""), edges)
        self.assertIn(("linkedin-image-finder", "linkedin-image-photo", ""), edges)
        self.assertIn(("linkedin-image-meme", "linkedin-image-meme-caption", ""), edges)
        self.assertNotIn(("linkedin-image-infographic", "linkedin-image-meme", ""), edges)   # "Same as" is not a transition

    def test_each_locked_skill_ships_its_generated_map_and_points_to_it(self):
        maps = builder.render_maps()
        self.assertEqual(sorted(maps), sorted(LOCKED))
        for name, content in maps.items():
            with self.subTest(skill=name):
                shipped = ROOT / "skills" / name / "references/flow-map.md"
                self.assertEqual(shipped.read_text(encoding="utf-8"), content,
                                 "Run python3 scripts/build_flow_diagrams.py")
                self.assertIn("stateDiagram-v2", content)
                self.assertIn("## Where this skill sits", content)
                skill = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("`references/flow-map.md`", skill.split("## Workflow lock", 1)[1].split("\n## ", 1)[0])

    def test_index_lists_every_skill_and_mode(self):
        index = (FLOWS_DIR / "README.md").read_text(encoding="utf-8")
        for name, flow in builder.flows():
            for mode in flow["modes"]:
                self.assertIn(f"| [{name}]({name}.md) | `{mode}` |", index)

    def test_pages_follow_french_typography(self):
        for path in FLOWS_DIR.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, path)
            self.assertNotIn("\u2019", text, path)


class FlowDefinitionTest(unittest.TestCase):
    def test_locked_skills_are_the_ones_listed(self):
        self.assertEqual(skills_with("scripts/flow.json"), sorted(LOCKED))
        self.assertEqual(skills_with("scripts/flow.py"), sorted(LOCKED))
        self.assertEqual(skills_with("scripts/check_post.py"), sorted(WITH_TEXT_CHECK))
        self.assertEqual(skills_with("references/reviewer.md"), sorted(WITH_TEXT_CHECK))
        for name in NOT_LOCKED:
            self.assertFalse((ROOT / "skills" / name / "scripts/flow.json").exists(), name)

    def test_every_flow_json_is_valid(self):
        for name in LOCKED:
            flow = json.loads((ROOT / "skills" / name / "scripts/flow.json").read_text(encoding="utf-8"))
            with self.subTest(skill=name):
                self.assertEqual(set(flow), {"steps", "modes"})
                for step, rule in flow["steps"].items():
                    self.assertRegex(step, r"^[a-z][a-z0-9_]*$")
                    self.assertLessEqual(set(rule), STEP_KEYS, step)
                    self.assertTrue(rule["label"].strip() and rule["do"].strip(), step)
                    if rule.get("consent") or rule.get("autoskip"):
                        self.assertTrue(rule.get("author"), f"{step}: consent and autoskip apply to author steps")
                    for cid, choice in rule.get("choices", {}).items():
                        self.assertTrue(rule.get("author"), f"{step}: choices belong to author steps")
                        self.assertRegex(cid, r"^[a-z][a-z0-9_]*$")
                        self.assertLessEqual(set(choice), {"label", "handoff", "handoff_mode", "pass", "returns",
                                                           "loop", "stop", "restart", "not_in"}, f"{step}.{cid}")
                        self.assertTrue(choice["label"].strip(), f"{step}.{cid}")
                        if choice.get("handoff"):
                            self.assertTrue((ROOT / "skills" / choice["handoff"] / "SKILL.md").exists(),
                                            f"{step}.{cid}: handoff to an unknown skill")
                        if choice.get("loop"):
                                self.assertTrue(any(choice["loop"] in spec.get("loops", {}).get(step, [])
                                                    for spec in flow["modes"].values()),
                                                f"choice {cid} loops outside every declared loop")
                        if choice.get("restart"):
                            self.assertIn(choice["restart"], flow["modes"], f"{step}.{cid}")
                self.assertTrue(flow["modes"])
                for mode, spec in flow["modes"].items():
                    steps = spec["steps"]
                    self.assertTrue(spec["label"].strip(), mode)
                    self.assertTrue(steps, mode)
                    self.assertEqual(len(steps), len(set(steps)), f"{mode}: a step appears twice")
                    for step in steps:
                        self.assertIn(step, flow["steps"], f"{mode}: step {step} is not defined")
                    for source, targets in spec.get("loops", {}).items():
                        self.assertIn(source, steps, f"{mode}: loop from {source}, not a step of this mode")
                        for target in targets:
                            self.assertIn(target, steps, f"{mode}: loop to {target}, not a step of this mode")
                            self.assertLess(steps.index(target), steps.index(source),
                                            f"{mode}: loop {source} -> {target} must go back to an earlier step")

    def test_flow_engine_is_byte_identical_in_every_locked_skill(self):
        hashes = {name: digest(ROOT / "skills" / name / "scripts/flow.py") for name in LOCKED}
        self.assertEqual(len(set(hashes.values())), 1, hashes)

    def test_post_checker_is_identical_where_present(self):
        hashes = {name: digest(ROOT / "skills" / name / "scripts/check_post.py") for name in WITH_TEXT_CHECK}
        self.assertEqual(len(set(hashes.values())), 1, hashes)

    def test_locked_skill_md_has_the_workflow_lock_section(self):
        for name in LOCKED:
            text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            with self.subTest(skill=name):
                self.assertIn("## Workflow lock", text)
                self.assertRegex(text, r"flow\.py start")
                self.assertIn("flow.py back", text)
        for name in NOT_LOCKED:
            self.assertNotIn("## Workflow lock", (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8"))

    def test_text_skills_run_the_checker(self):
        for name in WITH_TEXT_CHECK:
            text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            with self.subTest(skill=name):
                self.assertIn("check_post.py", text)
                self.assertIn("reviewer.md", text)


if __name__ == "__main__":
    unittest.main()
