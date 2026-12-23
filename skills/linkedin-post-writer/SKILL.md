---
name: linkedin-post-writer
description: Write or rework a LinkedIn post from any material. Discover the author intent only when unclear, then write one draft by default. Also supports guided writing, targeted edits and verdicts. Route sales and image inputs to their specialists.
metadata:
  version: "0.1.0-preview.41"
  author: BarakaSocial
---

# LinkedIn Post Writer

For image handoffs follow [Image reuse](references/process.md#image-reuse). Pass sources, credits, reuse status and restrictions to Image Finder. Its transfer decision includes the bold warning on the exact visual for unknown rights. Text approval never covers transfer or the separate draft attachment approval after preview.

In French narrative, avoid the plus-que-parfait for the main action. Make the reader picture what happens and want to keep reading. Deliver the opening's promise without manufacturing a story.

## Default: `compose`

Read [the common discovery and writing rules](references/discovery.md) first. Use `compose` for new posts and full rewrites unless the author explicitly requests guided construction (`full`). Respect the specialist routing and existing edit/verdict modes where applicable. Do not run both modes. Keep the same flow across answers. At `discover`, wait if intent is missing; for ideas only use Topic Finder rather than starting a draft. At `draft`, use the common writer, not the guided creative steps. After `check`, show the text and wait. If only text was requested, first stop with `flow.py stop --reason "text delivered"`. Otherwise resume at the displayed step. Resolve which variant only if necessary before a follow-up. For revisions use `back draft --answer` or `back discover --answer` with the actual request. Keep all save, media, rights and consent gates. Never treat a request for text as consent.

## Workflow lock (do this first, every time)

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Pick the mode** from the request, then start it: `python3 <skill-dir>/scripts/flow.py start <mode>` (run from any directory; `<skill-dir>` is this file's folder; the flow id defaults to this skill's folder name, so a skill called mid-flow keeps its own flow and does not erase this one).
   - `verdict` (read, verdict, verdict follow-up, save, image, next): the author pastes a text that already reads as a finished post (paragraphs, an ending) without explicitly asking for a rewrite, even with "let's go" or "what do you think".
   - `fix` (targeted fix, check, review, before saving, save, image, next): after a verdict, the author picks a targeted fix; start it from the verdict follow-up step.
   - `refine`: the author keeps their own text and asks for a change ("add my why", "fix these facts", "make it shorter"). **Refinement preserves**: their structure, sentences and form stay; only the asked change moves.
   - `compose`: default new post or complete rewrite.
   - `full`: guided mode only. **A rewrite replaces**, through story and form chosen by the author.
   - Unsure between `refine` and `compose`: ask that one question first. A follow-up message in the same conversation ("write it like last Saturday's post") is still this skill: decide its mode the same way and start a new flow.
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included), and every documented source you use as material (article, complaint, report, with its reference) with `flow.py source "<excerpt (reference)>"`. Steps that belong to the author (verdict follow-up, fix, sources, angle, story, form, one post or versions, choice, before saving, save, image, next) need a quote of their words (`--answer`); the material step needs `--who --what --when` quoted from their messages or from recorded sources. Save and image only accept a quote given after the question was asked. When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer. If you explicitly offered a short reply as a choice, record and pass it verbatim (for example `--answer 'go'` after you mapped it to the recommended option). Record the resulting choice in `--note`, not in a paraphrased `--answer`.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."` and tell the author the reason) using the step ID from `scripts/flow.json` (for example `done type`, not the displayed label). **Show the progress line it prints** at the top of your reply, for example `Étape 9/17 · fiche`. The script refuses a step whose earlier steps are neither done nor skipped: never write or show versions it has not allowed.
4. **Before showing any text**, run `scripts/check_post.py` on it (and `lint_post` when BarakaSocial is connected). In `compose`, perform the brief fidelity check in discovery.md and return the checked draft without a separate reviewer. In guided mode use the reviewer contract in [references/reviewer.md](references/reviewer.md), passing it the lines the author wrote or explicitly validated in this conversation (it never asks to change them for style or tone, only flags a factual problem); show only after `disposition: show`.
5. In guided mode only, **Thin material stops the flow**: if the material holds no fact, scene or person who acts, say so before writing, offer to add real material, a short form or to drop the topic, and run `flow.py stop --reason` when the author drops it.
6. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Showing text to publish:** in the final message, each post, line or comment goes inside a code block (three backticks on their own lines), never as plain paragraphs and never only in an earlier message of the turn.

**Guided mode only.** **Loops** (the author asks for another angle, other stories or forms, another voice, to combine or modify a version, to adjust a fix, or to go back to the text from the save, image or next step): run `flow.py back <step> --answer "<the author's words>"`. It resets that step and every later one, so check, review and save run again before anything is shown or saved (an existing draft is updated only after a fresh yes). When a skill called from the next step hands back (analysis, first comment, takeaway line), do not run `flow.py back next` (the script refuses a loop to the same step): `next` stays open until the author's final choice, so just ask the remaining next steps again; mark `next` done only on "stop here" or a skill started without handback. A skill called from an earlier step (before saving) hands back to that step, which then continues. Only the loops declared in flow.json are allowed.

