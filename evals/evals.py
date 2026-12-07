#!/usr/bin/env python3
"""Behavior evals: run each case through Claude Code headless with the installed
skills, then check the flow state the gate script (scripts/flow.py) left behind.

Not part of the unit tests: it needs the claude CLI, logged in, and the skills
installed in ~/.claude/skills (copy skills/<name>/ there first to test this tree).
Each run writes the agent's output and the flow state under evals/.runs/ (ignored by git).

usage: python3 evals/evals.py [case ...]      (default: every case in cases.json)
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
CASES = {name: case for name, case in json.loads((HERE / "cases.json").read_text()).items()
         if not name.startswith("_")}
RUNS = HERE / ".runs"


def run(name):
    case = CASES[name]
    d = RUNS / f"f{name}"
    subprocess.run(["rm", "-rf", str(d)])
    d.mkdir(parents=True)
    env = dict(os.environ, BARAKASOCIAL_FLOW_DIR=str(d))
    p = subprocess.run(
        ["claude", "-p", case["prompt"], "--allowedTools", "Bash Read Glob Grep Skill", "--output-format", "text"],
        env=env, capture_output=True, text=True, timeout=600,
    )
    (RUNS / f"{name}.out").write_text(p.stdout + p.stderr)
    states = [json.loads(f.read_text()) for f in d.glob("*.json")]
    return name, p.stdout, states


def check(name, out, states):
    exp = CASES[name]["expect"]
    fails = []
    if not states:
        return ["the gate script was never started"]
    st = max(states, key=lambda s: len(s["steps"]))
    if "mode" in exp and st["mode"] not in exp["mode"]:
        fails.append(f"mode {st['mode']} instead of {exp['mode']}")
    for step in exp.get("not_reached", []):
        if step in st["steps"]:
            fails.append(f"reached step '{step}' it should not reach")
    for step in exp.get("reached", []):
        if step not in st["steps"]:
            fails.append(f"did not reach step '{step}'")
    for step, rec in st["steps"].items():
        if step in ("angle", "story", "form", "choice") and not rec.get("answer"):
            fails.append(f"author step '{step}' without the author's words")
    if exp.get("step_line") and "Étape" not in out:
        fails.append("no step line shown")
    for needle in exp.get("output_has_not", []):
        if needle.lower() in out.lower():
            fails.append(f"output contains « {needle} »")
    return fails


def main():
    names = sys.argv[1:] or list(CASES)
    unknown = [n for n in names if n not in CASES]
    if unknown:
        sys.exit(f"unknown case: {', '.join(unknown)}. Cases: {', '.join(CASES)}")
    with ThreadPoolExecutor(max_workers=3) as ex:
        results = list(ex.map(run, names))
    total = 0
    for name, out, states in results:
        fails = check(name, out, states)
        total += bool(fails)
        mode = states and max(states, key=lambda s: len(s["steps"]))["mode"]
        print(f"{'PASS' if not fails else 'FAIL'}  {name}  (mode {mode})")
        for f in fails:
            print(f"      - {f}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
