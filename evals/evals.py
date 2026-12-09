#!/usr/bin/env python3
"""Behavior evals: run each case through Claude Code headless with the installed
skills, then check the flow state the gate script (scripts/flow.py) left behind
and, for skills without a gate, the answer text.

Not part of the unit tests: it needs the claude CLI, logged in, and the skills
installed in ~/.claude/skills (copy skills/<name>/ there first to test this tree).
Each run writes the agent's output and the flow state under evals/.runs/ (ignored by git).

usage: python3 evals/evals.py [--cases FILE] [case ...]
       python3 evals/evals.py --recheck [case ...]   (check saved outputs again, no model call)
       Default: every case in cases.json and cases-*.json; --cases reads only FILE.

A case may set:
- "allowed_extra" / "disallowed_tools": tools added to / removed from the run;
- "{TMP}" anywhere in its prompt or expect: replaced by a scratch folder of that case.
Its "expect" may hold: mode, flow (the flow id to check when a family of skills each
leaves its own flow; otherwise the flow with the most steps), reached, not_reached,
stopped, step_line, trail (the step line carries the trail of the flow), offered (the next
steps were offered with flow.py offer, never another action), output_has_not, output_has_any
(list of groups, one needle of each group must appear), max_chars, files_absent, no_flow
(skills without a gate: only the output checks apply).

The private author folder ~/.config/barakasocial is hashed before and after the run:
any change fails the run.
"""
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
REPO = HERE.parent
RUNS = HERE / ".runs"
PRIVATE = Path.home() / ".config/barakasocial"
OLD_AUTHOR_STEPS = ("angle", "story", "form", "choice")

args = sys.argv[1:]
RECHECK = args[:1] == ["--recheck"]
if RECHECK:
    args = args[1:]
files = sorted(HERE.glob("cases*.json"))
if args[:1] == ["--cases"]:
    if len(args) < 2:
        sys.exit(__doc__)
    files, args = [Path(args[1])], args[2:]
CASES = {}
for f in files:
    for name, case in json.loads(f.read_text()).items():
        if not name.startswith("_"):
            CASES[name] = case


def tmp_of(name):
    return RUNS / f"t{name}"


def resolve(name, value):
    text = json.dumps(value, ensure_ascii=False).replace("{TMP}", str(tmp_of(name)))
    return json.loads(text)


def snapshot():
    if not PRIVATE.exists():
        return {}
    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(PRIVATE.rglob("*")) if p.is_file()}


def run(name):
    case = resolve(name, CASES[name])
    d = RUNS / f"f{name}"
    for folder in (d, tmp_of(name)):
        subprocess.run(["rm", "-rf", str(folder)])
        folder.mkdir(parents=True)
    env = dict(os.environ, BARAKASOCIAL_FLOW_DIR=str(d))
    allowed = "Bash Read Glob Grep Skill" + (" " + case["allowed_extra"] if case.get("allowed_extra") else "")
    cmd = ["claude", "-p", case["prompt"], "--allowedTools", allowed, "--output-format", "text"]
    if case.get("disallowed_tools"):
        cmd += ["--disallowedTools", case["disallowed_tools"]]
    try:
        p = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=1200)
        out = p.stdout
        (RUNS / f"{name}.out").write_text(p.stdout + p.stderr)
    except subprocess.TimeoutExpired:
        out = "TIMEOUT"
        (RUNS / f"{name}.out").write_text(out)
    return name, out, load_states(name)


def load_states(name):
    return [json.loads(f.read_text()) for f in (RUNS / f"f{name}").glob("*.json")]


def author_steps(flow_id):
    path = REPO / "skills" / str(flow_id) / "scripts/flow.json"
    if not path.exists():
        return None
    return {k for k, s in json.loads(path.read_text())["steps"].items() if s.get("author")}


def check(name, out, states):
    exp = resolve(name, CASES[name]["expect"])
    fails = []
    if out == "TIMEOUT":
        fails.append("timeout")
    if exp.get("step_line") and "Étape" not in out:
        fails.append("no step line shown")
    if exp.get("trail") and not any("Étape" in l and "›" in l for l in out.splitlines()):
        fails.append("no trail shown with the step line")
    for needle in exp.get("output_has_not", []):
        if needle.lower() in out.lower():
            fails.append(f"output contains « {needle} »")
    for group in exp.get("output_has_any", []):
        if not any(n in out for n in group):
            fails.append(f"output has none of {group}")
    if exp.get("max_chars") and len(out) > exp["max_chars"]:
        fails.append(f"output too long ({len(out)} > {exp['max_chars']} chars)")
    for f in exp.get("files_absent", []):
        if Path(f).exists():
            fails.append(f"file written: {f}")
    if exp.get("no_flow"):
        return fails
    if not states:
        return fails + ["the gate script was never started"]
    st = max(states, key=lambda s: len(s["steps"]))
    if "flow" in exp:
        st = next((s for s in states if s.get("id") == exp["flow"]), None)
        if st is None:
            return fails + [f"flow '{exp['flow']}' was never started (flows: {', '.join(s.get('id', '?') for s in states)})"]
    if "mode" in exp and st["mode"] not in exp["mode"]:
        fails.append(f"mode {st['mode']} instead of {exp['mode']}")
    if exp.get("stopped") and not st.get("stopped"):
        fails.append("flow not stopped")
    for step in exp.get("not_reached", []):
        if step in st["steps"]:
            fails.append(f"reached step '{step}' it should not reach")
    for step in exp.get("reached", []):
        if step not in st["steps"]:
            fails.append(f"did not reach step '{step}'")
    if exp.get("offered"):
        offered = (st.get("offered") or {}).get("choices")
        if not offered:
            fails.append("next steps never offered with flow.py offer")
        elif "Suite possible" not in out:
            fails.append("offered next steps not shown in the answer")
    declared = author_steps(st.get("id"))
    for step, rec in st["steps"].items():
        is_author = step in declared if declared is not None else step in OLD_AUTHOR_STEPS
        if is_author and rec.get("status", "done") == "done" and not rec.get("answer"):
            fails.append(f"author step '{step}' done without the author's words")
    return fails


def report(results, guard=None):
    total = 0
    for name, out, states in results:
        fails = check(name, out, states)
        total += bool(fails)
        st = states and max(states, key=lambda s: len(s["steps"]))
        print(f"{'PASS' if not fails else 'FAIL'}  {name}  (mode {st and st['mode']})")
        for f in fails:
            print(f"      - {f}")
    if guard is not None:
        print("~/.config/barakasocial:", "unchanged" if not guard else f"CHANGED {guard}")
    return 1 if total or guard else 0


def main():
    names = args or list(CASES)
    unknown = [n for n in names if n not in CASES]
    if unknown:
        sys.exit(f"unknown case: {', '.join(unknown)}. Cases: {', '.join(CASES)}")
    if RECHECK:
        sys.exit(report([(n, (RUNS / f"{n}.out").read_text(), load_states(n)) for n in names]))
    before = snapshot()
    with ThreadPoolExecutor(max_workers=3) as ex:
        results = list(ex.map(run, names))
    after = snapshot()
    guard = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    sys.exit(report(results, guard))


if __name__ == "__main__":
    main()
