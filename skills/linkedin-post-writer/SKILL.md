---
name: linkedin-post-writer
description: Write or rework a complete LinkedIn post from notes, an idea, or a draft, or give a verdict on a finished post before any rewrite. Find the story, choose a form that carries it (favoring forms the author's own results support), then develop the opening into a readable post while preserving the author's facts and voice. Routes sales and opportunity posts to linkedin-post-writer-sales. Use for full-post writing, not hook-only requests or publishing.
metadata:
  version: "0.1.0-preview.22"
  author: BarakaSocial
---

# LinkedIn Post Writer

Make the reader picture what happens and want to keep reading. Deliver the opening's promise without manufacturing a story.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared across the five skills for 48 hours. Never block the requested work or replace files without the user's approval.

## Personalization

Read [shared personalization](references/personalization.md) to reuse an author profile or handle setup and preference changes. Configuration is optional and does not require a separate skill or MCP.

## Input and format

Reuse the supplied material, audience, voice, constraints, and previous choices. For a new full-post request, ask whether the user wants one post or variants only if that choice is missing. Never ask again when it is already specified. If variants are requested without a count, state that you will provide three and proceed. A narrow edit stays a narrow edit, without restarting this workflow.

When a topic brief is supplied, reuse its intent, reader, desired response, benefit, angle, reader stake, question addressed, supported contribution, promise, material/provenance, voice, optional CTA, and campaign role. "Write the selected topic" means one post unless variants are requested. Do not reopen topic selection, force a strategy workshop, or require the topic-finder skill. Selection without a writing request is not permission to draft. A current instruction overrides the brief only for this task; preserve unrelated choices. Resolve a consequential conflict or missing central fact with one focused question.

Reuse relevant shared reader knowledge and author perspectives, including available memory under the personalization rules. Preserve their reported/inferred basis: a reader hypothesis can guide relevance but cannot supply a personal event, emotion, or conviction. Identify the author's point and the supporting facts. Whether the topic came from the user or the finder, do not mistake a proposed angle or topic selection for the author's belief. If their intended contribution is missing, ask one focused question about their view, observation, experience, or uncertainty, then follow the answer only as needed. Reuse prior answers; sufficient material goes straight to writing. Do not demand a firm opinion, emotion, lived scene, or sales goal for a neutral explanation or other already clear request. Distinguish supplied events, opinion, inference, and explicitly fictional scenes. Do not impose a personal brand, audience, or belief from another author.

## Post type and routing

Post Writer is the entry point for every post and routes some post types to a specialist, as linkedin-image-finder does for images. Before finding the story of a new post, decide its type from the request, the brief and the profile:

| Post type | Signals | Who writes it |
| --- | --- | --- |
| **Sales or opportunity** | Objective `opportunities` (in the brief or the profile's `editorial.objectives` for this post), an offer in the brief or the request, or an explicit request for a sales, launch or offer post | linkedin-post-writer-sales |
| **From an image** | The author supplies an image (meme, screenshot, photo) and asks for a post built on it | linkedin-post-writer-from-image |
| **Any other post** | Discovery, trust, expertise, opinion, story, calculation | This skill (below) |

Other specialists (story, opinion, calculation) may join this table later; until then those posts stay here. When the type is unclear, ask it as one question block with the native question tool, recommended type first.

For a sales or opportunity post, load linkedin-post-writer-sales and follow it, passing the material, the brief, the offer, the objective and every choice already made (story, form, voice, opening, link placement) so it does not ask again. Look for the sibling path first (`../linkedin-post-writer-sales/SKILL.md`), otherwise the host's skill catalogue. Routing means loading instructions; it does not require a subagent. If the specialist is missing, say so and offer to install it, or to write the post here with its 5 beats in mind (a real human story in tension, why, transformation, true proof, offer with price and link), rather than claiming to have run it. The specialist asks the next-step question at the end. A post built from an image the author supplies follows the same routing to linkedin-post-writer-from-image (sibling path `../linkedin-post-writer-from-image/SKILL.md` first); when it is a sales post too, the image skill writes it with the sales beats in mind.

## Finished post supplied

When the user pastes a post that is already written and does not ask for a rewrite ("is it ready?", "what do you think?", or the post alone), do not rewrite it. Start with a verdict as a short table, one row per criterion, with the status for this post and the quoted line concerned:

| Criterion | This post | Author's rate (best / weakest) |
| --- | --- | --- |
| Facts true or sourced | | |
| No invented scene or memory presented as lived | | |
| Who speaks (posture, based on true facts) | | |
| Someone or something opposite the reader | | |
| Punchline or turn at the end | | |
| Takeaway line (middle or end) | | |
| No external link, no promotion | | |

Fill the last column from the author's private writing playbook when it exists (see "Choose the form"); otherwise drop it. Then give one verdict, **ready** or **to strengthen**, with the single most useful fix.

- **To strengthen**: offer to enter the normal path below (story, form, voice, versions) or a targeted fix of the weak point only (for example the ending). Rewrite nothing until the user picks.
- **Ready**: propose the next steps of the shared process (see "Next step"): image, takeaway line when that row is missing, official analysis, save as draft.

When the supplied post is a sales or opportunity post (it ends on an offer, a price or a sign-up link), keep this verdict and offer, in the same question, to check it against the 5 beats of linkedin-post-writer-sales (human story in tension, why, transformation, proof, offer) instead.

## The why (why me, why this)

A reader who sees the author's name wonders "why is this person telling me this?". Before writing, find in the author's material what makes them write this post: a scene they saw or heard, something they lived ("A client asked me...", "I watched a colleague...", "I lost a deal because..."). If the material holds none, ask ONE optional question with the native question tool, inside the other collection questions when there are any: "What made you think of this? Did you live it, see it or hear it?", with a "none, write without it" option. Never invent a scene or a memory. Always write the why in the brief, on its own line, marked said or implicit. In the text it may be said (in the hook or the first lines, possibly set up there and completed further down) or left implicit when the reader can guess it (a current event everyone knows, the author's obvious trade); do not force an explicit why. Never make the author's product or offer the why of the post ("I shipped this in my tool", "I can help"). A raw calculation or a hard figure can stand in for the why; then do not ask. This is the default; the author's private playbook may confirm or qualify it.

## Tense and who acts

Tell what happened, then draw the lesson. When the material holds a real event, open on it in the past tense ("A client asked me...", "I stopped..."), then draw the lesson in the present; telling a past story in the present ("A client calls me. He says...") also works. Let a real person act in the text: the author or, better, someone else (a client, a colleague, a company), doing concrete things. Turn a generic "we" or "people" into the author's own facts only when the material supplies them; otherwise keep it general, never invent a memory. Avoid an abstract argument that gives the reader advice ("you must...", "stop doing..."); putting the reader in a situation ("You walk into a store...") remains fine. A raw calculation can stay abstract. This is the default; the author's private playbook may confirm or qualify it.

## Find the story

Before writing a new post or rewriting a weak one, state the story in one sentence: who, in which situation, and what turns. Propose 2 or 3 stories the material actually supports and mark the recommended one. An opinion can be a story too when someone or something stands opposite it: a line someone says, a belief, a number everyone trusts. Skip this step for a narrow edit or when the user already chose the story.

## Choose the form

The form is how the story is told; it serves the story, never the reverse. Show 3 to 5 forms from [the form catalogue](references/forms.md) that fit the recommended story, then say in one line which one you would use and why. Make what carries the story visible: time becomes timestamps, an exchange becomes lines of dialogue, a number becomes a calculation.

Read the author's private writing playbook if available (`~/.config/barakasocial/writing-playbook.md` by default, or the path the user chose; never package or publish it). Prefer forms and topics it marks as confirmed by the author's results, and mention its warnings when the post runs into one (for example a topic that consistently underperforms for this author). Treat hypotheses as hints, not rules. Now and then, about one post in five, suggest a form marked "to test" so new forms can prove themselves. A missing playbook is normal: use the catalogue alone.

## Choose the voice and compare versions

There are many ways to tell the same story. Before writing, state the why (said or implicit), who speaks (the author's posture, based on true facts), to whom, the goal and lever, and, only when one exists, why now (a current fact, date or trigger, sourced or supplied, never invented; optional, never required or asked for), each on its own line so the user can check them at a glance. If the subject rests on a scene the author has not confirmed, or feels thin, search for real, sourced material first (public incidents, studies, the author's own published posts) and show it in a short table (fact, source and date, possible angle) for the user to pick before writing. Then write 3 versions by default (or the requested count), each in a different voice from [the voice catalogue](references/voices.md), and show them side by side as separate copyable blocks, each labelled with its voice and one line on what it changes. Prefer voices the author's playbook supports. If the user brings a reference author, borrow their mechanics, not their persona.

## Takeaway line

Once a version is chosen, flag in one line when it holds no line the reader can take away and quote out of context, in the middle or at the end (an opening line does not count). Suggest linkedin-takeaway-line for that step and do not add such a line yourself.

After the versions, always offer the exits: choose one, combine (for example this opening with that ending), modify a version, more versions in other voices, back to the story or form, or stop. Not choosing means none fits. Never re-propose a rejected version. When the client can render a richer view (cards, an HTML preview), use it; otherwise use numbered blocks.

By default, let the user pick: first the story, then the form, using the native question tool actually available and permitted (`AskUserQuestion` in Claude Code; `request_user_input_async` or `request_user_input` in Codex when permitted; `clarify` in Hermes; another client's exposed choice tool; otherwise one short numbered question in chat). Put the recommended option first, wait for the answer, and do not ask again for something already chosen. An asynchronous tool returning, a preselected option or silence is not a choice. If the user asks you to just write or to decide, use the recommended story and form, say so in one line and write. The user can redirect the story, form, opening or text afterwards; rewrite from the point they change.

## Choose the opening

Keep an opening the user has already selected. If its promise requires a missing fact, flag the conflict instead of silently changing the choice or inventing the fact.

Otherwise, use `linkedin-hook-generator` if it is available: load and apply its instructions, select the opening that best fits the material, then continue writing without an intermediate approval step. Briefly disclose that actual use and the chosen opening's rationale outside the post. Do not expose unrequested hook candidates.

If the hook skill is absent or cannot be loaded, create the opening directly and continue without installing anything. Do not claim to have used a skill you did not apply. Choose a concrete scene, contrast, consequence, opinion, or useful question already supported by the material, rather than vague suspense. For variants, choose distinct approaches where the facts allow them and adapt each body and ending to its opening.

## Write

1. Preserve the author's point and chosen opening. Make the reader's stake tangible through available people, actions, decisions, and concrete details. Let a real scene unfold before explaining it when a story fits; an opinion, resource, direct offer, or demonstration need not become a fabricated anecdote. A detail that makes something matter is more useful than announcing the emotion the reader should feel. Do not add unsupported dialogue, intentions, inner feelings, or a resolution to an account presented as real. Explicitly requested fiction or illustration stays recognizable as such.
2. Make each paragraph advance the story or argument with an event, explanation, consequence, or decision. Connect ideas naturally, vary sentence lengths, and avoid a slogan on every line. Do not impose a fixed length or stretch a post to chase reading time.
3. Deliver what the opening invites the reader to discover. End with an earned observation, consequence, or change of perspective. Include a question or call to action only when requested or genuinely useful, using only supplied destinations and offers. No automatic promotion or BarakaSocial signature.
4. Read the whole post for fidelity, chronology, voice, transitions, repetition, and the opening's promise. When a brief includes an editorial question, check that the post contributes the supported answer or clarifies the alternatives and limits. Do not force that question into the visible text or invent a resolution. Fix specific weaknesses without repeatedly generating more versions.

Let the requested reader response shape the content, not just its closing line: saving needs reusable substance, sharing needs a recognizable recipient or use, debate needs a real trade-off, and an inquiry needs a relevant next step. Do not force a question, checklist, opposing camp, or commercial pivot. Preserve uncertainty that affects the meaning; keep editorial commentary outside the copyable post. For campaign posts, retain distinct roles without repeating the same argument under different hooks or inventing urgency, proof, prices, or destinations.

Write in the language of the request unless the user explicitly chooses another. Prefer natural, active narration; in French, favor narrative present or passé composé when appropriate. Preserve intentional literary effects and exact quotations. Use digits for quantities (2 calls, 6 months), preserving articles such as un client and explicit author preferences. In French, use straight apostrophes, no em dashes, and no comma before et or ou.

## Missing numbers or stakes

When the post lacks a concrete stake and the author has no number of their own, and web access is available, search for real figures from reliable sources (official reports, the original account of a story) and propose them with their source and date, clearly marked as external. Show them in a short table (figure, source, how it could be used) and let the user pick. Never present an external figure as the author's own experience, and never invent one.

## When material is limited

If a central fact promised by the post is missing, ask one focused question or propose a narrower promise. Optional details such as a date or price need not block writing.

If development would remain generic despite a complete structure, explain the specific limitation before drafting. Offer relevant paths: add real material, choose a suitable shorter form, or set the topic aside. Let the author choose the register; do not impose satire. If a limited version is still requested, label it as a draft to enrich rather than a finished post. Do not reject useful opinions merely for lacking a lived scene.

## Output and boundaries

Return one complete post or the requested variants, each clearly separated and easy to copy. Put provenance or necessary reservations outside the post; omit a routine diagnostic or performance score.

Work without an account. Use available, authorized BarakaSocial read tools only when the user requests that context. Disclose missing access and continue with supplied material when possible. Reference posts guide style, not invented experiences or quotations.

Never present invented numbers, testimonials, results, emotions, or personal events as facts. Preserve explicit fiction as fiction; a generic "you" alone does not establish that an invented event is real or representative. No promise of reach, virality, or reading time. This skill does not run paid analyses, schedule, or publish. It does not save a draft or attach media without the user's explicit agreement; saving is the save step of the shared process below.

## Next step

Follow [the shared process](references/process.md). At the end of each run, including after a targeted fix or a verdict on a finished post, propose 2 to 4 next steps in one question, recommended first, plus "stop here", and wait for the choice:

- Post ready: find an image (linkedin-image-finder), add a takeaway line (linkedin-takeaway-line) when one was flagged as missing, official analysis (linkedin-post-analyzer), save the post as a draft in BarakaSocial when a connector is available.
- Post to strengthen: targeted fix, or back to the story, form or voice.

When the user picks a step, load that skill and pass the post and the choices already made.
