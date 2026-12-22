"""Build the workflow maps from every skills/*/scripts/flow.json.

flow.json is the workflow a locked skill follows (enforced by its scripts/flow.py).
The model is a two-level statechart (UML state machine, Mermaid stateDiagram-v2):
- the system map: one state per skill, transitions = the next steps between skills
  (a step's declared "choices" in flow.json, otherwise the skill's row of the shared
  references/process.md table);
- one map per skill and mode: a composite state holding its steps in order, loops as
  transitions back, the author's next-step question as a <<choice>> pseudostate.
Outputs, all generated (edit flow.json or process.md, then run
    python3 scripts/build_flow_diagrams.py):
- docs/processus/flows/<skill>.md and README.md (system map and index), for readers;
- skills/<skill>/references/flow-map.md, shipped with each locked skill, for the agent.
tests/test_flow_diagrams.py fails when a committed file differs from this output.
Standard library only.
"""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
OUT = ROOT / "docs" / "processus" / "flows"
PROCESS = SKILLS / "linkedin-post-writer" / "references" / "process.md"
MAP = "references/flow-map.md"

AUTHOR = "\U0001F464"     # person: the author answers
MATERIAL = "\U0001F4CC"   # pin: real material (who, what, when)

LEGEND = (
    "Légende (diagramme d'états UML) : le grand cadre est le skill, ses étapes dedans dans l'ordre · "
    "cadre en pointillés : étape que l'agent peut sauter en disant pourquoi, les autres sont obligatoires · "
    f"{AUTHOR} étape de l'auteur (l'agent pose la question puis attend sa réponse) · "
    f"{MATERIAL} matière réelle exigée (qui, quoi, quand) · "
    "flèche « boucle » : retour vers une étape antérieure que l'auteur peut demander · "
    "losange : question de suite posée à l'auteur, une flèche par suite déclarée (vers un autre skill, "
    "un retour ou l'arrêt) · ● début, ◉ fin."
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


def edge_text(text):
    # A colon starts the transition label in stateDiagram: keep labels colon-free.
    return label_text(text).replace(":", " -")


def short(name):
    """Display name of a skill: linkedin-post-writer -> Post Writer."""
    return " ".join(w.capitalize() for w in name.removeprefix("linkedin-").split("-"))


def skill_id(name):
    return "k_" + re.sub(r"[^a-z0-9]", "_", name.removeprefix("linkedin-"))


def step_name(index, rule):
    marks = (f"{AUTHOR} " if rule.get("author") else "") + (f"{MATERIAL} " if rule.get("material") else "")
    return label_text(f"{marks}{index}. {rule['label']}")


def available(flow, mode):
    """Choices of the mode's last step that the engine accepts in this mode."""
    spec = flow["modes"][mode]
    last = spec["steps"][-1]
    loops = spec.get("loops", {}).get(last, [])
    return {cid: c for cid, c in flow["steps"][last].get("choices", {}).items()
            if not (c.get("loop") and c["loop"] not in loops) and mode not in c.get("not_in", [])}


def diagram(flow, mode, name="skill"):
    """One mode of a skill as a statechart: composite state, steps, loops, next-step choice."""
    spec = flow["modes"][mode]
    steps = spec["steps"]
    last = flow["steps"][steps[-1]]
    choices = available(flow, mode)
    lines = ["stateDiagram-v2", "    classDef optional stroke-dasharray:5 4",
             f'    state "{label_text(short(name))} · {mode}" as skill {{']
    for index, step in enumerate(steps, 1):
        lines.append(f'        state "{step_name(index, flow["steps"][step])}" as {node_id(step)}')
    lines.append(f"        [*] --> {node_id(steps[0])}")
    for first, second in zip(steps, steps[1:]):
        lines.append(f"        {node_id(first)} --> {node_id(second)}")
    for source in steps:
        for target in spec.get("loops", {}).get(source, []):
            lines.append(f"        {node_id(source)} --> {node_id(target)} : boucle")
    lines.append(f"        {node_id(steps[-1])} --> [*]")
    lines.append("    }")
    lines.append("    [*] --> skill")
    if choices:
        lines.append("    state suite <<choice>>")
        lines.append(f"    skill --> suite : {AUTHOR} {edge_text(last['label'])}")
        for cid, choice in choices.items():
            text = edge_text(choice["label"])
            if choice.get("handoff"):
                target = skill_id(choice["handoff"])
                mode_text = f" · {choice['handoff_mode']}" if choice.get("handoff_mode") else ""
                lines.append(f'    state "{label_text(short(choice["handoff"]) + mode_text)}" as {target}')
                lines.append(f"    suite --> {target} : {text}")
                if choice.get("returns"):
                    lines.append(f"    {target} --> suite : retour")
            elif choice.get("restart"):
                lines.append(f"    suite --> skill : {text} (nouveau parcours {choice['restart']})")
            elif choice.get("loop"):
                index = steps.index(choice["loop"]) + 1
                lines.append(f"    suite --> skill : {text} (retour à {index}. {edge_text(flow['steps'][choice['loop']]['label'])})")
            else:
                lines.append(f"    suite --> [*] : {text}")
    elif spec.get("relay"):
        target = skill_id(spec["relay"])
        lines.append(f'    state "{short(spec["relay"])} · {mode}" as {target}')
        lines.append(f"    skill --> {target} : relais")
    else:
        lines.append("    skill --> [*]")
    optional = [node_id(s_) for s_ in steps if flow["steps"][s_].get("skippable", True)]
    if optional:
        lines.append(f"    class {','.join(optional)} optional")
    return "\n".join(lines)


def process_edges():
    """{skill: [next skills]} from the table of process.md: its 'Possible next steps' column
    ("Same as X" copies X's next steps) plus the reverse of its 'Usually comes from' column."""
    text = PROCESS.read_text(encoding="utf-8")
    table = text.split("## Next steps per skill", 1)[1].split("\n## ", 1)[0]
    names = lambda cell: [n for n in dict.fromkeys(re.findall(r"linkedin-[a-z]+(?:-[a-z]+)*", cell))
                          if (SKILLS / n).exists()]
    rows = {}
    for row in table.splitlines():
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[0].startswith("linkedin-"):
            rows[cells[0]] = cells
    edges = {name: [] for name in rows}
    for name, (_, comes_from, nexts) in rows.items():
        same = re.match(r"Same as (linkedin-[a-z-]+)", nexts)
        targets = names(rows[same.group(1)][2]) if same else names(nexts)
        edges[name] += [t for t in targets if t != name]
        for source in names(comes_from):
            if source != name and source in edges:
                edges[source].append(name)
    return {name: list(dict.fromkeys(targets)) for name, targets in edges.items()}


def system_edges(all_flows):
    """(source, target, label) between skills: declared choices first, process.md otherwise."""
    declared = {}
    for name, flow in all_flows:
        for rule in flow["steps"].values():
            for choice in rule.get("choices", {}).values():
                if choice.get("handoff"):
                    declared.setdefault(name, {}).setdefault(choice["handoff"], choice["label"])
    out = []
    for source, targets in process_edges().items():
        named = declared.get(source, {})
        out += [(source, t, label) for t, label in named.items()]
        out += [(source, t, "") for t in targets if t not in named]
    return out


STAGES_FR = {"Onboarding": "Accueil", "Topic": "Sujet", "Angle": "Angle", "Write": "Rédaction",
             "Verdict": "Verdict", "Image": "Image", "Comment": "Commentaire", "Review": "Revue",
             "Profile": "Profil"}


def stages():
    """[(French stage name, [skills])] in process order, from the Stage table of process.md.
    A skill belongs to the stage whose row names it first (Post Writer: Write, Image Finder: Image),
    otherwise to the first row that names it; skills named nowhere go to a last group."""
    text = PROCESS.read_text(encoding="utf-8")
    table = text.split("| Stage | Skills | Result |", 1)[1].split("\n\n", 1)[0]
    rows = []
    for row in table.splitlines():
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        key = re.sub(r"\s*\(.*", "", cells[0]) if len(cells) == 3 else ""
        if key in STAGES_FR:
            found = [n for n in dict.fromkeys(re.findall(r"linkedin-[a-z]+(?:-[a-z]+)*", cells[1]))
                     if (SKILLS / n).exists()]
            rows.append((STAGES_FR[key], found))
    home = {found[0]: stage for stage, found in rows if found}
    for stage, found in rows:
        for name in found:
            home.setdefault(name, stage)
    out = [(stage, [n for n in found if home[n] == stage]) for stage, found in rows]
    out = [(stage, names) for stage, names in out if names]
    rest = sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md") if p.parent.name not in home)
    if rest:
        out.append(("Hors parcours", rest))
    return out


def system_diagram(all_flows):
    """System map: one state per stage of the process (a composite when it holds several skills),
    transitions between stages, and inside a stage the routing between its skills."""
    groups = stages()
    where = {name: i for i, (_, names) in enumerate(groups) for name in names}
    node = lambda i: f"g{i}"
    lines = ["stateDiagram-v2", "    direction LR"]
    inner = {}
    cross = []
    for source, target, label in system_edges(all_flows):
        a, b = where[source], where[target]
        if a == b:
            inner.setdefault(a, []).append((source, target))
        elif (a, b) not in cross:
            cross.append((a, b))
    for i, (stage, names) in enumerate(groups):
        if len(names) == 1:
            lines.append(f'    state "{label_text(stage)} · {label_text(short(names[0]))}" as {node(i)}')
            continue
        lines.append(f'    state "{label_text(stage)}" as {node(i)} {{')
        for name in names:
            lines.append(f'        state "{label_text(short(name))}" as {skill_id(name)}')
        for source, target in dict.fromkeys(inner.get(i, [])):
            lines.append(f"        {skill_id(source)} --> {skill_id(target)}")
        lines.append("    }")
    lines.append(f"    [*] --> {node(0)}")
    for a, b in cross:
        lines.append(f"    {node(a)} --> {node(b)}")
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
            diagram(flow, mode, name),
            "```",
            "",
            f"Boucles : {loops_text(steps, spec.get('loops', {}))}.",
            "",
        ]
        for index, step in enumerate(steps, 1):
            rule = flow["steps"][step]
            out.append(f"{index}. **{rule['label']}** (`{step}`, {kinds(rule)}) : {md_text(rule['do'])}")
        out += choices_text(flow["steps"][steps[-1]], available(flow, mode))
    return "\n".join(out) + "\n"


