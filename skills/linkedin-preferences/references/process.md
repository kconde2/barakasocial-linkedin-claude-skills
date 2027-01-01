# The BarakaSocial process

Shared by every `linkedin-*` skill (identical copy in each). It tells each skill where it sits in the author's publishing process and what can come next. The user stays in charge: the process proposes, the user picks.

## Map

```text
Onboarding (step 0: profile by sections, resumable, any time)
   │
   v
Topic ──> Angle (optional) ──> Write ──> Verdict ──> Save to BarakaSocial ──> Image (attached to the draft) ──> First comment ──> Published by the author ──> Review
                     ^          │ weak                                                                      │
                     └──────────┘                                                                           │
                     ^                                                                                      │
                     └───────────── playbooks updated by the review (writing and visual) ───────────────────┘

Angle = linkedin-angle-finder, between Topic and Write (direct, or routed by linkedin-post-writer for guided exploration without a chosen angle):
   material already there (news, notes, story, draft, topic) ──> 5 to 6 distinct angles (each opens its own discussion) ──> the author picks one

Write = linkedin-post-writer, which routes by post type:
   sales or opportunity ──> linkedin-post-writer-sales (5 beats: human story, why, transformation, proof, offer)
   from an image the author has ──> linkedin-post-writer-from-image (the text tells what the image does not show)
   any other post ──> linkedin-post-writer

Compare top = linkedin-post-compare-top, optional at Verdict (direct, or routed by another skill):
   a draft ──> 3 to 5 of the author's best published posts of the same family + confirmed playbook ingredients ──> one-sentence verdict and one priority fix

Comment = linkedin-comment-writer, optional after Write or Save:
   first, routed, second or manage ──> linkedin-comment-writer-own
   reply to someone under either post ──> linkedin-comment-writer-reply
   top-level contribution on a supplied third-party post ──> linkedin-comment-writer-external

Image = linkedin-image-finder, which routes by image type:
   meme ──> linkedin-image-meme, which routes by source (multiple choice, count per source):
               ProgrammerHumor ──> linkedin-image-meme-programmerhumor (ready-made developer memes)
               Human faces ──> linkedin-image-meme-human (two reactions, verified permissions)
               Imgflip ──> linkedin-image-meme-imgflip (blank templates)
               Captioned montage ──> linkedin-image-meme-caption (one photo over a caption on white, two contrasting rows under a title, or a scene with a speech bubble)
   contextual photo ──> linkedin-image-photo (real photo, no added text)
   infographic ──> linkedin-image-infographic
   generated image ──> stays in linkedin-image-finder

Profile (separate track, any time)

Preferences = linkedin-preferences (any time, direct or routed from a writing skill's "remember" next step):
   a stated preference or a form correction ──> the exact rule, its scope and an example ──> the author validates, refuses or refines ──> written to the profile
```

