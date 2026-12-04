---
name: linkedin-image-infographic
description: Build an infographic for a LinkedIn post (comparison, before and after, panels, iceberg) from facts already in the post, always ending on a large punchline. Recommends a variant, proposes three content drafts for the user to pick, writes the final prompt, generates the image when the agent can or hands over the prompt, then checks it. Use directly or through linkedin-image-finder.
metadata:
  version: "0.1.0-preview.20"
  author: BarakaSocial
---

# Build an infographic for a post

This skill is the Infographic specialist of the `linkedin-image-*` family. It works alone ("make me an infographic for this post") or when linkedin-image-finder routes the Infographic type here. Respond in the user's language unless they request another language.

An infographic here is not a lesson. It shows two sides or a hidden part of the post's situation, then hits with a punchline at the bottom.

## Inputs

When linkedin-image-finder routed here, it passes the post, its mechanism, tone, count, playbook findings and constraints: use them and do not ask again. When invoked directly, use the post supplied; if it is missing, ask for it or read it through an available connector when the user authorized that reading. Do not run the readiness check again: if the user asks whether the post is ready, suggest linkedin-image-finder or linkedin-post-analyzer.

Read the author's private visual playbook if available, following [the playbook guide](references/playbook.md). Look for lines about infographics (with or without punchline, comparison, list or checklist, iceberg) and quote the ones that apply. A missing playbook is normal: work from the post alone. If the playbook says `Mode: proven only`, recommend only variants matching its Confirmed lines and say so when a request matches a Dropped line. If it has a `## Winning layouts (apply by default)` section, apply it without asking: prefer the panel variants it supports and the punchline in the last panel, and flag in one line any draft that departs from it.

## Let the user choose

Start each step with one short line naming it, for example "Step 2/5 · Proposals". At each choice, show the options first, then ask with the native question tool actually available and permitted (in Claude Code `AskUserQuestion` when exposed; in Codex `request_user_input_async` when available and permitted, otherwise `request_user_input` if the mode allows it; in Hermes `clarify`; elsewhere the client's exposed choice tool). Put the recommended option first and allow free text when supported. Without a native tool, ask one short question in chat with numbered options. Do not assume a tool exists from the product name. An asynchronous tool returning, a preselected option or silence is not a choice. If the user asks you to decide, pick the recommended option and say so in one line.

## 1. Variant

The variants live in [the variant catalogue](references/variants.md): comparison, before and after, 2 stacked panels, 2×2 grid, iceberg. Adding a variant means adding one row there.

The variants include panel cuts (2 stacked panels, 2×2 grid) from [the shared panel layouts](references/panels.md). Count the post's beats (setup, build-up, punchline), or use the beats and layout passed by linkedin-image-finder, to pick the cut yourself; do not ask a layout question unless the user raises it.

If the user names a variant, use it. Otherwise recommend the one that best fits the post, with its reason in one line (the post's mechanism and beats: two sides, a change over time, a visible part hiding the real cost, a build-up in 2 to 4 beats) and the Winning layouts line that applies, and let the user pick another. Ask the variant and the count in one question when the tool allows it: 3 proposals by default, or the number the user wants. Never ask again once answered.

### Warn first

Before writing one of these, warn the user in one line that it tends to explain instead of hitting, and quote the playbook line with its evidence when one exists:
- a list, a checklist or a step-by-step tutorial;
- an infographic without a punchline at the bottom.
- a draft that is too busy: more than 4 panels, or more than one short sentence per panel.

Go ahead if the user still wants it.

## 2. Proposals

Propose the requested number of drafts (3 by default) as a table in the chat, one row per draft, never as a bare list:

| Thumbnail | Layout | Panel 1 | Panel 2 | Panel 3 | Punchline | Why |
| --- | --- | --- | --- | --- | --- | --- |
| {mock-up} | Comparison (2 columns + full-width punchline) | "{A}: {rows}" | "{B}: {rows}" | **"{punchline}"** | Panel 3 | {one line quoting the post's sentence that carries the punchline} |

The panel cells give the exact on-image text of each beat taken from the post (title or headers, rows, punchline), with more panel columns when a variant needs them; the Punchline column names the panel that carries it. The infographic does not exist yet: the thumbnail is a quick mock-up drawn with the tools available (Pillow, HTML/CSS, SVG), the panels as boxes with their exact text and the punchline in red; without any image tool, a text sketch of the panels. Details in [the panel layouts](references/panels.md). Writing the table file is not showing it: the reply must carry the host's display directive for the table (in Hermes desktop `::preview{file="/abs/path/table.html"}` alone on its line). When the host renders the table only once the reply ends (Hermes desktop), show it, end the reply inviting the user to look then say go (or answer with a number), and ask with the native tool only on go; a direct answer is the choice. The recommendation says in one line which sentence of the post is the real punchline and why it goes in the last panel. Vary the angle or the variant across drafts unless the user asked for one variant. Recommend one without promising reach.

Facts and numbers: use only those present in the post or supplied by the user with a source. Never invent a number, a percentage or a study. If a draft needs a figure the post does not give, leave a visible placeholder and ask for the real figure and its source. Every draft ends with a punchline in large type at the bottom; it can reuse the post's own punchline or takeaway line.

Then ask, always with these exits:
1. **Choose** one draft (the recommended one first). The user may edit its text in the answer.
2. **More**: other drafts, with a new count if they want.
3. **Change variant**: back to step 1.
4. **Back to the image type** in linkedin-image-finder (meme, generated image, no image) when it routed here, or suggest it when invoked directly.
5. **Stop** here.

Not choosing means none fits: offer the exits again. Never re-propose a rejected draft.

## 3. Write the final prompt

Write one complete prompt for the chosen draft, in a copyable block, already cut into panels: the variant skeleton from the catalogue filled with the exact text of each panel (keyword in red, punchline in the last panel), then this default style unless the user asks for another:

- house visual: white background, large black text, red accents, simple clean shapes or icons;
- vertical 4:5, 1080×1350;
- readable on mobile, the punchline is the largest text, at the bottom;
- exact text without spelling mistakes, accents kept, no other text;
- no logo, no real brand, no watermark.

The infographic is always generated from this prompt, never copied or traced from someone else's infographic.

## 4. Generate or hand over

- If an image generation tool is actually available in this session, generate the image from that prompt and show it in the conversation.
- Otherwise say plainly that this agent cannot generate images and give the prompt so the user can run it in another tool. Never pretend an image was generated.

Do not send the post or prompt to a service the user did not choose.

## 5. Check and next step

When an image is generated or the user shares one, inspect it: exact text and accents, red accents where planned, clear panel separations, row, column and panel order, the punchline readable on mobile at the bottom, nothing cropped or overflowing, no logo. Check the downloaded file when the preview may hide part of it. Propose one targeted fix per defect rather than starting over.

When linkedin-image-finder routed here, hand the result back to it: it asks the next-step question. When invoked directly, follow [the shared process](references/process.md) and ask one question with the next steps: **save the post and this infographic as a draft in BarakaSocial** (recommended when a connector is available and authorized; draft without a date, image uploaded then confirmed by the user), another image type (linkedin-image-finder), stop here. Without a connector, hand over the image or prompt and say nothing was saved. Record the choice in the author's private visual journal only when the user asks, as described in [the playbook guide](references/playbook.md): image type infographic, variant, layout, reason, final prompt.

Do not rewrite the post. Do not save the post or attach media without the user's explicit agreement; never schedule or publish on LinkedIn or BarakaSocial. This preview ships without an automatic update check: the user updates it manually.