def choices_text(rule, choices=None):
    choices = rule.get("choices") if choices is None else choices
    if not choices:
        return []
    out = ["", f"Suites déclarées ({AUTHOR} {rule['label']}, vérifiées par `flow.py offer` puis `flow.py done --choice`) :", ""]
    for cid, choice in choices.items():
        if choice.get("handoff"):
            where = f"passe la main à `{choice['handoff']}`" + (f" ({choice['handoff_mode']})" if choice.get("handoff_mode") else "")
            where += ", qui rend la main ici" if choice.get("returns") else ""
        elif choice.get("restart"):
            where = f"nouveau parcours en mode `{choice['restart']}`"
        elif choice.get("loop"):
            where = f"retour à l'étape `{choice['loop']}`"
        else:
            where = "fin du parcours"
        out.append(f"- `{cid}` · {choice['label']} : {where}")
    return out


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
        "Topic Finder n'est pas verrouillé.",
        "",
        "## Carte du système",
        "",
        "Un état par skill ; une flèche par suite possible d'un skill à l'autre (les suites déclarées dans "
        "`flow.json`, nommées, sinon la ligne du skill dans `references/process.md`). Chaque skill a sa propre "
        "carte d'étapes, listée plus bas.",
        "",
        "```mermaid",
        system_diagram(all_flows),
        "```",
        "",
        "## Cartes des skills",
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


