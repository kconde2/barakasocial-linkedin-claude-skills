---
name: linkedin-image-meme-human
description: Find and compare two reactions of the same person for a LinkedIn meme. Use directly for human faces or through Image Meme. Inspect originals and permissions before preparing square local captioned comparisons. No publishing.
metadata:
  version: "0.1.0-preview.42"
  author: BarakaSocial
---

# Human faces (Visages humains)

Follow [Image reuse](references/process.md#image-reuse) in direct, routed and edit modes. Preserve source, credits, restrictions and reuse status per file through handoff. No proof for supplied images or compatible licences. Exclude prohibited or incompatible use and offer an alternative. Unknown rights allow normal rendering and selection without proof, not a clearance claim. Never transfer a private preview. Before transfer show the exact visual with the shared bold warning for unknown rights. Offer continue despite uncertainty, change or cancel in the usual transfer question, not another rights check. After transfer require separate confirmation on the MCP preview and verify the exact draft with `get_post_images`.

This is a search specialist of linkedin-image-meme. Respond in the user's language. A direct request selects this source, not a winner or permission to upload.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. Never block the requested work or replace files without the user's approval.

## Workflow lock (do this first, every time)

Before starting, apply [Decisions in this conversation and Empty draft and exact file](references/process.md). Preserve the author’s selection across handoffs. A direct upload instruction answering the displayed question counts once for that unchanged file only. Never reuse it for attachment. Exception to the historical transfer instructions below: follow the shared `attach_approved_images` section only for a policy-approved explicit add to an empty draft. Verify readback instead of asking for a second yes on direct success.

Read `scripts/flow.json` and the generated map `references/flow-map.md`. From this skill run `python3 scripts/flow.py start direct` or `start routed` when Image Meme calls. Continue the same flow on follow-ups. Record every actual message with `flow.py author "<message>"`, including the request and previous choices in each active flow. Run `flow.py done <step>` in order, show the printed trail at the top of each reply and quote actual decisions with `--answer "<their words>"`. Only skip optional steps with `flow.py skip <step> --reason "..."` and explain why. Use `flow.py back <step> --answer "<their words>"` for declared loops. Without a shell say so, mirror the lock manually and never claim renders or checks you cannot perform.

## Find and compare

1. **Inputs.** Reuse the post, constraints, source restrictions, beats, captions, count per source, approved layout, playbook and exclusions. Ask only for missing material; read account data only when authorized. Direct count defaults to three unless specified. Name the mechanism and two contrasting emotions in order. With [the panel guide](references/panels.md), turn the author's real setup and reversal into two short complementary captions, not an invented anecdote. Put the punchline last.
2. **Search, inspect, rights.** Follow [the reaction-pair recipe](references/reaction-pairs.md) in full. Use native web tools and authorized albums only. Inspect the originals for the same person in two distinct reactions. Exclude anything refused, already used in the same campaign or series or in the last 30 days when available. Never show more than one very common classic per table. Never assume a licence. Check subject consent separately from reuse rights. Render unknown rights normally. Reserve `--preview` for explicitly private comparisons.
3. **Gallery and check.** Run the local renderer as documented in the recipe. Check every square JPG full size and at phone size against its source and exact captions. Remove failures and rerender before display. Explain shortfalls. If empty, offer another search, authorized material or stop, not an unsafe substitute.
4. **Routed handback.** Return the checked inline gallery, stable row-to-ID mapping, report path, status, available evidence, restrictions and history path to Image Meme, including any shortfall. The router displays the table and asks. Do not select, upload, save or record here. The final caller must carry the restrictions and do the readback below.
5. **Direct show.** Show the gallery inline in the final message after the last tool call, before any buttons. In Hermes put `::preview{file="/absolute/path/index.html"}` alone on a line. One row per option: expandable thumbnail, layout, both exact captions, punchline panel, source, permission status and reason. For Why, quote the post's sentence that carries the punchline. Supplement missing columns in chat. Recommend one eligible pair first with a reason. Only if inline images are impossible provide the same local HTML for viewing; wait until visible. End the turn with numbered choices and “Regardez, puis dites go ou donnez votre choix”.
6. **Choice and verification.** A direct number or clear choice counts. A bare “go” opens the card on the next turn, never selects. Use `clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question and numbered options repeated in the final message. Without a native tool ask in chat. Silence, defaults and async returns are not answers. Offer pick, more, own idea, revised captions, change source or type, stop. For a switch stop with a reason and load `../linkedin-image-meme/SKILL.md` or `../linkedin-image-finder/SKILL.md`, offering installation if missing. Never repeat rejected pairs. Rebuild and show again after any change. Never advance a private preview to saving: stop or, on a new request for normal use, recheck the original and make a new normal render. Recheck the selected JPG, rights and attribution. Show the final image and end the turn.

## Next step

Follow [the shared process](references/process.md). Never schedule or publish. Only with a fresh yes to saving after the final image, save an undated BarakaSocial draft or reuse the authorized draft, prepare the upload and show its preview. End the turn. Only with a separate explicit yes after that preview associate the exact image; require the author's add/replace decision and old-image handling when media exists. Cancel superseded uploads. On refusal skip with the quoted answer. Without an authorized connector skip save and attach with the reason and deliver locally. Do not associate if consent, the file or the target is uncertain.

**Readback:** only after confirmed association, read `get_post_images` for the exact post and verify the actual chosen asset before `human.py record` as documented in the recipe. Otherwise leave history untouched. Report what was verified. The optional visual journal is separate and only on request.

Offer only declared `next` choices with `flow.py offer <ids>`: 2 to 4 relevant numbered steps, recommended first (first comment for a saved draft, another pair, new search or another image type), stop here last. End with the same invitation. On the user's choice run `flow.py done next --choice <id or number> --answer "<their words>"`. Never start another step without their choice.