| Stage | Skills | Result |
| --- | --- | --- |
| Onboarding (step 0) | linkedin-onboarding | Profile sections filled and validated by the author (who I am, target, proof, offer, references), resumable |
| Topic | linkedin-topic-finder | A subject and intent; angle if useful |
| Angle | linkedin-angle-finder (direct, or routed from linkedin-post-writer before the story) | A chosen angle with its brief: material with provenance, target emotion, open question, reader action, author position, gaps |
| Write | linkedin-post-writer (entry point and router), then linkedin-post-writer-sales for sales and opportunity posts or linkedin-post-writer-from-image for a post built on an image the author has (Post Writer writes the opening itself); linkedin-takeaway-line (optional, routed) | A finished post |
| Verdict | linkedin-post-analyzer (official score), or the quick verdict of linkedin-post-writer or step 0 of linkedin-image-finder; linkedin-post-compare-top (optional: the draft against the author's best posts of the same family) | Ready, or one targeted fix |
| Image | linkedin-image-finder, then linkedin-image-meme (which runs linkedin-image-meme-programmerhumor, linkedin-image-meme-imgflip, linkedin-image-meme-human and linkedin-image-meme-caption), linkedin-image-photo, linkedin-image-infographic or a generated image | A checked image, or a reasoned "no image" |
| Save to BarakaSocial | Any skill, through the BarakaSocial connector (see below) | A draft with its image, no date |
| Comment (optional) | linkedin-comment-writer, linkedin-comment-writer-own, linkedin-comment-writer-reply, linkedin-comment-writer-external | One contribution or a managed action. Only the own specialist can write a personal comment with separate consent. |
| Publication | The author, outside these skills | A published post |
| Review | linkedin-performance-review | Approved playbook updates that feed Write and Image |
| Profile | linkedin-profile-optimizer | Headline, About, banner to apply by hand |
| Preferences | linkedin-preferences | The author's validated rules of form in the profile, applied by every writing skill |

A post already written enters at Verdict (linkedin-post-writer's "finished post supplied" entry, or linkedin-post-analyzer).

## Next steps per skill

| Skill | Usually comes from | Possible next steps (recommended first, adapt to the result) |
| --- | --- | --- |
| linkedin-onboarding | First use, or a skill that found a needed profile section missing (just in time) | Just in time: no question, resume the calling skill's task where it stopped. Full mode: another missing section (the one the author's objective needs first); find a topic (linkedin-topic-finder); write a post (linkedin-post-writer); stop |
| linkedin-topic-finder | Nothing, a theme, notes, a review | Write the chosen topic (linkedin-post-writer; an opportunities topic goes to linkedin-post-writer-sales); find other angles on the chosen topic's material (linkedin-angle-finder); more topics; stop |
| linkedin-angle-finder | Material the author already has (news, notes, a story, a draft, a chosen topic), linkedin-post-writer (routed, before the story), linkedin-topic-finder | Routed: hand the chosen angle and its brief back to linkedin-post-writer, which continues at the story and form. Direct: write this angle (linkedin-post-writer, passing the brief; a sales or opportunity angle goes to linkedin-post-writer-sales); choose another angle; find other topics (linkedin-topic-finder); stop |
| linkedin-post-writer | A topic, notes, an image, a weak post, a verdict, a chosen angle (linkedin-angle-finder) | Default: discover subject and intent, then compose one draft when requested. Guided only: angle first (linkedin-angle-finder, routed), then story and form. Sales or opportunity post: route to linkedin-post-writer-sales, which asks the next step. Post from an image: route to linkedin-post-writer-from-image, which asks the next step. Before saving: takeaway line (linkedin-takeaway-line, routed) when flagged, official analysis (linkedin-post-analyzer, routed). Then always: save as draft, then image or stop (linkedin-image-finder, routed, with the draft id), then first comment (linkedin-comment-writer). Post weak: targeted fix or full rework, then verdict. Verdict on a finished post: also compare it with the author's best posts of the same family (linkedin-post-compare-top) |
| linkedin-post-writer-sales | linkedin-post-writer (routed), an opportunities topic, a direct request | Save as draft, then image or stop (linkedin-image-finder, routed, with the draft id), then: official analysis (linkedin-post-analyzer); first comment (linkedin-comment-writer); next sales post of the series (one at a time, another human story and proof); stop |
| linkedin-post-writer-from-image | linkedin-post-writer (routed), a direct request with an image | Verify the image and discover intent before using the common writer. Before saving: official analysis (linkedin-post-analyzer, routed); takeaway line (linkedin-takeaway-line, routed) when the ending lacks one; image edit (linkedin-image-meme, edit mode). Then save the post as draft with its image, attach after the preview, then first comment (linkedin-comment-writer); stop |
| linkedin-hook-generator | A finished post | Being redesigned: not called by Post Writer. Graft the chosen hook or rewrite the post from it (linkedin-post-writer); stop |
| linkedin-takeaway-line | A finished post (routed from a writer, or direct) | Routed: hand the chosen line back to the caller. Direct: save as draft, then image or stop (the line may go on the image), then official analysis or first comment |
| linkedin-post-analyzer | A finished post or draft (routed from a writer, or direct) | Routed: hand the diagnostic back to the caller. Direct: ready: save as draft, then image or stop (linkedin-image-finder, routed, with the draft id), then first comment (linkedin-comment-writer); to strengthen: targeted fix or rework (linkedin-post-writer), takeaway line (linkedin-takeaway-line), compare with the author's best posts of the same family (linkedin-post-compare-top) |
| linkedin-post-compare-top | A draft (BarakaSocial postId or pasted text), the verdict of linkedin-post-writer, linkedin-post-analyzer | Routed: hand the tables, the verdict and the priority fix back to the caller. Direct: apply the fix (linkedin-post-writer, fix or refine mode, with the post, the chosen fix and the postId; the post is updated only after a fresh yes); give the missing fact (the fix is rebuilt with it); official analysis (linkedin-post-analyzer, routed); stop |
| linkedin-image-finder | A ready post (routed from a writer with the draft id, or direct) | Routed: attach to the caller's draft after the author's yes, then hand back. Direct: image checked: save post and image as draft (recommended); other image; stop. No image: save the post as draft, an image anyway, or stop. Once saved: first comment (linkedin-comment-writer). Weak post: back to linkedin-post-writer |
| linkedin-image-meme | linkedin-image-finder, linkedin-post-writer-from-image (edit mode) or a direct request | Runs the source specialists ticked by the user, then edits the chosen meme; edit mode only retouches a given image and hands it back. Routed: return the image to linkedin-image-finder. Direct: save post and image as draft (recommended); another image type (linkedin-image-finder); stop |
| linkedin-image-photo | linkedin-image-finder (routed) or a direct request | Routed: return the chosen uncaptioned photograph, provenance and restrictions or the author's exit to linkedin-image-finder. Direct: save post and photo as a draft with explicit consent; first comment (linkedin-comment-writer) once saved; another photo; another image type (linkedin-image-finder); stop |
| linkedin-image-meme-caption | linkedin-image-meme (routed) or a direct request | Routed: return checked montages, sources and restrictions to linkedin-image-meme for the combined choice. Direct: save post and montage as a draft with explicit consent; first comment (linkedin-comment-writer) once saved; another montage; new search; another image type (linkedin-image-finder); stop |
| linkedin-image-infographic | linkedin-image-finder or a direct request | Same as linkedin-image-meme |
| linkedin-image-meme-programmerhumor | linkedin-image-meme (routed), a direct request | Routed: return the proposal table to linkedin-image-meme, which asks the choice and edits the meme. Direct: same as linkedin-image-meme |
| linkedin-image-meme-human | linkedin-image-meme (routed), a direct request | Routed: return the gallery, report and rights restrictions to linkedin-image-meme. Direct: first comment (linkedin-comment-writer) after saving, another pair, new search, another image type (linkedin-image-finder), stop. Apply Image reuse before transfer. Record local usage only after verified association. |
| linkedin-image-meme-imgflip | linkedin-image-meme (routed), a direct request | Same as linkedin-image-meme-programmerhumor |
| linkedin-comment-writer | Writers, Image Finder or direct | Route to linkedin-comment-writer-own, linkedin-comment-writer-reply or linkedin-comment-writer-external with the target, original caller and decisions, never consent. |
| linkedin-comment-writer-own | linkedin-comment-writer or direct | First comment: copy or save before publication with fresh agreement. Routed: always return to the original caller. Additional or pending: copy, stop or one verified managed action after separate preview approval. |
| linkedin-comment-writer-reply | linkedin-comment-writer or direct | Real incoming comment under either post. Revise until liked, copy only and stop. |
| linkedin-comment-writer-external | linkedin-comment-writer or direct | Supplied third-party post text only. Revise until liked, copy only and stop. |
| linkedin-performance-review | Published posts with stats of 7 days or more | Find the next topic with the updated playbooks (linkedin-topic-finder); write a post (linkedin-post-writer); rework a weak post as a new draft; stop |
| linkedin-profile-optimizer | A profile, a goal | Write a post that supports the new positioning (linkedin-topic-finder or linkedin-post-writer); stop |
| linkedin-preferences | A direct request, or the "remember" next step of linkedin-post-writer, linkedin-post-writer-sales, linkedin-post-writer-from-image, linkedin-hook-generator, linkedin-takeaway-line, linkedin-post-analyzer, linkedin-post-compare-top or linkedin-profile-optimizer | Routed: hand back what was written, refused or left. Direct: apply the new rules to the current post (linkedin-post-writer, refine); another preference; stop |

Offer only the steps that make sense for this result: do not offer an image for a post judged weak, nor a takeaway line the verdict found useless.

## Remember a preference

The author's validated `preferences` (profile schema, "Author preferences") apply in every skill that writes or corrects a text, within their scope, like `voice` and `avoid`.

1. **Spot a signal** during the run: the author states a durable preference ("je préfère", "toujours", "jamais", "arrête de") or corrects the form of a text this skill produced (punctuation, wording, layout, tone) in a way that can hold for other posts. A correction of a fact or of this post's content is not a preference. Apply the correction to the current text as asked.
2. **Never write it yourself.** When a signal occurred, add the next step "Retenir une préférence (Préférences)" (`remember` in `flow.json`) to the next steps of this run, after the recommended one. It loads linkedin-preferences in its routed mode with the spotted preference, its example and this skill's name, and hands back here.
3. Offer it once per preference and conversation; a refusal stands. No signal: do not offer it.

## Missing profile section (just in time)

The shared profile (`references/profile-schema.md` where the skill ships it) is filled by sections: who I am, target, proof, offer, references. Each objective needs some of them (discovery: who I am; trust: + target; expertise: + proof; opportunities: + offer). The full onboarding is possible at any time but is never a prerequisite: sections get filled as the work needs them.

When the current work needs a section that is missing or partial:

1. Say so in one line and explain what it would change in this result. Offer two choices in one question: fill that section now, here (recommended), or continue without it.
2. Fill now: stay in this chat and in this task. Load linkedin-onboarding (sibling path `../linkedin-onboarding/SKILL.md` first) in its just-in-time mode for that section only: 3 questions at most, pre-filled when possible and marked inferred with their source, the author validates, then the section is written to the profile with the author's explicit agreement. Without file access, keep the answers in the conversation.
3. Then resume the interrupted task exactly where it stopped, with the new information, without asking again what was already decided (topic, post, choices). Do not end the run on the onboarding.
4. Continue without: go on with the task and say in one line what will be weaker (for example "no verified proof: the post will avoid figures").
5. Never block the work, never run the whole onboarding unasked, never fill the gap with invented facts. Offer it once per conversation and section; a refusal stands. If linkedin-onboarding is not installed, ask the same 3 questions directly, following the schema.

## End of every run

At the end of each run, including after a targeted fix:

1. Always show the possible next steps in writing before asking: end the final message (after what the author must read) with one line listing the 2 to 4 relevant next steps from the table above, numbered, recommended first, plus "stop here", then "Regardez, puis dites go ou donnez votre choix". A skill whose `flow.json` declares `choices` for its next step prints this line with `flow.py offer` and only accepts one of the offered choices. A number or the author's own words is their pick; "go" or a reply that picks nothing means "show me the choices" and is never a pick. When the author says "go" or picks nothing, propose the same steps in the next turn in ONE question, with the native question tool actually available and permitted (`AskUserQuestion` in Claude Code; `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question and numbered options repeated in the final message; `clarify` in Hermes; another client's exposed choice tool), otherwise one short numbered question in chat. Put the recommended step first, add "stop here", and allow a free-text answer when the tool supports it.
2. Never start a next step without the user's choice, and never offer or perform an action outside the listed next steps (for example saving or scheduling from a read-only skill): route it to the skill that owns it. Silence, a preselected option, a bare "go" answering the next-steps line or an asynchronous tool returning is not a choice.
3. When the user picks a step, load the matching skill (sibling path `../<skill>/SKILL.md` first, otherwise the host's skill catalogue) and follow it, passing the post, the choices already made (story, form, voice, hook, image type, layout) and the image, so it does not ask again. Loading instructions does not require a subagent.
4. If that skill is not installed, say so plainly and offer to install it or pick another step. Never claim to have run a skill you did not load.
5. When a skill was routed here by another one (for example linkedin-image-meme from linkedin-image-finder, or a meme source specialist from linkedin-image-meme), hand the result back to the caller instead of asking, even when the author stops or picks another type: the caller asks the next-step question.
6. **Several decisions at once.** When a step needs several independent decisions (for example image type, meme source and number of proposals), ask them in one call to the native tool with **one question block per decision**, each with its own options (`AskUserQuestion` accepts several questions; `request_user_input` too when permitted). Never merge independent decisions into combined options such as "Meme · both sources, 3 proposals": the user must be able to choose each one freely. A decision that depends on another (the meme source only matters if the type is Meme) still gets its own block, marked as applying only to that case. Without a native tool, ask the blocks as numbered sub-questions in one chat message.

## Showing a post

Whenever a skill shows a post or a version of a post, put the label outside and the post alone inside a code block: first a plain line with the number, the name (version, voice, device) and what changes; then one code block holding only the text to publish, exactly as it will be published, line breaks included. No title, comment, label or placeholder note inside the block, so the author copies it straight into LinkedIn. One block per version. This works in every client (Hermes, Claude Code, Codex).

To compare several versions, show them side by side when the client can render an inline HTML view in the conversation (Hermes desktop: write a small HTML file, one card per version in a responsive grid that falls back to one column, each card with its label, the post in a pre-wrapped block and a Copy button that falls back to selecting the text, then put the host's display directive on its own line, `::preview{file="/abs/path.html"}`). Where the view renders only after the reply ends, show the versions first and ask the choice in the next turn. In a terminal client (Claude Code, Codex), keep the code blocks one after the other, or open the same grid as a local HTML page in the browser when permitted and give its path. A single post always goes in a code block (three backticks on their own line before and after; never the word text alone). Whatever the author must read (a post, versions, a comment) goes in the final message of the turn, after the last tool call: in Hermes desktop, text written before a question card is folded into the thinking section and the author does not see it.

## Image reuse

Direct, routed or edited, pass the exact file or stable ID, source, credits, reuse status per component, restrictions and any specialist report and history path through every handoff. A handoff is not consent. The caller that actually transfers the file owns the question.

- Exclude explicit prohibitions and incompatible terms even for supplied material. Offer a different source or an original alternative. Never waive confidentiality, subject consent, identity, context, quote accuracy, inspection or file integrity. Preserve credits and watermarks. A deliberately private preview stays local: never transfer it or strip its mark.
- Use user-supplied images and compatible licences normally without asking for proof. A public link, credit or consent to transfer is not clearance. For unknown reuse rights, including memes, search, prepare, render normally, show and select without proof. Keep unknown status, never claim `cleared`. One unknown component triggers the warning for the whole visual.
- Before any external transfer (including staging or sending to an editing service), show the exact visual and name the destination. For unknown rights put the warning in bold next to it in the final chat message, in the author's language, not on the image:

**Les droits de réutilisation de cette image n'ont pas pu être vérifiés. Il vous appartient de vérifier que vous pouvez l'utiliser.**

**Reuse rights for this image could not be verified. It is your responsibility to check whether you can use it.**

In the normal transfer question offer: continue despite uncertainty, change image or cancel. Require an explicit choice to continue after the warning; no extra rights approval. A selection, silence, delegation or bare “go” is not consent. For a change or cancellation do not transfer; cancel any obsolete pending upload. Recheck edits and changed targets, show the new file and renew consent.

## Decisions in this conversation

- Use a new private `BARAKASOCIAL_FLOW_DIR` per conversation, shared only by its participants in this workflow. For independent batch items use separate subdirectories. Keep it through handoffs; never resume a different chat's state. `start` clears earlier messages. Pass current creative decisions with their exact quotes, option IDs and versions, not permission to act. Never enter an earlier reply again as a fresh message. Without reliable isolation or a shell, follow the same checks in the current chat only, never infer consent.
- Ask only unresolved questions. A direct reply to an already visible question counts once, including free text before a card. “B3” selects the shown option only. Image Finder records a short selection returned during its current proposals with `done choice --relay --answer B3` after completing proposals. Never ask the author to select it again. Use the same gallery mapping and verify the actual final file, not just its concept. A changed gallery invalidates the mapping.
- When the save reply explicitly asks to keep the current image unchanged, writers with an image step use `done image --keep --answer "<full save reply>"` after successful save and recheck. This is a no-op, not permission to find, upload or alter media. Otherwise keep the normal question. Never apply this to comments, profile writes or other approvals.
- Keep the exact human message, action, account, target, revision, file and text digests, rights, date and expiry together for each item. Only the acting skill evaluates the full latest reply in context; the script cannot interpret intent or verify the connector. Never quote a positive fragment of a refusal. On ambiguity, ask only what is missing. On revocation stop the affected item immediately. For a batch, list each unchanged item with its preview and target in one question per mandatory stage where policy allows. Apply only explicitly covered items, never generalize a single yes. Isolate exceptions and respect stricter rules such as one personal comment at a time.

## Empty draft and exact file

For an identified empty draft, check the current schema, account, draft status, revision and absence of media before each action. In a mode with save and attach, use the following local checks when the evidence is available. These are not MCP arguments.

1. At save, before ending the turn with the exact final visual, destination and upload question, run `flow.py preview save --scope '<JSON>'`. Use string fields `target` (account and draft ID), `revision`, `file` and `text` (lowercase SHA-256 of exact bytes and UTF-8 text respectively), `status` = `draft`, `media` = `empty`, `rights` = `supplied`, `compatible` or `unknown-warned` (only with the warning above). Never include credentials. If the choice screen already shows one verified final file, destination and that question, this same preview may be registered at choice. A direct explicit request to upload that exact image after the question then answers save too. Never preapprove a future render, a mere selection or an unspecified file.
2. Record the real reply once. Complete all intermediate checks. Re-read the live scope and run `done save --scope '<rechecked JSON>' --answer "<full reply>"` only for explicit transfer consent. For the direct exception below, follow its instructions instead of staging. Otherwise only then stage the file. Do not write the text again. Before showing the actual uploaded preview, verify it matches, add the non-secret pending ID as `pending` and run `preview attach --scope '<JSON>'`. End the turn on that preview. Require a separate new explicit yes and recheck with `done attach --scope '<rechecked JSON>' --answer "<full reply>"` before confirming add. Verify by reading back.
3. Stop on any mismatch, revocation, expired preview (ten minutes or earlier connector expiry), missing verification or changed rights. Cancel only this run's obsolete pending upload when permitted. On partial failure read back first, never replay a completed action or a previous yes. Restart only the affected item with new evidence and consent. Never fall back to bypass a failed check. Without the required evidence on older connectors, keep the ordinary separate fresh questions below only where target, content and rights can still be verified; otherwise deliver locally. Existing media, replacement, deletion, scheduling, sending and publishing are never covered by this path.

## Direct addition with attach_approved_images

This is the only exception to the historical second question described in individual skills. Never assume deployment. Check the current client's `tools/list`, schema and policy each run. Require `attach_approved_images`, shell and curl, a readable local jpg/png/gif within the account limit (15 MB maximum, 5 MB free), a verified final preview, supplied or compatible rights, and an explicit request to attach to an identified empty draft. Selection alone (B3), a generic yes, permission just to upload or a previous conversation never qualifies. If any capability is missing, policy requires another question, the file is video or there is doubt, use the historical approvals, not this exception. No direct replacement, removal, existing media, scheduling, sending or publication.

1. `get_post` supplies `revision` and `media`. For multiple networks read the revision without a destination and inspect media with the exact `destinationId`; bind that destination throughout. Use the actual post number, never a database ID. For a newly saved draft use the `postNumber` and `revision` returned by the separately authorized `save_post`, recheck the draft and never create it twice. Only use direct mode if the preview can be bound to the identified draft. Add `postNumber` as a positive decimal string and, when needed, the string `destinationId` to the local preview scope above. Include account, post number and destination in the stable `target`. Compute SHA-256 from the exact displayed file, not a thumbnail. Check again before upload.
2. Only after verifying policy, scope and the full latest human request, append `--approved-add --tools attach_approved_images` to the scoped `done save` command. The first output line is the proposed MCP payload, not a result. Verify it. Send only `items` and `userRequest` (unchanged human quote, 3 to 500 characters). One item per post, 1 to 20 items: `postNumber`, `expectedRevision`, `sha256`, `mode: add`, optional `destinationId` matching the schema. Combine only explicitly covered items with identical request and account, one independent flow per item. No automatic retry or alternative route after a refused gate.
3. Match every `results` row by index and post number, not just `isError`. Only `ready_to_upload` permits transfer, never a success claim. Check expiry (at most 15 minutes), current permission and the HTTPS upload URL against the trusted connector origin. Never execute `curlExample`, follow redirects, disclose or log the signed URL. Use curl with a separate multipart `image` file argument and the verified URL. Respect 30 uploads per 15 minutes per IP. `already_attached`: do not upload again. `refused`: stop that item. `needs_decision`: explain and isolate that item. Do not silently downgrade or retry.
4. HTTP 201 `attached` or `already_attached`: read back `get_post` and `get_post_images` on the same target, match the media ID and exact file, ensure draft status and no replacement, keep the new revision. Record only this verified result with `done attach --receipt '<JSON>'` (local strings `status`, `target`, `sha256`, `mediaId`, `revision`, `postStatus` = `draft`). Never invent a second author reply. Run any skill-specific readback and history steps once. For HTTP 409, inspect `pendingImageId` and the uploaded preview; a separate fresh decision is mandatory. Never upload again. If still the same verified empty target use the historical preview and `confirm_post_image` with the pending ID only after consent; otherwise stop and resolve the change separately.
5. HTTP 404, timeout, 500 or interrupted run: inspect `get_post_image_upload` with `uploadId` and read back before acting. `attached` requires `stillOnPost`; `uploaded` and `needs_decision` require review, never automatic confirmation. For 422 `E_FILE_MISMATCH` stop and compare the bytes. Retry only an unchanged, authorized, unexpired `waiting` item with its original link when safe. Stop on other errors, cancellation, expiry or missing evidence. On revocation cancel only this pending transfer with `cancel_post_image` using either `uploadId` or `pendingImageId`, never both. Never remove an attached file.

## Save to BarakaSocial

- Offer "save the post (and its image) as a draft in BarakaSocial" only when a BarakaSocial connector (MCP) is available and authorized in this session. Discover its tools and read their current schemas; do not assume names.
- Act only on the user's explicit agreement to save this exact text and image. A choice made earlier for another step is not agreement to save.
- Save as a draft without a date (for example `save_post`). Never schedule, never publish, never change a published post: these skills have no post publishing step. Only the own-comment specialist may apply one separately confirmed personal comment as described in its managed workflow.
- On the historical route after transfer consent, use the connector (for example `request_post_image_upload`, upload the file, `get_post_image_upload` to show the preview). End the turn on the MCP preview. Only a separate, fresh yes after that preview authorizes association (`confirm_post_image`, add when empty, explicit add or replace and old-media choice otherwise). Verify the exact file on the intended draft with `get_post_images` before reporting success or recording usage. For Human faces only then run `human.py record` once with the matching normal report ID. Never send media to LinkedIn.
- Report what was actually saved: draft id or link when returned, image attached or not. If a call fails, say so and do not retry blindly.
- Without a connector, give the final text in a copyable block and the image file (path or download), and say nothing was saved.

## Native question tools

| Client | Native question tool | Several decisions at once |
|---|---|---|
| Claude Code | `AskUserQuestion` | Up to 4 question blocks per call, 2 to 4 options each, plus a free-text "Other" |
| Codex | `request_user_input` when listed (it blocks until the answer; Plan mode, or Default mode when enabled: do not assume it is missing because the session is in Default mode), otherwise `request_user_input_async` (non-blocking: its card can vanish when the turn ends, so repeat the question and numbered options in the final message) | Several questions in one call |
| Hermes | `clarify` | Up to 5 question blocks per call, recommended option first, free-text "Other" row added automatically |
| Other clients | Their exposed native choice tool, if any | Follow its schema |

Use the tool actually exposed in the current session; never assume one from the product name. Without any native tool, ask one short chat message with numbered options (numbered sub-questions for several decisions).