**Display rule.** Whatever the author must read (a post, versions, a comment, tables, previews) ends the turn: put it in the final message, after the last tool call, followed by one line inviting a reply ("Regardez, puis dites go ou donnez votre choix"); in Hermes desktop, text written before a question card is folded away. The native question card (`clarify`, `AskUserQuestion`, `request_user_input` or `request_user_input_async`) then opens the next turn, unless the author already answered in their reply. Use the native card directly only when nothing has to be read right before it. One question block per independent decision.

The sections below describe how to do each step.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared across the five skills for 48 hours. Never block the requested work or replace files without the user's approval.

## Personalization

Read [shared personalization](references/personalization.md) to reuse an author profile or handle setup and preference changes. Configuration is optional and does not require a separate skill or MCP.

## Input and format

Reuse the supplied material, audience, voice, constraints, and previous choices. In guided `full` only, for a new full-post request, always ask "one post or versions?" when the request does not say it (the flow's "one post or versions" step); never assume three. Never ask again when it is already specified. If variants are requested without a count, state that you will provide three and proceed. A narrow edit ("make it shorter", one line changed) runs the `refine` mode (or `fix` after a verdict), never `full`: it does not restart the story, form or versions steps. This includes editing only the CTA or offer in an existing sales post; route to the sales specialist for a new sales post or a full rewrite, not to reopen an approved structure. When refining from dictation, follow the last clear correction to an earlier instruction. If the author moves a link from the comment to the body, use the known URL on its own line and remove the old promise from the body; flag a now-redundant stored first comment separately rather than silently deleting it (some authors keep the link there too, to pin it: ask). Offer facts (price, trial, URL) come from the profile's `editorial.offers` entry whose `name` matches the product: several offers sit side by side, so read the whole entry before quoting a price, and check an offer line carried over from an old draft against it, since drafts keep outdated offers. For an invitation to test an analysis tool, name the feedback the reader gets and what they can adjust before the offer and URL.

When a topic brief is supplied, reuse its intent, reader, desired response, benefit, angle, reader stake, question addressed, supported contribution, promise, material/provenance, voice, optional CTA, and campaign role. For "write the selected topic", default to one draft unless variants were requested. Do not reopen topic selection, force a strategy workshop, or require the topic-finder skill. Selection without a writing request is not permission to draft. A current instruction overrides the brief only for this task; preserve unrelated choices. Resolve a consequential conflict or missing central fact with one focused question.

Reuse relevant shared reader knowledge and author perspectives, including available memory under the personalization rules. Preserve their reported/inferred basis: a reader hypothesis can guide relevance but cannot supply a personal event, emotion, or conviction. Identify the author's point and the supporting facts. Whether the topic came from the user or the finder, do not mistake a proposed angle or topic selection for the author's belief. If their intended contribution is missing, ask one focused question about their view, observation, experience, or uncertainty, then follow the answer only as needed. Reuse prior answers; sufficient material goes straight to writing. Do not demand a firm opinion, lived scene, or sales goal for a neutral explanation or other already clear request; still name the target emotion in the brief and flag a flat post (see "The emotion at the centre"). Distinguish supplied events, opinion, inference, and explicitly fictional scenes. Do not impose a personal brand, audience, or belief from another author.

## Post type and routing

Post Writer is the entry point for every post and routes some post types to a specialist, as linkedin-image-finder does for images. Before finding the story of a new post, decide its type from the request, the brief and the profile:

| Post type | Signals | Who writes it |
| --- | --- | --- |
| **Sales or opportunity** | Objective `opportunities` (in the brief or the profile's `editorial.objectives` for this post), an offer in the brief or the request, or an explicit request for a sales, launch or offer post | linkedin-post-writer-sales |
| **From an image** | The author supplies an image (meme, screenshot, photo) and asks for a post built on it | linkedin-post-writer-from-image |
| **Any other post** | Discovery, trust, expertise, opinion, story, calculation | This skill (below) |

Other specialists (story, opinion, calculation) may join this table later; until then those posts stay here. When the type is unclear, ask it as one question block with the native question tool, recommended type first.

For a sales or opportunity post, stop this flow (`flow.py stop --reason "routed to linkedin-post-writer-sales"`), load linkedin-post-writer-sales and follow it (it starts its own flow), passing the material, the brief, the offer, the objective and every choice already made (story, form, voice, opening, link placement) so it does not ask again. Look for the sibling path first (`../linkedin-post-writer-sales/SKILL.md`), otherwise the host's skill catalogue. Routing means loading instructions; it does not require a subagent. If the specialist is missing, say so and offer to install it, or to write the post here with its 5 beats in mind (a real human story in tension, why, transformation, true proof, offer with price and link), rather than claiming to have run it. The specialist asks the next-step question at the end. A post built from an image the author supplies follows the same routing to linkedin-post-writer-from-image (sibling path `../linkedin-post-writer-from-image/SKILL.md` first); when it is a sales post too, the image skill writes it with the sales beats in mind.

## Finished post supplied

When the user pastes a post that is already written and does not ask for a rewrite ("is it ready?", "what do you think?", or the post alone), do not rewrite it. Start with a verdict as a short table, one row per criterion, with the status for this post and the quoted line concerned:

| Criterion | This post | Author's rate (best / weakest) |
| --- | --- | --- |
| Facts true or sourced | | |
| No invented scene or memory presented as lived | | |
| The why: why this author tells it (said, implicit or missing; never the product) | | |
| Who speaks (posture, based on true facts) | | |
| Someone or something opposite the reader | | |
| Emotion the reader feels (which, how strong, from which line or the image; flat if it only explains, lists or reassures) | | |
| Ending (Punchline or turn optional) | | |
| Takeaway line (middle or end) | | |
| No external link, no promotion | | |

Fill the last column from the author's private writing playbook when it exists (see "Choose the form"); otherwise drop it. Then give one verdict, **ready** or **to strengthen**, with the single most useful fix. A post whose emotion is absent or weak is **to strengthen**, never ready. When the post tells someone else's story (news, case, quote), the author never appears in it and the link is not obvious from the author's trade or headline, flag the missing why and, in the same question as the next steps, ask the optional why question from "The why" below, so the author can tie the story to what they lived or saw (in the post or in the first comment) without having to ask for it. When the author keeps an implicit why, keep their structure and add at most one plain line; never rebuild a well-written post around the author to make the why loud.

- **To strengthen**: offer to enter the normal path below (story, form, voice, versions) or a targeted fix of the weak point only (for example the ending). Rewrite nothing until the user picks.
- **Ready**: propose the next steps of the shared process (see "Next step"): takeaway line when that row is missing, official analysis, save as draft; the image question always follows the save question.

When the supplied post is a sales or opportunity post (it ends on an offer, a price or a sign-up link), keep this verdict and offer, in the same question, to check it against the 5 beats of linkedin-post-writer-sales (human story in tension, why, transformation, proof, offer) instead. If the author picks that, stop this flow (`flow.py stop --reason "routé vers linkedin-post-writer-sales"`), load linkedin-post-writer-sales and start its `verdict` mode (its own flow).

## Guided writing only (`full`)

For the detailed creative steps read [guided writing](references/guided.md). In `compose`, use only the common writer.

## Output and boundaries

Return one complete post or the requested variants, each clearly separated and easy to copy. Put provenance or necessary reservations outside the post; omit a routine diagnostic or performance score.

Work without an account. Use available, authorized BarakaSocial read tools only when the user requests that context. Disclose missing access and continue with supplied material when possible. Reference posts guide style, not invented experiences or quotations.

Never present invented numbers, testimonials, results, emotions, or personal events as facts. Preserve explicit fiction as fiction; a generic "you" alone does not establish that an invented event is real or representative. No promise of reach, virality, or reading time. This skill does not run paid analyses, schedule, or publish. It does not save a draft or attach media without the user's explicit agreement; saving is the save step of the shared process below.

## Next step

For follow-up beyond a text-only request: Follow [the shared process](references/process.md). Every run, including after a targeted fix or a verdict on a finished post, ends in this order, one question block per decision, recommended option first, waiting for each answer:

1. **Before saving** (optional): flag a missing takeaway line in one line, then offer to save, adjust again, add a takeaway line (linkedin-takeaway-line) or run the official analysis (linkedin-post-analyzer). A skill picked here runs in its routed mode, with its own flow, and hands the post back without asking to save; this skill then continues.
2. **Save**: save the chosen version as a draft in BarakaSocial when a connector is available, only after a fresh, explicit yes to that question; update an existing draft instead of creating a second one. Ask save in its own card, never bundled with the image question: the author tends to answer only one block, and `flow.py` rejects an image answer given before the image step opened, so both questions get asked twice. Without a connector, give the text and say nothing was saved.
3. **Image or stop**: once the save step is done (saved or refused), if not already decided, ask whether to find an image (linkedin-image-finder, passing the post, the choices made and the draft id so the image goes on that draft) or stop.
4. **Next steps**: 2 to 4 options plus "stop here": first comment (linkedin-comment-writer, routed), official analysis when not done yet, takeaway line when flagged and not done. When a called skill hands back, ask the remaining options again.

Post to strengthen: targeted fix, or back to the angle, story, form or voice. When the user picks a step, load that skill and pass the post and the choices already made.
