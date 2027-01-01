---
name: linkedin-image-meme-caption
description: Create a captioned montage (Montage légendé) for a LinkedIn post from real photos. Choose a large payoff below one photo, a titled two-row contrast or a scene with one speech bubble. Standalone or search specialist of linkedin-image-meme.
metadata:
  version: "0.1.0-preview.42"
  author: BarakaSocial
---

# Captioned montage

Follow [Image reuse](references/process.md#image-reuse) in direct, routed and edit modes. Preserve source, credits, restrictions and reuse status per file through handoff. No proof for supplied images or compatible licences. Exclude prohibited or incompatible use and offer an alternative. Unknown rights allow normal rendering and selection without proof, not a clearance claim. Never transfer a private preview. Before transfer show the exact visual with the shared bold warning for unknown rights. Offer continue despite uncertainty, change or cancel in the usual transfer question, not another rights check. After transfer require separate confirmation on the MCP preview and verify the exact draft with `get_post_images`.

Work in the author's language. Follow [shared updates](references/updates.md) at invocation when available, without blocking the task or replacing files without permission. Follow [the shared process](references/process.md). Never schedule or publish. No LinkedIn attachment.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. Never block the requested work or replace files without the user's approval.

## Workflow lock

Before starting, apply [Decisions in this conversation and Empty draft and exact file](references/process.md). Preserve the author’s selection across handoffs. A direct upload instruction answering the displayed question counts once for that unchanged file only. Never reuse it for attachment. Exception to the historical transfer instructions below: follow the shared `attach_approved_images` section only for a policy-approved explicit add to an empty draft. Verify readback instead of asking for a second yes on direct success.

Use `scripts/flow.json` and the shared engine, not a new conversation plan. See `references/flow-map.md` for the map. From this skill's directory:

1. `python3 scripts/flow.py start direct` for a new direct request or `python3 scripts/flow.py start routed` when linkedin-image-meme delegates. Resume the active run on follow-ups. No custom id.
2. Record every actual message including the request and supplied author decisions with `flow.py author "<message>"`. Never use the caller's summary as consent. Mark each completed step with `flow.py done <step>` and quote author steps with `--answer "<their words>"`. Show the printed step line with the full trail at the top of each reply. Skip only optional steps with `flow.py skip <step> --reason "..."`, quoting a refusal with `--answer`. Explain skips. Without shell access disclose it and track the same order, trail and gates manually.
3. For requested changes use `flow.py back <step> --answer "<their words>"` only for declared loops. Return to search for new material or clearance, gallery for text or placement changes. Recheck and show again. Never carry consent to an edit. On stop use `flow.py stop --reason "..."`; tell a caller if stopped.
4. Use the native question tool: `clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when available, otherwise `request_user_input_async` repeating the numbered question in the final message. Without a tool ask one numbered chat question. Group independent decisions as separate blocks in one call. Wait for actual answers. Silence, defaults and tool completion never count.

## Inputs, search, inspect, rights

Reuse post, constraints, exact wording, layout, photos, beats, count (default three per source), exclusions and draft id. Ask for missing post text, never retrieve without authorization. Use the available private visual playbook. Identify the post's sentence that carries the punchline. Choose the simplest layout that preserves it unless already chosen:

- `single`: one real photo above a white caption block. A short setup, then a larger payoff. Let the photo supply the context.
- `rows`: centered black title on white above two rows with black dividers. Photo left, caption right on white. Parallel setup and reversal, punchline in row two. Contrasting objects or different characters are welcome. No same-person requirement.
- `speech`: square with a bold centered black title on a white top band and a large realistic scene below. One white speech bubble outlined in black, one short line of dialogue as payoff. Position the tail toward the intended speaker without covering faces, hands, action or credits. Use staged fictional dialogue with an unidentifiable character or an object. Never invent a quote for a real person or imply endorsement. For an identifiable speaker require verified exact words, context and explicit permission for this depiction, otherwise change the scene or layout. Never include personal data.

Use real user photos or native web tools and authorized albums. Search with generic visual terms, not private post text. Open original source pages and inspect the actual files and terms. No generated substitutes, result thumbnails as evidence, watermark removal or private uploads to third-party services. Exclude rejected images, duplicates and anything already used in the same campaign or series, checking the last 30 days when authorized history is available. No more than one very common classic per table.

For **each** photo manually check provenance, rights to adapt and reuse for this exact context, attribution, privacy and subject consent. A download, public URL or user submission alone is not clearance. Reject denials, sensitive details, missing privacy checks and misleading portrayals even in preview. Preserve credits; exclude assets when conditions cannot be met. Keep evidence references private and non-identifying. Set `rights` per photo: `supplied` for user material, `licensed` for compatible terms or `unknown` when unresolved. Only `cleared` requires documented `evidence`. The CLI checks declarations, not the truth of a licence or quote.

## Gallery and check

In a private working directory outside the skill, prepare a UTF-8 JSON array in recommendation order. One example of the shape, not evidence:

```json
[
  {"layout":"speech", "title":"Encore une réunion ?", "speech":"On en parle demain ?",
   "bubble":[70,300,600,240], "tail":[740,670], "attribution_checked":true,
   "photos":[{"file":"scene.jpg", "source":"original source reference", "privacy_checked":true,
              "rights":"cleared", "evidence":"reviewed permission reference"}],
   "why":"The calendar answers its own question."}
]
```

Replace placeholders only after review. `single` and `rows` use `setup` and `payoff` instead of speech fields; omit `title` for single. Supply two photo records in reading order for rows. Use local files relative to the manifest. Set `attribution_checked` only after the dialogue check. `bubble` is [left, top, width, height] and `tail` is [tip x, tip y] in final 1200×1200 pixels from top left. The scene starts at y=200. Adjust manually after inspecting the center crop. Keep the tip outside the bubble and inside the photo.

Run `python3 scripts/caption.py /private/path/items.json /private/path/new-gallery` (Python 3.9+, Pillow 9.1+, optional `--font /path/bold.ttf`). Use `--preview` only for an explicitly private batch; every PNG in it is marked private. Never remove the mark. On overflow shorten text with the author's approval or enlarge the bubble, never truncate. Without rendering or inspection capability report the limit, offer placement notes and stop before selection. Inspect every PNG at full size and phone size for exact wording, accents, glyphs, contrast, clipping, framing, tail direction, credits and payoff order. Fix before showing. Explain any shortfall rather than padding.

**Routed:** `handback` returns the checked PNGs, gallery, row mapping, exact text, reason, sources, status and restrictions. The router displays the table and asks for the choice, not this skill. No remote writes. Require it to preserve all restrictions, return edits here and enforce the same separate consent gates.

## Show, choice, verify (direct)

Show the inline gallery in the final message after all tools **before any choice**. One row per option: number, thumbnail, layout, exact title and panel text, payoff, rights status and one-line reason. Recommended eligible option first. Translate headings for the author. In Hermes desktop use the actual absolute path on its own line:

::preview{file="/absolute/path/gallery.html"}

Only when inline display is impossible offer the local HTML in a browser with permission. Never ask for a blind choice. End the turn: "Look first, then say go or give your choice." On go open the native card next turn. Accept a direct number without asking again. Offer eligible numbers, more, own idea, another source (linkedin-image-meme), another type (linkedin-image-finder) or stop. For private previews only offer replacement or stop. Recheck the chosen file and permissions, show the unchanged final PNG and end the turn.

## Save, attach, readback (direct only)

With an authorized BarakaSocial connector and a checked normal render, ask to save the exact post and upload that image as a draft in BarakaSocial. Require a fresh yes after this question. Reuse an existing verified draft or create an undated draft and verify its id. Discover current connector schemas. Request upload, transfer only the approved file, check `get_post_image_upload`, show the uploaded preview and end the turn asking for separate attachment consent. Only a new explicit yes after this preview permits `confirm_post_image` on that draft. Add to an empty draft; replace only by explicit choice. On refusal do not attach. Verify `get_post_images` matches the exact draft and asset before reporting success. Report failures or pending status honestly, no blind retries. Without a connector skip save and attach, deliver eligible normal renders and text in a code block and say nothing was saved. For readback without attachment report that none was made.

## Next step

Use `flow.py offer <ids>` for 2 to 4 relevant declared choices: `comment` only once saved (linkedin-comment-writer), `other` for another eligible montage, `search` for new proposals, `type` for linkedin-image-finder and always `stop` last. Show numbered choices, recommendation first with reason. End with "Regardez, puis dites go ou donnez votre choix" in the author's language. Go opens exactly those choices next turn, never selects. Record `flow.py done next --choice <id or number> --answer "<their words>"` before acting. For handoffs check `../<skill>/SKILL.md` first, then the host catalogue; offer installation if missing. Pass prior decisions and restrictions.
