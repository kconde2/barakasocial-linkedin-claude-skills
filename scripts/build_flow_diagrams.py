"""Build docs/processus/flows/ from every skills/*/scripts/flow.json.

flow.json is the workflow a locked skill follows (enforced by its scripts/flow.py).
This script draws it: one Markdown page per skill, one Mermaid flowchart per mode,
plus docs/processus/flows/README.md as the index. The pages are generated: edit
flow.json, then run
    python3 scripts/build_flow_diagrams.py
tests/test_flow_diagrams.py fails when a committed page differs from this output.
Standard library only.
"""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
OUT = ROOT / "docs" / "processus" / "flows"

AUTHOR = "\U0001F464"     # person: the author answers
MATERIAL = "\U0001F4CC"   # pin: real material (who, what, when)

LEGEND = (
    f"Légende : `[[ double bordure ]]` étape obligatoire (ne peut pas être sautée) · "
    f"`[ simple ]` étape que l'agent peut sauter en disant pourquoi · "
    f"{AUTHOR} étape de l'auteur (l'agent pose la question puis attend sa réponse) · "
    f"{MATERIAL} matière réelle exigée (qui, quoi, quand) · "
    f"flèche en pointillés : boucle que l'auteur peut demander, de l'étape d'où part la flèche vers une étape antérieure."
)


def flows():
    """(skill name, flow dict) for every skill that ships scripts/flow.json, sorted by name."""
    return [(path.parents[1].name, json.loads(path.read_text(encoding="utf-8")))
            for path in sorted(SKILLS.glob("*/scripts/flow.json"))]


def node_id(step):
    # Prefix: Mermaid reserves some words (end, graph...) as node ids.
    return "s_" + re.sub(r"[^A-Za-z0-9_]", "_", step)


def label_text(text):
    return text.replace('"', "#quot;")


def notes(rule):
    """Short French notes shown under the step name in the diagram."""
    out = []
    if rule.get("author"):
        if rule.get("consent"):
            out.append("accord de l'auteur donné après la question")
        else:
            out.append("réponse de l'auteur")
        if rule.get("autoskip"):
            out.append("sautable si la condition du skill est remplie")
    if rule.get("material"):
        out.append("qui · quoi · quand")
    return out


def node(index, step, rule):
    marks = (f"{AUTHOR} " if rule.get("author") else "") + (f"{MATERIAL} " if rule.get("material") else "")
    text = f"{marks}{index}. {label_text(rule['label'])}"
    extra = notes(rule)
    if extra:
        text += "<br/><small>" + " · ".join(extra) + "</small>"
    if rule.get("skippable", True):
        return f'    {node_id(step)}["{text}"]'
    return f'    {node_id(step)}[["{text}"]]'


def diagram(flow, mode):
    spec = flow["modes"][mode]
    steps = spec["steps"]
    lines = ["flowchart TD"]
    for index, step in enumerate(steps, 1):
        lines.append(node(index, step, flow["steps"][step]))
    for first, second in zip(steps, steps[1:]):
        lines.append(f"    {node_id(first)} --> {node_id(second)}")
    for source in steps:
        for target in spec.get("loops", {}).get(source, []):
            lines.append(f"    {node_id(source)} -.->|boucle depuis {steps.index(source) + 1}| {node_id(target)}")
    return "\n".join(lines)


def md_text(text):
    """Escape what GitHub Markdown would read as HTML or emphasis."""
    return re.sub(r"([\\*<>`])", r"\\\1", text)


def kinds(rule):
    out = ["obligatoire" if not rule.get("skippable", True) else "sautable avec une raison"]
    if rule.get("author"):
        out.append(f"{AUTHOR} auteur")
    if rule.get("consent"):
        out.append("accord frais")
    if rule.get("autoskip"):
        out.append("sautable sans citation si la condition est remplie")
    if rule.get("material"):
        out.append(f"{MATERIAL} matière")
    return ", ".join(out)


def loops_text(steps, loops):
    parts = []
    for source in steps:
        targets = loops.get(source, [])
        if targets:
            parts.append(f"{steps.index(source) + 1}. {source} vers "
                         + ", ".join(f"{steps.index(t) + 1}. {t}" for t in targets))
    return " ; ".join(parts) if parts else "aucune"


def page(name, flow):
    modes = flow["modes"]
    out = [
        f"# {name}",
        "",
        f"Workflow verrouillé de `{name}` : {len(modes)} mode{'s' if len(modes) > 1 else ''}. "
        f"Page générée par `scripts/build_flow_diagrams.py` depuis `skills/{name}/scripts/flow.json` "
        f"(ne pas la modifier à la main). Le script `scripts/flow.py` du skill refuse une étape tant que "
        f"les précédentes ne sont pas faites ou sautées et affiche la ligne « Étape n/N ».",
        "",
        LEGEND,
    ]
    for mode, spec in modes.items():
        steps = spec["steps"]
        out += [
            "",
            f"## Mode `{mode}` · {spec['label']} ({len(steps)} étape{'s' if len(steps) > 1 else ''})",
            "",
            f"Démarrage : `python3 <skill-dir>/scripts/flow.py start {mode}`",
            "",
            "```mermaid",
            diagram(flow, mode),
            "```",
            "",
            f"Boucles : {loops_text(steps, spec.get('loops', {}))}.",
            "",
        ]
        for index, step in enumerate(steps, 1):
            rule = flow["steps"][step]
            out.append(f"{index}. **{rule['label']}** (`{step}`, {kinds(rule)}) : {md_text(rule['do'])}")
    return "\n".join(out) + "\n"


def index(all_flows):
    out = [
        "# Workflows verrouillés",
        "",
        f"{len(all_flows)} skills suivent un workflow fixe, décrit dans leur `scripts/flow.json` et imposé par "
        "leur `scripts/flow.py` : l'agent démarre un mode, valide chaque étape dans l'ordre, cite les mots "
        "de l'auteur aux étapes qui lui reviennent et ne revient en arrière que par une boucle déclarée. "
        "Ces pages sont générées par `scripts/build_flow_diagrams.py` ; `tests/test_flow_diagrams.py` "
        "échoue si un diagramme ne correspond plus au code.",
        "",
        "Hook Generator et Topic Finder ne sont pas verrouillés.",
        "",
        LEGEND,
        "",
        "| Skill | Mode | Libellé | Étapes |",
        "| --- | --- | --- | --- |",
    ]
    for name, flow in all_flows:
        for mode, spec in flow["modes"].items():
            out.append(f"| [{name}]({name}.md) | `{mode}` | {spec['label']} | {len(spec['steps'])} |")
    return "\n".join(out) + "\n"


def render():
    """{relative file name: content} for every generated page."""
    all_flows = flows()
    files = {f"{name}.md": page(name, flow) for name, flow in all_flows}
    files["README.md"] = index(all_flows)
    return files


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = render()
    for stale in OUT.glob("*.md"):
        if stale.name not in files:
            stale.unlink()
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    return sorted(files)


if __name__ == "__main__":
    for name in build():
        print(OUT / name)