def skill_map(name, flow, all_flows):
    """references/flow-map.md shipped with a locked skill: where it sits, then its own steps."""
    out = [
        f"# Flow map: {name}",
        "",
        "Generated from `scripts/flow.json` and the shared `references/process.md` "
        "(do not edit by hand). Read it to see where you are and what can come next. "
        "`scripts/flow.py` stays the authority: it refuses a step out of order and an undeclared choice.",
        "",
        "## Where this skill sits",
        "",
        f"Next steps of the other skills that lead here: "
        + (", ".join(f"`{src}`" for src, t, _ in system_edges(all_flows) if t == name) or "none") + ".",
        f"Next steps from here: "
        + (", ".join(f"`{t}`" + (f" ({lbl})" if lbl else "") for src, t, lbl in system_edges(all_flows) if src == name) or "none") + ".",
        "",
        "Legend (French, as shown to the author): " + LEGEND,
    ]
    for mode, spec in flow["modes"].items():
        out += ["", f"## Mode `{mode}` · {spec['label']} ({len(spec['steps'])} steps)", "",
                "```mermaid", diagram(flow, mode, name), "```"]
        out += choices_text(flow["steps"][spec["steps"][-1]], available(flow, mode))
    return "\n".join(out) + "\n"


def render_maps():
    """{skill name: content of its references/flow-map.md}."""
    all_flows = flows()
    return {name: skill_map(name, flow, all_flows) for name, flow in all_flows}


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
    for name, content in render_maps().items():
        (SKILLS / name / MAP).write_text(content, encoding="utf-8")
    return sorted(files)


if __name__ == "__main__":
    for name in build():
        print(OUT / name)