---
name: linkedin-image-photo
description: >-
  Find a real contextual photo for a LinkedIn post without captions. Compare photos of a place, object, person, document or atmosphere from native search or user-authorized files. Check provenance, usage rights and confidentiality before showing an inline gallery. Use directly or from linkedin-image-finder.
metadata:
  version: "0.1.0-preview.42"
  author: BarakaSocial
---

# Choose a real photo for a post

Follow [Image reuse](references/process.md#image-reuse) in direct, routed and edit modes. Preserve source, credits, restrictions and reuse status per file through handoff. No proof for supplied images or compatible licences. Exclude prohibited or incompatible use and offer an alternative. Unknown rights allow normal rendering and selection without proof, not a clearance claim. Never transfer a private preview. Before transfer show the exact visual with the shared bold warning for unknown rights. Offer continue despite uncertainty, change or cancel in the usual transfer question, not another rights check. After transfer require separate confirmation on the MCP preview and verify the exact draft with `get_post_images`.

Respond in the user's language. Keep the post intact. No generated images, staged reconstructions presented as evidence, memes, panels, added captions or text overlays. Never publish or schedule, or attach anything to LinkedIn. Only a BarakaSocial draft can receive a photo here.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. Never block the requested work or replace files without the user's approval.

## Workflow lock (do this first, every time)

Before starting, apply [Decisions in this conversation and Empty draft and exact file](references/process.md). Preserve the author’s selection across handoffs. A direct upload instruction answering the displayed question counts once for that unchanged file only. Never reuse it for attachment. Exception to the historical transfer instructions below: follow the shared `attach_approved_images` section only for a policy-approved explicit add to an empty draft. Verify readback instead of asking for a second yes on direct success.

See `references/flow-map.md` for the next step and allowed loops.

Run `python3 <skill-dir>/scripts/flow.py start <mode>` without `--id`: `direct` for standalone use, `routed` for Image Finder. Continue the same flow on follow-ups. Follow [the shared process](references/process.md), [the generated map](references/flow-map.md) and `scripts/flow.json`. Follow [updates](references/updates.md) at invocation when possible without blocking the task.

- Record the request and every new author message with `flow.py author "<message>"`. On handoff replay the request and routing choice in this flow before the first step; record new answers in both flows. Never record private file contents or credentials as answers.
- Start each reply with the step line and full trail printed by the script. Run `flow.py done <step>` once per completed step; for author steps quote their actual words with `--answer "<their words>"`. Use `flow.py skip <step> --reason "..."` only under the conditions below and state why. If the script cannot run, say so and keep the same trail, order, choices and consent gates manually.
- Use the available native question tool: `clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question and numbered options repeated in the final message. Without a tool use one short numbered question. Recommend first with one reason. Silence, a default, a tool returning or a bare “go” never selects a photo or authorizes a write.

## 1. Inputs and search

`inputs`: reuse the post, draft ID, intended use, tone, constraints, count, source choices and playbook findings already supplied. No second readiness or type check. Ask for the post if missing or read the specific post through an authorized connector. Identify a concrete detail that the photo should make visible. Ask only unresolved decisions in one call with separate blocks for source (author's photos, public search or both) and count (suggest three). Respect a single supplied photo; do not broaden the search without permission.

`search`: prefer an original from the author. Inspect only supplied files or the exact album or folder explicitly authorized for this task. Never browse a personal library by default. For public sources use the client's native image or web search with short public terms, then open the original source page. Never send private photos, names, confidential details or draft text to a search or reverse-image service. If search is unavailable ask for a file or source link, not an invented result.

For each candidate, name the sentence it supports and the visible detail that adds context. A worn key returned on the last day of a lease says more than a generic handshake. A place can establish scale, an object show wear, a person demonstrate a gesture, a document show a change and atmosphere convey the quiet of an empty platform. If the photo could accompany any post in the industry, reject it. Vary viewpoints, remove duplicates and previous rejects, and return fewer than requested rather than pad the gallery.

## 2. Rights, truth and confidentiality

`rights`: inspect the actual original, not just a thumbnail or search snippet. Keep a record per stable candidate ID:

- Exact file or asset ID, original source page, photographer or rights holder, verified subject, date and location where relevant. For private files use a safe label and the author's account of provenance. Never infer identity from resemblance or imply an unrelated person is the author, client, speaker, offender or endorser. Distinguish an illustrative scene from the actual event. If the post and photo together would mislead without an explanatory caption, reject it.
- Record available terms for the intended use without requiring proof: licence name, terms URL and date checked, or explicit permission from the rights holder identifying this file and scope. Check social and promotional use, changes, attribution and any required releases for identifiable people or private settings. Access, a download button, a credit or a file supplied by the user is not proof of reuse rights. Preserve original marks and provide the exact credit separately. If required public attribution cannot be met with the approved post, do not use the photo. Never change the text silently.
- Inspect faces, minors, badges, addresses, plates, screens, signatures, reflections, client documents and EXIF/GPS metadata. Do not expose confidential material even in a thumbnail. Ask for a cleared copy if needed. Keep private assets local and out of shared links. Do not send them to external tools without authorization.

Denied or incompatible rights, unverifiable origin, misleading context, unresolved privacy or inability to inspect: exclude the file from display, selection, upload and attachment. Offer an alternative and explain the issue without disclosing sensitive details. A user's selection cannot clear these checks.

## 3. Gallery before choice

`gallery`: show a compact inline gallery in the final chat message after the last tool call. One real thumbnail per row, even for one option. Use **Number | Thumbnail | Detail and link to the post | Actual or illustrative | Source and credit | Usage status and available terms**. Keep the row-to-file mapping through handoff. No montage, mock-up or bare links. In Hermes desktop use a local table with the display directive `::preview{file="/absolute/path/gallery.html"}` on its own line. Only if the client cannot show images inline, offer the same local HTML table in a browser with permission. Never ask for a blind choice. If nothing qualifies, report the shortfall and offer only exits, not imaginary photos.

List numbered choices, then end the turn with “Regardez, puis dites go ou donnez votre choix” in the author's language. `choice`: on the next turn “go” opens the card with those same options. Accept a direct number or clear name without asking again. Offer another search, their own photo, another image type, no photo or stop. For a retry, use `flow.py back search --answer "<their words>"` before completing the current step. Repeat rights checks and display. For no photo, a type change or stop, record the choice and skip `verify` with the reason. In direct mode stop on explicit cancellation with `flow.py stop --reason "..."`; in routed mode always hand back.

`verify`: re-open the selected file, match its ID to the row, recheck permissions, credit, confidentiality, context and mobile framing. Show the final photo and credit outside the image. If anything changes, invalidate the old choice and approvals, ask for a new search or no photo and never stage the stale file.

## 4. Routed return or direct draft

**Routed:** run `flow.py done handback` even for no result, refusal, stop or another type. Return the choice quote, exact checked file, row mapping, source, reuse status, credit, restrictions and draft ID or the reason no photo was selected. No save, upload, attachment or next-step card here. Image Finder owns the following decisions and must retain the same restrictions and two separate consents. Flag unknown reuse rights for the caller, not as clearance.

**Direct:** without an eligible selection or authorized connector, skip `save` and `attach` with reasons, deliver only any eligible photo and credit and say nothing was saved. For a refusal quote the answer when skipping. Otherwise:

1. `save`: check the exact target with `get_post` and `get_post_images` when it exists. Published posts are read-only. Name the draft and existing media. Ask specifically whether to upload this file to that draft or, if needed, create an undated draft with the unchanged post and upload the file. End the turn. Only on fresh explicit consent use `save_post` if needed, verify the draft by ID and stage the file with `prepare_post_image` or `request_post_image_upload` followed by the transfer and `get_post_image_upload`. Do not duplicate a draft. Verify the pending ID and target. Show the uploaded preview, ask whether to attach it and end the turn. Upload is not attachment.
2. `attach`: require a separate explicit yes after the uploaded preview. Recheck target and media. Use `confirm_post_image` only for that pending ID, `add` for an empty draft. With existing media require an explicit add or replace choice and agreement on the old media's disposition. Never delete by default. On refusal or change cancel only this run's pending upload with `cancel_post_image`. A changed file or target requires fresh preview and both approvals again. Read back `get_post_images` and `get_post` for the exact draft; verify the selected asset, unchanged text and status before claiming success. Report the draft ID and distinguish saved, pending, attached and unverified outcomes. Never retry a write blindly.

`next`: run `flow.py offer <ids>` with 2 to 4 relevant choices from `scripts/flow.json`: `comment` only for a saved draft, `other` for another photo, `type` for Image Finder, `stop` last. Show the numbered options recommended first and end with the same invitation. On “go” open the card next turn. Record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. Let the script loop or follow the selected handoff only. Look first for `../linkedin-image-finder/SKILL.md` or `../linkedin-comment-writer/SKILL.md`, then the host catalogue. If missing, offer installation. Pass the post, draft ID and choices already made.
