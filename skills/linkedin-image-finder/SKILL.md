---
name: linkedin-image-finder
description: >-
  Decide whether a LinkedIn post is ready and needs an image, propose visual directions in different styles informed by the author's own results, then let the user pick the image type and route it: real uncaptioned photos to linkedin-image-photo, memes to linkedin-image-meme, infographics to linkedin-image-infographic, generated images (fake photo, panels, scene, fake screen) handled here with a final prompt generated when the agent can or handed over.
metadata:
  version: "0.1.0-preview.42"
  author: BarakaSocial
---

# Find a visual for a post

Follow [Image reuse](references/process.md#image-reuse) in direct, routed and edit modes. Preserve source, credits, restrictions and reuse status per file through handoff. No proof for supplied images or compatible licences. Exclude prohibited or incompatible use and offer an alternative. Unknown rights allow normal rendering and selection without proof, not a clearance claim. Never transfer a private preview. Before transfer show the exact visual with the shared bold warning for unknown rights. Offer continue despite uncertainty, change or cancel in the usual transfer question, not another rights check. After transfer require separate confirmation on the MCP preview and verify the exact draft with `get_post_images`.

This skill is the router of the `linkedin-image-*` family. It decides whether the post is ready and needs an image, then which type of image. Each type has its specialist: linkedin-image-photo for real photos, linkedin-image-meme for memes, linkedin-image-infographic for infographics. Generated images (fake photo, panels, scene, fake screen) stay in this skill.

Use the active post and request without imposing a questionnaire. If the text is missing, ask for it or read it through an available connector when the user authorized that reading. For the latest published post, filter published posts and sort by publication date descending, not last edit date.

Respond in the user's language unless they request another language. Preserve the author's text and creative freedom. Distinguish inferred audience information from supplied facts.

## Workflow lock (do this first, every time)

Before starting, apply [Decisions in this conversation and Empty draft and exact file](references/process.md). Preserve the author’s selection across handoffs. A direct upload instruction answering the displayed question counts once for that unchanged file only. Never reuse it for attachment. Exception to the historical transfer instructions below: follow the shared `attach_approved_images` section only for a policy-approved explicit add to an empty draft. Verify readback instead of asking for a second yes on direct success.

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Start the flow**: `python3 <skill-dir>/scripts/flow.py start <mode>` (`<skill-dir>` is this file's folder; no `--id`: the flow id is this skill's folder name, so the skills of the image family, which call each other, each keep their own flow and never erase the caller's). Mode: `full` when the author asks for an image for a post; `routed` when another skill sends a post it already checked (linkedin-post-writer, its specialists, linkedin-post-analyzer, linkedin-takeaway-line), with the draft id when it was saved: no readiness check, and the flow ends with `handback`, the caller then asks its own next step. When a step is already answered by the request ("I want an infographic"), quote it with `--answer` instead of asking again. A follow-up message in the same conversation is still this skill: keep the flow, or start a new one (same command) for a new post.
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included). Steps that belong to the author (choices, the next step, saving, attaching) need a quote of their words (`--answer`). Saving and attaching are consent steps: the quote must come from a message received after the question was asked, so an earlier yes never counts. When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer; a preselected option, silence or an asynchronous tool returning is not an answer.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."` and tell the author the reason) and **show the line it prints** at the top of your reply, for example `Étape 7/13 · choix`. The script refuses a step whose earlier steps are neither done nor skipped.
4. **See before choosing**: never record a choice before the author saw the proposals as images in the conversation (display directive, look then go). When you route to linkedin-image-photo, linkedin-image-meme or linkedin-image-infographic, the specialist starts its own flow in mode `routed`; record each new author message in both flows, then come back here: skip `prompt` and `generate` (and `verify` when the specialist already checked) with the reason "fait par le spécialiste", and quote the choice made in its flow at `choice`. If the specialist returns "autre type", loop `proposals` back to `type`. Weak post: `weak` needs the author's choice (strengthen with linkedin-post-writer means `flow.py stop` then that skill); when the post is ready, skip `weak` without a quote (reason "post prêt"). No useful image (or type "pas d'image"): skip `mechanism` to `verify` (author steps without a quote, reason "pas d'image utile"), then `save` offers, in `full`: save the post alone as a draft, an image anyway (loop back to `mechanism`), stop; in `routed` (the caller already asked saving): an image anyway, or no image (skip `save` and `attach`, then `handback`). **Routed stops always hand back**: when the author stops at `choice` or `save` in `routed`, skip the remaining steps up to `attach` with the reason "arrêté par l'auteur" and run `handback`, so the caller resumes its flow and asks its own next step (first comment, analysis); never end a routed flow with a bare `flow.py stop`. Saving: the `save` step asks the question (after the validated image was shown, so on the next turn) and saves only on a fresh yes: a draft without a date, never scheduled or published; when a draft already exists (id passed by the caller or saved earlier in this conversation), upload the image to it instead of creating another one. Show the uploaded preview and end the turn; `attach` needs a yes given after that preview. Without a BarakaSocial connector, skip `save` and `attach` without a quote (reason "pas de connecteur"), hand over the text and the file and say nothing was saved.
5. This skill produces images and prompts, not post text: there is no `check_post.py` or reviewer step; the on-image text is checked on the image itself at the `verify` step.
6. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Showing text to publish:** in the final message, each post, line or comment goes inside a code block (three backticks on their own lines), never as plain paragraphs and never only in an earlier message of the turn.

**Loops** (the author asks for more proposals, another type, source or variant, a text change, a fix, another style): run `flow.py back <step> --answer "<the author's words>"`. It resets that step and every later one, so the check runs again before anything is shown. Only these loops are declared in flow.json (from the step where the author asks, back to): `proposals` to `type`; `choice` to `proposals`, `type`, `mechanism`; `generate` to `prompt` (same prompt, another style), `choice`; `verify` to `generate`, `prompt`, `choice`, `proposals`; `save` and `attach` to `prompt`, `choice`, `proposals`, `type` (`save` also to `mechanism`: an image anyway); `next` (full) or `handback` (routed) to `proposals`, `type`. A specialist that hands back "autre type demandé" is the `proposals` to `type` loop; one that hands back "arrêté par l'auteur" is quoted at `choice` as a stop.

**Display rule.** Whatever the author must read (posts, versions, memes, tables, previews) goes in the final message of the turn, after the last tool call, and the turn ends on that content with a one-line invitation such as "Regardez, puis dites go ou donnez votre choix" (in the author's language). The native question card (`clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question repeated in the final message) comes at the start of the next turn; a direct answer given meanwhile (a number, a name, a choice) is the answer, do not ask again. Use the native card directly only when nothing has to be read right before it. In Hermes desktop, text written before a question card is folded away.

The sections below describe how to do each step.

## Let the user choose

This workflow is a sequence of choices. At each decision point (continue despite a weak post, image type, image direction, meme candidate), show the options first, then ask the user to pick. When the options are images (meme templates, generated variants), the user must see each one in the conversation before choosing, displayed with the host's image mechanism and labelled with the same name as in the question. Inspecting them yourself is not enough, and a link alone is not a preview. Show them as a small table, one row per option: the image itself as a small thumbnail (each image separately, no montage) and the columns described below. Use the host's way to display images inside a table when it has one; otherwise show each small image followed by its row. The table belongs in the chat itself: if the host can render images or an inline HTML widget inside the conversation, use that, never a separate browser window. Only if the client cannot show images in the conversation at all (for example a terminal), write the same table as a small local HTML page (thumbnails embedded or linked to downloaded files, name, source link, why, proposed text), open it with the system's default browser when permitted, and give its path. Never ask the user to choose among images they cannot see. Writing the table file is not showing it: the reply must carry the host's display directive for that table (in Hermes desktop `::preview{file="/abs/path/table.html"}` alone on its line). Never fall back to a list of large images instead of the table.

**Look, then go, then choose.** Some hosts render the table only once the reply ends (Hermes desktop does), so a question asked in the same reply appears before the table exists. There, work in two steps: (1) show the table for one post or version at a time and end the reply with one line such as "Take your time to look, then say go (or answer with a number)"; (2) when the user says go, ask with the native question tool, the table now visible above. A direct answer (a number, a name) is the choice: do not ask again. Do the same on every host (display rule above).

Proposals are always shown as a table in the chat, one row per proposal, never as a bare list, with these columns: **Thumbnail | Layout | Panel 1 | Panel 2 | Panel 3** (more panel columns when a layout has more) **| Punchline | Why**. Panel cells hold the exact text of each beat taken from the post; the Punchline column names the panel that carries it; Why is one line quoting the post's sentence that carries the punchline. When the image does not exist yet (generated image, infographic), the thumbnail is a quick mock-up drawn with the tools available (Pillow, HTML/CSS, SVG): the panels as boxes with their exact text, the punchline in red; without any image tool, a text sketch of the panels. Details in [the panel layouts](references/panels.md). The recommendation says in one line which sentence of the post is the real punchline and why it goes in the last panel.

Then ask using the native question tool actually available and permitted in this session:
- In Claude Code, use `AskUserQuestion` when exposed. In Hermes, use `clarify`. In Codex, use `request_user_input` when it is listed (it waits for the answer; do not assume it is missing because the session is in Default mode), otherwise `request_user_input_async`: it does not wait and its card can vanish when the turn ends, so also repeat the question and its numbered options in the final message. In another client, use its exposed native choice tool if available; do not assume a tool exists based on the product name.
- Put the recommended option first and allow a free-text answer when the tool supports it.
- If no native tool is available, ask one short question in chat with numbered options.

### Where we are

Start each reply with the step line printed by `flow.py` (for example `Étape 6/13 · propositions`). The user always knows where they are and can go back through the declared loops.

### After each set of proposals

Proposals never trap the user. After showing a set, always offer these exits in the same question:
1. **Choose** one of the proposals (the recommended one first).
2. **More**: another set of the same type, with a new count if they want.
3. **My own idea**: the user describes it; turn it into a direction, then continue with the final prompt (`prompt`).
4. **Change type or style**: loop back to the image type choice (`type`).
5. **Back** to the mechanism (`mechanism`), or **stop** here (in `routed`, stopping still hands back to the caller).

Not choosing means none fits: offer the exits again rather than pushing a proposal. Loop as long as the user wants. Never re-propose an option already rejected in this conversation.

Wait for the answer before the step that depends on it. An asynchronous tool returning is not the user's answer, and a preselected option or silence is not a choice. Do not ask again for something already chosen. If the user asks you to decide, pick the recommended option and say so in one line.

Follow the steps in order. Skip a step only when the user already supplied its result, explicitly asks to skip it, or the flow's own condition applies (post ready, no useful image, specialist already did it, no connector), said to the author.

## 0. Is the post ready?

A good image does not save a weak post. Before any visual work, check the text briefly: a situation the reader recognizes early, and a clear punchline or turn. Also flag an external link in the body or a promotional tone, which can sink a post whatever its image.

- If the user wants a full diagnosis and linkedin-post-analyzer is installed, suggest it. This quick check does not save anything or require a BarakaSocial account.
- Always show the check as a short table so the user sees what to strengthen: one row per criterion (someone opposite the reader, punchline, one idea, list or promotion, concrete stake or number, who is speaking), the author's best and weakest rates from their writing playbook when available, and the status for this post. Then give the single most useful fix.
- If the post is weak, say so and offer, in one question, to strengthen it with linkedin-post-writer (recommended: this flow stops and that skill takes over), to continue anyway or to stop. Do not continue without the user's choice.
- If the post is ready, continue.

## 1. Does it need an image?

Some posts work better without one. Decide and explain in one line:

- **Useful** when the punchline can be seen: contrast, before/after, absurd scene, a number that falls.
- **Optional** when the punchline is a line of dialogue that only works when read.
- **Harmful** when the image repeats the text or splits attention, for example a meme glued to a screenshot.

If no image is needed, say so and offer, at the `save` step: save the post alone as a draft, an image anyway (loop back to `mechanism`), or stop, rather than ending silently. In `routed`, the caller already asked saving: offer an image anyway or no image, then hand back.

## 2. Mechanism and author playbook

State the post's mechanism in one line: the recognizable situation and its punchline (expectation then disappointment, reversal, realistic absurdity, before/after, escalation…). These are examples, not a closed list. For an existing unpublished BarakaSocial post, check `get_post_images` with `preview: false` before shopping for a new visual. If one is attached, download the original, inspect it against the current text (especially numbers, time spans and what the image implies), and show a small preview of it before the type card. Offer a caption-only edit first when the reactions and layout still work but the facts or emphasis have changed.

Read the author's private visual playbook if available, following [the playbook guide](references/playbook.md). It records what has worked for this author. Treat its entries as hypotheses with evidence, not rules. A missing playbook is normal: work from the post alone.

For a contextual photo, skip panel layout entirely. For a captioned montage, defer to the specialist's layout rules. Otherwise pick the **layout** (how the image is cut into panels) yourself, without asking: count the post's beats (setup, build-up, punchline) and take the matching row of [the panel layouts](references/panels.md). If the playbook has a `## Winning layouts (apply by default)` section, apply its lines by default: they outrank the other entries for ranking, template choice and prompt cutting. State the chosen layout in one line with the beats it uses. Do not ask a layout question unless the user raises it; they can always ask for something else or name another layout.

## 3. Image type, count and proposals

Ask which **type** of image the user wants, unless already given. If the user already named it ("I want an infographic", "find me a meme"), take it and do not ask again.

| Type | What it is | Who handles it |
| --- | --- | --- |
| **Contextual photo** (Photo contextuelle) | A real photograph that shows the setting or subject, without added text | linkedin-image-photo |
| **Meme** | A blank template, ready-made meme, reaction pair or captioned montage | linkedin-image-meme |
| **Infographic** | Comparison, before and after, iceberg: facts from the post with a punchline at the bottom | linkedin-image-infographic |
| **Generated image** | Fake photo, stacked panels, single scene, fake screen, house visual | This skill (below) |
| **Mixed** | One proposal per type, to compare | Each specialist, one proposal each |
| **No image** | The post goes out without one | `save` step: save the post alone, or stop (`routed`: hand back) |

Recommend one type first, with its reason in one line: the post's mechanism (two numbers or a visible-versus-hidden gap suggests an infographic, a concrete setting suggests a contextual photo, a recognizable reaction suggests a meme, an absurd scene suggests a generated image) and the author's playbook lines when available (quote the Confirmed or Dropped line that applies). If the playbook says `Mode: proven only`, recommend only types matching its Confirmed lines and say when a type matches a Dropped line. The user still chooses freely: show every type in the question.

When the type is Meme, also ask the meme sources in the same call, as its own multiple-choice block (marked "if Meme"), not merged into the type options: **ProgrammerHumor** (ready-made memes already captioned for developers, adapted; listed first, recommended), **Imgflip** (blank templates captioned from scratch), **Human faces** (Visages humains: two expressions of the same person) and **Captioned montage** (Montage légendé). The user ticks one or several; there is no separate "both" option, and the count applies to each source ticked. Never pick the sources silently; pass the answer to linkedin-image-meme so it does not ask again.

Then ask how many proposals: 3 by default, or any number the user wants (10, 20…). Ask type, meme source and count in the same call to the native tool, as three separate question blocks (see "Several decisions at once" in [the shared process](references/process.md)), never as combined options, and never again once answered.

### Route to the specialist

**Contextual photo (Photo contextuelle).** A request for a real uncaptioned photograph settles the type. Ask only for a missing count, never for a meme source. Start `../linkedin-image-photo/SKILL.md` in `routed` mode, not the generated fake-photo path. Use real thumbnails, source, permissions and relevance instead of mock-ups, panels and punchlines, including in Mixed. Check the original and its context; never add a caption or imply an illustrative photo documents the event. When invoked directly, the specialist runs its complete workflow including the save question.

**Captioned montage (Montage légendé).** Naming it selects Meme and this source, not Human faces. Keep the requested count and any other sources. Route through Image Meme to `../linkedin-image-meme-caption/SKILL.md` in `routed` mode. Pass the original request, photos, exact wording, layout and choices already made. Use one real photo above a caption on white, or a title above two rows with contrasting photos on the left and text on the right. The photos may show different subjects. Never impose the same-person rule or a generic panel layout. The specialist returns checked previews for Image Meme's table, not a second choice or save question. Keep the chosen render unchanged unless asked; return edits to the specialist for a fresh check. If missing, offer installation or another source, not a generic substitute.

Carry source links, credits and restrictions with every photo through handback. Never upload or attach a private preview or a file with incompatible terms, even in edit mode. After a change, check the new file and ask again before upload and after the uploaded preview. Verify the association on the exact draft with `get_post_images`.

**Human faces (Visages humains).** An explicit request for this meme source settles both Meme and the source. Keep every other named source and the requested count; ask only unanswered decisions in separate blocks. Route through Image Meme to `../linkedin-image-meme-human/SKILL.md` in `routed` mode. If missing, offer installation or a different source, never a generic fallback for faces. Carry the gallery, report, row-to-ID mapping, permissions and history path through every handoff. Show the checked gallery inline with the other tables before buttons, then end the turn. No upload or association for a private preview, denied rights or unverified faces. Carry unknown rights forward for the transfer warning. Recheck after changes; never bypass this in edit mode. Only after explicit save approval, a separate yes after the uploaded preview and verified `get_post_images` readback matching the chosen asset on the exact draft may the attaching caller run the specialist's `human.py record` once. Never record a proposal, choice or pending upload.

For **adapt the current visual**, pass the original and the agreed caption direction to `linkedin-image-meme` in `edit` mode. No source search or proposal count is needed for one agreed edit. With a numeric before/after, use the same measured scope in both panels, put the new number in the last panel, and leave an unmatched step out of the comparison. If the author corrects a shared fact after seeing a preview, supersede the old render and any pending upload based on it. Recalculate from the corrected inputs, rerender and inspect the actual file; if the author also requests a text edit, hand that change to the writing workflow and reread the saved post before staging the corrected image. Show the new uploaded preview and get fresh attachment consent; approval of a visual direction or of an older preview does not authorize the revised file. Show the checked edit before asking to change anything on the post.

For **Contextual photo**, **Meme** or **Infographic**, load the specialist skill and follow it, passing the post, mechanism, beats, recommended layout, tone, count, playbook findings (Winning layouts included) and constraints so it does not ask again. The specialist shows its proposals, offers its exits (including back to this type choice) and produces the image or its prompt. Never jump to one proposal yourself. Look for the sibling path first (../linkedin-image-photo/SKILL.md, ../linkedin-image-meme/SKILL.md or ../linkedin-image-infographic/SKILL.md), which works when the folders are installed together; otherwise use the host's skill catalogue. If the specialist is missing, say so and offer to install it or to pick another type, rather than claiming to have run it. Routing means loading instructions; it does not require a subagent. When the specialist returns a chosen image or prompt, continue here with `verify` and `save` (check, then the save step) unless it already ran the check.

For **Mixed**, run one proposal per chosen type (each through its specialist or below) and show them in the same table, with the same columns.

### Generated image

A direction is the panel layout picked at the `mechanism` step, filled with a content layout (two columns, stacked panels, single scene, fake screen…) from [the layout and style catalogue](references/styles.md) chosen from the post's mechanism, plus a render style (house visual, comic, realistic photo…). The render style is a separate choice:
- If the user names a style, use it.
- If they do not know, recommend the style that best fits the post and their playbook, with 2 alternatives, in the same small table.
- The same prompt can be re-rendered in another style by changing only its style line: offer this as an exit after the prompt ("same prompt, another style").

Propose the requested number of directions, varying layouts and styles when possible, unless the user asked for one. Prefer styles the playbook supports. If the playbook says `Mode: proven only`, propose only directions matching its Confirmed lines, never one matching a Dropped line, and add a direction outside the playbook only when the user asks to test something new. Otherwise keep at least one direction outside the author's habits so they can discover new styles. When a requested direction matches a Dropped line, say so with its evidence before going ahead. For each direction give, in the proposal table:

- the layout and the style;
- the exact text of each panel, the punchline in the last one;
- why it fits this post.

Rank first the directions that follow the Winning layouts when the playbook has them. When a direction departs from them (a single block, the punchline not in the last panel, long text per panel), flag it in one line with the playbook line it departs from. Warn when a draft is too busy (more panels than its layout allows, more than one short sentence per panel), as described in the panel layouts.

Recommend one without promising reach. Then offer the exits (see "After each set of proposals"). The user may also combine proposals. "It makes me laugh" is a valid reason to choose.

## 4. Write the final prompt

For a generated image, write one complete prompt for the chosen direction, already cut into panels: the panel layout skeleton from [the panel layouts](references/panels.md) with the exact text of each panel (keyword in red, punchline in the last panel, larger), then the render style line from the catalogue. Include the exact on-image text in the user's language, the format (vertical 4:5 by default) and what must not appear. Show it in a copyable block.

## 5. Generate or hand over

- If an image generation tool is actually available in this session, generate the image from that prompt and show it.
- Otherwise stop here, say plainly that this agent cannot generate images, and give the prompt so the user can run it in another tool. Never pretend an image was generated.

Do not assume a tool exists from the product name. Do not send the post or prompt to a service the user did not choose.

## 6. Check the result

For a real photo or montage, apply the specialist checks above. For generated images, inspect the result: exact text and accents, clear panel separations and order, punchline in the last panel and readable on mobile, same character across panels only when continuity is intended, nothing cropped or overflowing, no unwanted logo. A generator's interface buttons may hide part of a preview; check the downloaded file when possible. Propose one targeted fix per defect rather than starting over.

## 7. Next step: save the post and its image

Once the image passes the check (or the user chose no image), show it, end the turn, then follow [the shared process](references/process.md) and ask one question. When a BarakaSocial connector is available and authorized, the recommended option is **save the post and its image as a draft in BarakaSocial**: draft without a date; when the caller passed an existing unpublished post ID (draft or scheduled), target that post instead of creating a duplicate. Say which image will be replaced, if any, and preserve the existing text, date and status. Preparing an upload does not authorize attachment or deletion of the old asset; leave it in place until the author confirms the uploaded preview and chooses what to do with the old image. Read back the target's image list after attachment. Other options: another proposal or another image (back to the choice, the proposals or the type), no image after all (save the post alone; `routed`: hand back without an image), stop here (`routed`: hand back with "arrêté par l'auteur"). With no image: save the post alone, an image anyway, stop (`routed`: an image anyway or no image, then hand back). Save only on a yes given after that question; upload the image, show the preview and end the turn; attach it only on a yes given after the preview, as described in the process. Without a connector, hand over the final text and the image file and say nothing was saved.

Then, in mode `full`, ask the next step: **first comment** (linkedin-comment-writer, recommended once the post is saved), another image, or stop. In mode `routed`, hand back to the calling skill instead (image attached or not, draft id, no image, or stopped by the author), always, even after a stop or a refusal: it asks its own next step.

The private visual journal is not offered by default. Write a journal entry only when the user asks for it, as described in [the playbook guide](references/playbook.md): post, readiness, need for an image, image type, chosen style or variant, layout, reason, final prompt.

Do not rewrite the post. Do not save the post or attach media without the user's explicit agreement; never schedule or publish on LinkedIn or BarakaSocial.

Keep candidate downloads, contact sheets, render scripts, previews and browser exports in a task-specific scratch directory or track their exact paths across the specialists. If the author cancels and asks for cleanup, close the routed flow, cancel any still-pending upload for that run, then remove only its disposable local artifacts and verify they are gone. Retain the attached remote visual, the post and its schedule, and unrelated caches or reusable tooling. A request to continue the search resumes the current step; it does not authorize an attachment.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit, without blocking the task.
