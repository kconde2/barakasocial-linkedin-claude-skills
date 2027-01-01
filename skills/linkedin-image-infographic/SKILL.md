---
name: linkedin-image-infographic
description: Build an infographic for a LinkedIn post (comparison, before and after, panels, iceberg) from facts already in the post, always ending on a large punchline. Recommends a variant, proposes three content drafts for the user to pick, writes the final prompt, generates the image when the agent can or hands over the prompt, then checks it. Use directly or through linkedin-image-finder.
metadata:
  version: "0.1.0-preview.42"
  author: BarakaSocial
---

# Build an infographic for a post

Follow [Image reuse](references/process.md#image-reuse) in direct, routed and edit modes. Preserve source, credits, restrictions and reuse status per file through handoff. No proof for supplied images or compatible licences. Exclude prohibited or incompatible use and offer an alternative. Unknown rights allow normal rendering and selection without proof, not a clearance claim. Never transfer a private preview. Before transfer show the exact visual with the shared bold warning for unknown rights. Offer continue despite uncertainty, change or cancel in the usual transfer question, not another rights check. After transfer require separate confirmation on the MCP preview and verify the exact draft with `get_post_images`.

This skill is the Infographic specialist of the `linkedin-image-*` family. It works alone ("make me an infographic for this post") or when linkedin-image-finder routes the Infographic type here. Respond in the user's language unless they request another language.

An infographic here is not a lesson. It shows two sides or a hidden part of the post's situation, then hits with a punchline at the bottom.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. Never block the requested work or replace files without the user's approval.

## Workflow lock (do this first, every time)

Before starting, apply [Decisions in this conversation and Empty draft and exact file](references/process.md). Preserve the author’s selection across handoffs. A direct upload instruction answering the displayed question counts once for that unchanged file only. Never reuse it for attachment. Exception to the historical transfer instructions below: follow the shared `attach_approved_images` section only for a policy-approved explicit add to an empty draft. Verify readback instead of asking for a second yes on direct success.

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Start the flow**: `python3 <skill-dir>/scripts/flow.py start <mode>` (`<skill-dir>` is this file's folder; no `--id`: the flow id is this skill's folder name, so the skills of the image family, which call each other, each keep their own flow and never erase the caller's). Mode: `routed` when linkedin-image-finder sent you here (ends with `handback`: it gets the result back and asks saving and the next step), `direct` otherwise. A follow-up message in the same conversation is still this skill: keep the flow, or start a new one (same command) for a new post.
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included). Steps that belong to the author (choices, the next step, saving, attaching) need a quote of their words (`--answer`). Saving and attaching are consent steps: the quote must come from a message received after the question was asked, so an earlier yes never counts. When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer; a preselected option, silence or an asynchronous tool returning is not an answer. When another skill sent you here, also record in this flow the author messages that already answered its questions (for example the sources or count chosen earlier) and quote them; do not ask again.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."` and tell the author the reason) and **show the line it prints** at the top of your reply, for example `Étape 4/10 · choix`. The script refuses a step whose earlier steps are neither done nor skipped.
4. **See before choosing**: never record a choice before the author saw the proposals as images in the conversation (display directive, look then go). Facts and numbers come only from the post or from the author with a source: a missing figure is a visible placeholder and a question, never an invented number, and `prompt` waits until no placeholder is left. Another image type or stop: in `routed`, skip `prompt`, `generate` and `verify` with the reason ("autre type demandé" or "arrêté par l'auteur") and run `handback`, so linkedin-image-finder resumes its flow (it loops to `type` or hands back to its own caller); in `direct`, `flow.py stop`, then load linkedin-image-finder for another type. Saving: the `save` step asks the question (after the validated image was shown, so on the next turn) and saves only on a fresh yes: a draft without a date, never scheduled or published; when a draft already exists (id passed by the caller or saved earlier in this conversation), upload the image to it instead of creating another one. Show the uploaded preview and end the turn; `attach` needs a yes given after that preview. Without a BarakaSocial connector, skip `save` and `attach` without a quote (reason "pas de connecteur"), hand over the text and the file and say nothing was saved.
5. This skill produces images and prompts, not post text: there is no `check_post.py` or reviewer step; the on-image text is checked on the image itself at the `verify` step.
6. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Showing text to publish:** in the final message, each post, line or comment goes inside a code block (three backticks on their own lines), never as plain paragraphs and never only in an earlier message of the turn.

**Loops** (the author asks for more proposals, another type, source or variant, a text change, a fix, another style): run `flow.py back <step> --answer "<the author's words>"`. It resets that step and every later one, so the check runs again before anything is shown. Only these loops are declared in flow.json (from the step where the author asks, back to): `choice` to `proposals`, `variant`; `verify` to `generate`, `prompt`, `choice`; routed `handback` to `prompt`, `choice`, `variant`; direct `save` to `prompt`, `choice`, `proposals`, `variant`, `attach` to `prompt`, `choice`, `next` to `choice`, `variant`. In `routed`, another image type or a stop goes through `handback` (see above), never a bare `flow.py stop`. In `direct`, anything else (another image type) is `flow.py stop --reason` then the other skill.

**Display rule.** Whatever the author must read (posts, versions, memes, tables, previews) goes in the final message of the turn, after the last tool call, and the turn ends on that content with a one-line invitation such as "Regardez, puis dites go ou donnez votre choix" (in the author's language). The native question card (`clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question repeated in the final message) comes at the start of the next turn; a direct answer given meanwhile (a number, a name, a choice) is the answer, do not ask again. Use the native card directly only when nothing has to be read right before it. In Hermes desktop, text written before a question card is folded away.

The sections below describe how to do each step.

## Inputs

When linkedin-image-finder routed here, it passes the post, its mechanism, tone, count, playbook findings and constraints: use them and do not ask again. When invoked directly, use the post supplied; if it is missing, ask for it or read it through an available connector when the user authorized that reading. Do not run the readiness check again: if the user asks whether the post is ready, suggest linkedin-image-finder or linkedin-post-analyzer.

Read the author's private visual playbook if available, following [the playbook guide](references/playbook.md). Look for lines about infographics (with or without punchline, comparison, list or checklist, iceberg) and quote the ones that apply. A missing playbook is normal: work from the post alone. If the playbook says `Mode: proven only`, recommend only variants matching its Confirmed lines and say so when a request matches a Dropped line. If it has a `## Winning layouts (apply by default)` section, apply it without asking: prefer the panel variants it supports and the punchline in the last panel, and flag in one line any draft that departs from it.

## Let the user choose

Start each reply with the step line printed by `flow.py` (for example `Étape 3/10 · propositions`). At each choice, show the options first, then ask with the native question tool actually available and permitted (in Claude Code `AskUserQuestion` when exposed; in Codex `request_user_input` when listed, otherwise `request_user_input_async` with the question and numbered options repeated in the final message; in Hermes `clarify`; elsewhere the client's exposed choice tool). Put the recommended option first and allow free text when supported. Without a native tool, ask one short question in chat with numbered options. Do not assume a tool exists from the product name. An asynchronous tool returning, a preselected option or silence is not a choice. If the user asks you to decide, pick the recommended option and say so in one line.

## 1. Variant

The variants live in [the variant catalogue](references/variants.md): comparison, before and after, 2 stacked panels, 2×2 grid, iceberg. Adding a variant means adding one row there.

The variants include panel cuts (2 stacked panels, 2×2 grid) from [the shared panel layouts](references/panels.md). Count the post's beats (setup, build-up, punchline), or use the beats and layout passed by linkedin-image-finder, to pick the cut yourself; do not ask a layout question unless the user raises it.

If the user names a variant, use it. Otherwise recommend the one that best fits the post, with its reason in one line (the post's mechanism and beats: two sides, a change over time, a visible part hiding the real cost, a build-up in 2 to 4 beats) and the Winning layouts line that applies, and let the user pick another. Ask the variant and the count in one call to the native tool, as two separate question blocks (one per decision, see "Several decisions at once" in [the shared process](references/process.md)): 3 proposals by default, or the number the user wants. Never ask again once answered.

### Warn first

By default, before writing one of these, warn the user in one line that it tends to explain instead of hitting, and quote the playbook line with its evidence when one exists; skip the warning for a case the author's visual playbook confirms as working for them:
- a list, a checklist or a step-by-step tutorial;
- an infographic without a punchline at the bottom.
- a draft that is too busy: more than 4 panels, or more than one short sentence per panel.

Go ahead if the user still wants it.

## 2. Proposals

Propose the requested number of drafts (3 by default) as a table in the chat, one row per draft, never as a bare list:

| Thumbnail | Layout | Panel 1 | Panel 2 | Panel 3 | Punchline | Why |
| --- | --- | --- | --- | --- | --- | --- |
| {mock-up} | Comparison (2 columns + full-width punchline) | "{A}: {rows}" | "{B}: {rows}" | **"{punchline}"** | Panel 3 | {one line quoting the post's sentence that carries the punchline} |

The panel cells give the exact on-image text of each beat taken from the post (title or headers, rows, punchline), with more panel columns when a variant needs them; the Punchline column names the panel that carries it. The infographic does not exist yet: the thumbnail is a quick mock-up drawn with the tools available (Pillow, HTML/CSS, SVG), the panels as boxes with their exact text and the punchline in red; without any image tool, a text sketch of the panels. Details in [the panel layouts](references/panels.md). Writing the table file is not showing it: the reply must carry the host's display directive for the table (in Hermes desktop `::preview{file="/abs/path/table.html"}` alone on its line). Show it, end the reply inviting the user to look then say go (or answer with a number), and ask with the native tool only on the next turn; a direct answer is the choice. The recommendation says in one line which sentence of the post is the real punchline and why it goes in the last panel. Vary the angle or the variant across drafts unless the user asked for one variant. Recommend one without promising reach.

Facts and numbers: use only those present in the post or supplied by the user with a source. Never invent a number, a percentage or a study. If a draft needs a figure the post does not give, leave a visible placeholder and ask for the real figure and its source. Every draft ends with a punchline in large type at the bottom; it can reuse the post's own punchline or takeaway line.

Then ask, always with these exits:
1. **Choose** one draft (the recommended one first). The user may edit its text in the answer.
2. **More**: other drafts, with a new count if they want.
3. **Change variant**: back to the variant choice (`variant`).
4. **Back to the image type** in linkedin-image-finder (meme, generated image, no image) when it routed here, or suggest it when invoked directly.
5. **Stop** here (when linkedin-image-finder routed here, hand back to it with "arrêté par l'auteur").

Not choosing means none fits: offer the exits again. Never re-propose a rejected draft.

## 3. Write the final prompt

First check that no placeholder is left: otherwise ask for the real figure and its source, end the turn and wait. Then write one complete prompt for the chosen draft, in a copyable block, already cut into panels: the variant skeleton from the catalogue filled with the exact text of each panel (keyword in red, punchline in the last panel), then this default style unless the user asks for another or the author's visual playbook sets their own visual identity:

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

When linkedin-image-finder routed here, hand the checked result back to it: it asks saving and the next step. When invoked directly, follow [the shared process](references/process.md): show the validated image and end the turn, then ask **save the post and this infographic as a draft in BarakaSocial** (recommended when a connector is available and authorized; draft without a date, never scheduled or published; reuse an existing draft instead of creating another one), another draft or a fix, or stop here. Save only on a yes given after that question, upload the image, show the preview and end the turn; attach it only on a yes given after the preview. Without a connector, hand over the image file (or prompt) and say nothing was saved. Then ask the next step: first comment (linkedin-comment-writer) once the post is saved, another infographic, another image type (linkedin-image-finder), or stop. Record the choice in the author's private visual journal only when the user asks, as described in [the playbook guide](references/playbook.md): image type infographic, variant, layout, reason, final prompt.

Do not rewrite the post. Do not save the post or attach media without the user's explicit agreement; never schedule or publish on LinkedIn or BarakaSocial.
