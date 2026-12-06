"""Build docs/processus/index.html from the Markdown process files next to it.

The .md files are the source: edit them, then run
    python3 scripts/build_process_atlas.py
The locked workflows (docs/processus/flows/<skill>.md, generated from each skill's
flow.json by scripts/build_flow_diagrams.py) get their own group in the navigation.
Standard library only. The page loads Mermaid from a CDN.
"""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "docs" / "processus"


def inline(text):
    # Markdown backslash escapes (\< \* ...) are written for GitHub; show the plain character.
    text = re.sub(r"\\([\\*<>`])", r"\1", text)
    text = escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    return text


def render(md):
    title, html, diagram = "", [], ""
    lines = md.splitlines()
    i, in_list = 0, False
    in_ol = False
    while i < len(lines):
        line = lines[i]
        if line.startswith("```mermaid"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            diagram = "\n".join(lines[i + 1:j])
            if in_list:
                html.append("</ul>"); in_list = False
            html.append('<div class="mermaid">' + escape(diagram, quote=False) + "</div>")
            i = j + 1
            continue
        if line.startswith("| "):
            j = i
            while j < len(lines) and lines[j].startswith("| "):
                j += 1
            if in_list:
                html.append("</ul>"); in_list = False
            rows = [[cell.strip() for cell in row.strip().strip("|").split("|")]
                    for row in lines[i:j] if not re.match(r"^\|[\s\-:|]+\|$", row.strip())]
            head, body = rows[0], rows[1:]
            html.append("<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr>"
                        + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>" for row in body)
                        + "</table>")
            i = j
            continue
        numbered = re.match(r"^\d+\. (.*)", line)
        if in_ol and not numbered:
            html.append("</ol>"); in_ol = False
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            if in_list:
                html.append("</ul>"); in_list = False
            html.append("<h2>" + inline(line[3:]) + "</h2>")
        elif numbered:
            if not in_ol:
                html.append("<ol>"); in_ol = True
            html.append("<li>" + inline(numbered.group(1)) + "</li>")
        elif line.startswith("- "):
            if not in_list:
                html.append("<ul>"); in_list = True
            html.append("<li>" + inline(line[2:]) + "</li>")
        elif line.strip():
            if in_list:
                html.append("</ul>"); in_list = False
            html.append("<p>" + inline(line) + "</p>")
        i += 1
    if in_list:
        html.append("</ul>")
    if in_ol:
        html.append("</ol>")
    return title, "\n".join(html)


def build():
    sections, nav = [], []
    pages = [(path.stem, path) for path in sorted(DIR.glob("[0-9][0-9]-*.md"))]
    flows = [("flow-" + path.stem, path) for path in sorted((DIR / "flows").glob("linkedin-*.md"))]
    for group, items in ((None, pages), ("Workflows verrouillés", flows)):
        if group and items:
            nav.append(f"<b>{escape(group)}</b>")
        for slug, path in items:
            title, body = render(path.read_text(encoding="utf-8"))
            nav.append(f'<a href="#{slug}" data-slug="{slug}">{escape(title)}</a>')
            source = path.relative_to(DIR).as_posix()
            sections.append(
                f'<section id="{slug}"><h1>{escape(title)}</h1>{body}'
                f'<p class="src">Source : <code>docs/processus/{source}</code></p></section>'
            )
    page = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Processus · Système LinkedIn BarakaSocial</title>
<style>
:root {{ color-scheme: light dark; --b: #8884; --a: #2e9e5b; }}
body {{ margin:0; font-family: system-ui, sans-serif; display:flex; min-height:100vh; }}
nav {{ width:230px; flex:none; border-right:1px solid var(--b); padding:1rem .8rem; position:sticky; top:0; height:100vh; box-sizing:border-box; }}
nav b {{ display:block; margin:.8rem 0; }}
nav {{ overflow-y:auto; }}
nav a {{ display:block; padding:.45rem .6rem; border-radius:8px; text-decoration:none; color:inherit; margin-bottom:.2rem; }}
nav a.on {{ background:color-mix(in srgb, var(--a) 18%, transparent); font-weight:600; }}
main {{ flex:1; padding:1.2rem 2rem; max-width:1100px; }}
section {{ display:none; }} section.on {{ display:block; }}
h1 {{ font-size:1.4rem; margin-top:0; }}
h2 {{ font-size:1.1rem; margin-top:2rem; }}
.mermaid {{ margin:1rem 0; }}
.src {{ opacity:.6; font-size:.85rem; }}
code {{ font-size:.85em; }}
table {{ border-collapse:collapse; margin:.5em 0 1em; }} th, td {{ border:1px solid #ccc; padding:.3em .6em; text-align:left; }}
</style></head>
<body>
<nav><b>Processus</b>{''.join(nav)}</nav>
<main>{''.join(sections)}</main>
<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
const dark = matchMedia("(prefers-color-scheme: dark)").matches;
mermaid.initialize({{ startOnLoad:false, securityLevel:"loose", theme: dark ? "dark" : "default" }});
const done = new Set();
async function show() {{
  const slug = location.hash.slice(1) || document.querySelector("section").id;
  document.querySelectorAll("section").forEach(s => s.classList.toggle("on", s.id === slug));
  document.querySelectorAll("nav a").forEach(a => a.classList.toggle("on", a.dataset.slug === slug));
  if (!done.has(slug)) {{ done.add(slug); await mermaid.run({{ nodes: document.getElementById(slug).querySelectorAll(".mermaid") }}); }}
  scrollTo(0, 0);
}}
addEventListener("hashchange", show); show();
</script>
</body></html>
"""
    out = DIR / "index.html"
    out.write_text(page, encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build())
