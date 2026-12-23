---
name: linkedin-post-writer
description: Write or rework a complete LinkedIn post from notes, an idea, or a draft, or give a verdict on a finished post before any rewrite. Find the angle (with linkedin-angle-finder), then the story, choose a form that carries it (favoring forms the author's own results support), then develop the opening into a readable post while preserving the author's facts and voice. Routes sales and opportunity posts to linkedin-post-writer-sales. Use for full-post writing, not hook-only requests or publishing.
metadata:
  version: "0.1.0-preview.40"
  author: BarakaSocial
---

# LinkedIn Post Writer

For image handoffs follow [Image reuse](references/process.md#image-reuse). Pass sources, credits, reuse status and restrictions to Image Finder. Its transfer decision includes the bold warning on the exact visual for unknown rights. Text approval never covers transfer or the separate draft attachment approval after preview.

Make the reader picture what happens and want to keep reading. Deliver the opening's promise without manufacturing a story.

## Workflow lock (do this first, every time)

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Pick the mode** from the request, then start it: `python3 <skill-dir>/scripts/flow.py start <mode>` (run from any directory; `<skill-dir>` is this file's folder; the flow id defaults to this skill's folder name, so a skill called mid-flow keeps its own flow and does not erase this one).
   - `verdict` (read, verdict, verdict follow-up, save, image, next): the author pastes a text that already reads as a finished post (paragraphs, an ending) without explicitly asking for a rewrite, even with "let's go" or "what do you think".
   - `fix` (targeted fix, check, review, before saving, save, image, next): after a verdict, the author picks a targeted fix; start it from the verdict follow-up step.
   - `refine`: the author keeps their own text and asks for a change ("add my why", "fix these facts", "make it shorter"). **Refinement preserves**: their structure, sentences and form stay; only the asked change moves.
   - `full`: new material, an idea, or an explicit full rewrite. **A rewrite replaces**, through story and form chosen by the author.
   - Unsure between `refine` and `full`: ask that one question first. A follow-up message in the same conversation ("write it like last Saturday's post") is still this skill: decide its mode the same way and start a new flow.
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included), and every documented source you use as material (article, complaint, report, with its reference) with `flow.py source "<excerpt (reference)>"`. Steps that belong to the author (verdict follow-up, fix, sources, angle, story, form, one post or versions, choice, before saving, save, image, next) need a quote of their words (`--answer`); the material step needs `--who --what --when` quoted from their messages or from recorded sources. Save and image only accept a quote given after the question was asked. When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer. If you explicitly offered a short reply as a choice, record and pass it verbatim (for example `--answer 'go'` after you mapped it to the recommended option). Record the resulting choice in `--note`, not in a paraphrased `--answer`.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."` and tell the author the reason) using the step ID from `scripts/flow.json` (for example `done type`, not the displayed label). **Show the progress line it prints** at the top of your reply, for example `Étape 9/17 · fiche`. The script refuses a step whose earlier steps are neither done nor skipped: never write or show versions it has not allowed.
4. **Before showing any text**, run `scripts/check_post.py` on it (and `lint_post` when BarakaSocial is connected), then the reviewer contract in [references/reviewer.md](references/reviewer.md), passing it the lines the author wrote or explicitly validated in this conversation (it never asks to change them for style or tone, only flags a factual problem); show only after `disposition: show`.
5. **Thin material stops the flow**: if the material holds no fact, scene or person who acts, say so before writing, offer to add real material, a short form or to drop the topic, and run `flow.py stop --reason` when the author drops it.
6. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Showing text to publish:** in the final message, each post, line or comment goes inside a code block (three backticks on their own lines), never as plain paragraphs and never only in an earlier message of the turn.

**Loops** (the author asks for another angle, other stories or forms, another voice, to combine or modify a version, to adjust a fix, or to go back to the text from the save, image or next step): run `flow.py back <step> --answer "<the author's words>"`. It resets that step and every later one, so check, review and save run again before anything is shown or saved (an existing draft is updated only after a fresh yes). When a skill called from the next step hands back (analysis, first comment, takeaway line), do not run `flow.py back next` (the script refuses a loop to the same step): `next` stays open until the author's final choice, so just ask the remaining next steps again; mark `next` done only on "stop here" or a skill started without handback. A skill called from an earlier step (before saving) hands back to that step, which then continues. Only the loops declared in flow.json are allowed.

**Display rule.** Whatever the author must read (a post, versions, a comment, tables, previews) ends the turn: put it in the final message, after the last tool call, followed by one line inviting a reply ("Regardez, puis dites go ou donnez votre choix"); in Hermes desktop, text written before a question card is folded away. The native question card (`clarify`, `AskUserQuestion`, `request_user_input` or `request_user_input_async`) then opens the next turn, unless the author already answered in their reply. Use the native card directly only when nothing has to be read right before it. One question block per independent decision.

The sections below describe how to do each step.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared across the five skills for 48 hours. Never block the requested work or replace files without the user's approval.

## Personalization

Read [shared personalization](references/personalization.md) to reuse an author profile or handle setup and preference changes. Configuration is optional and does not require a separate skill or MCP.

## Input and format

Reuse the supplied material, audience, voice, constraints, and previous choices. For a new full-post request, always ask "one post or versions?" when the request does not say it (the flow's "one post or versions" step); never assume three. Never ask again when it is already specified. If variants are requested without a count, state that you will provide three and proceed. A narrow edit ("make it shorter", one line changed) runs the `refine` mode (or `fix` after a verdict), never `full`: it does not restart the story, form or versions steps. This includes editing only the CTA or offer in an existing sales post; route to the sales specialist for a new sales post or a full rewrite, not to reopen an approved structure. When refining from dictation, follow the last clear correction to an earlier instruction. If the author moves a link from the comment to the body, use the known URL on its own line and remove the old promise from the body; flag a now-redundant stored first comment separately rather than silently deleting it (some authors keep the link there too, to pin it: ask). Offer facts (price, trial, URL) come from the profile's `editorial.offers` entry whose `name` matches the product: several offers sit side by side, so read the whole entry before quoting a price, and check an offer line carried over from an old draft against it, since drafts keep outdated offers. For an invitation to test an analysis tool, name the feedback the reader gets and what they can adjust before the offer and URL.

When a topic brief is supplied, reuse its intent, reader, desired response, benefit, angle, reader stake, question addressed, supported contribution, promise, material/provenance, voice, optional CTA, and campaign role. "Write the selected topic" does not settle the count: ask one post or versions unless the request or the brief says it. Do not reopen topic selection, force a strategy workshop, or require the topic-finder skill. Selection without a writing request is not permission to draft. A current instruction overrides the brief only for this task; preserve unrelated choices. Resolve a consequential conflict or missing central fact with one focused question.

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

## The why (why me, why this)

A reader who sees the author's name wonders "why is this person telling me this?". Before writing, find in the author's material what makes them write this post: a scene they saw or heard, something they lived ("A client asked me...", "I watched a colleague...", "I lost a deal because..."). If the material holds none, ask ONE optional question with the native question tool, inside the other collection questions when there are any: "What made you think of this? Did you live it, see it or hear it?", with a "none, write without it" option. Never invent a scene or a memory. Always write the why in the brief, on its own line, marked said or implicit. In the text it may be said (in the hook or the first lines, possibly set up there and completed further down) or left implicit when the reader can guess it (a current event everyone knows, the author's obvious trade); do not force an explicit why. Never make the author's product or offer the why of the post ("I shipped this in my tool", "I can help"). A raw calculation or a hard figure can stand in for the why; then do not ask. This is a default to test; the author's private playbook overrides it when it states otherwise.

## Tense and who acts

Tell what happened. Leave the lesson implicit when the action already shows it. When the material holds a real event, open on it and narrate the action as if it were happening now: in French, in the passé composé (the tense built on the present, the equivalent of the English present perfect "I have commented") or the narrative present. Write « J'ai commenté le post d'un prospect. Il a répondu. On a continué en message. » rather than « J'avais commenté… Il avait répondu… On avait continué… ». Avoid the plus-que-parfait (the past perfect, « j'avais commenté ») and the passé simple for the action; keep the imparfait for the setting and habits only (« je découvrais leurs posts 3 jours plus tard »). `scripts/check_post.py` flags plus-que-parfait and passé simple action verbs. Then draw the lesson in the present. Let a real person act in the text: the author or someone else (a client, a colleague, a company), doing concrete things; by default, prefer someone else when the material offers one. Turn a generic "we" or "people" into the author's own facts only when the material supplies them; otherwise keep it general, never invent a memory. Avoid an abstract argument that gives the reader advice ("you must...", "stop doing..."); putting the reader in a situation ("You walk into a store...") remains fine. A raw calculation can stay abstract. This is a default to test; the author's private playbook overrides it when it states otherwise.

## The emotion at the centre

A post the reader feels gets read; a post that only explains, lists or reassures does not. Write in the brief, on its own line, the target emotion the reader should feel (for example anger at an unfairness, recognition, relief, pride, fear of a loss) and, when there is one, who or what stands opposite (a person, a camp, a belief). The emotion comes from the facts the material holds (a scene, a line someone said, a figure, a loss), never from announcing it, never from an invented fact or feeling. It can be carried by the text or by the image. Generic hope or motivation ("you can do it", "keep going") is, by default, a weak emotion. A post whose emotion is absent or weak is not ready: say so before showing it and ask the author for the moment that made them feel something, rather than filling the gap. Emotion does not save a post about the author's own tool or a post with an external link: say so when the post is one, instead of promising that more emotion will lift it.

Read the author's private writing playbook when it exists for the emotional mechanisms confirmed for this author (which emotions, which oppositions, which scenes worked), and pick 2 to 4 of the author's own validated posts that use the same mechanism as examples: borrow their mechanics (where the emotion sits, what stands opposite, how the scene is cut), never their wording. The weak emotions and the tool or link warning above are defaults to test: when the playbook confirms otherwise for this author, it overrides them. A missing playbook is normal: use the defaults above.

## Find the angle

The same material can hold several posts. Before the story of a new full post, when no angle is chosen yet, find the angle: what the post is really about, the discussion it opens, not a punchline to engineer. Two angles are distinct only if the post would open a different discussion, even with the same ending; telling the same point another way (form, voice, a joke) is not an angle, it belongs to the form and voice steps. Load linkedin-angle-finder in its `routed` mode (sibling path `../linkedin-angle-finder/SKILL.md` first, `flow.py start routed` in its folder), passing the material with its provenance and every choice already made: it proposes 5 to 6 distinct angles with their target emotion, open question and reader action, the author chooses, and it hands the angle brief back here. Record the author's choice in this flow too (`flow.py author`) and quote it at the `angle` step (`--answer`). If the skill is missing, say so and offer to install it, or propose 5 to 6 distinct angles here with the same criteria (in a table, the recommended one first, a stance the author has not confirmed marked "to validate", emotion only from facts in the material) and ask the choice with the native question tool. Skip this step, quoting the author's words, when the author already chose the angle or the story (in the request or a topic brief they picked).

## Find the story

**Tell what happens directly.** A request for a story means following the situation, not inventing a plot. Start with the first relevant action. What happens next, and why? Follow what people actually do, decide or discover. Stop when the action speaks for itself. Do not work backwards from a message or add a character, question, conflict, twist, moral or punchline to deliver it. This takes priority over form templates, playbook patterns and suspense cues, including in adaptive briefs.

A story request alone does not authorize fiction. Keep real accounts factual. If the author chose an illustration, mark it as such (a short label outside the draft is enough when the text itself is unambiguously hypothetical). No compulsory “Imagine” or “Suppose”. Never pass off a fictional exchange as testimony.

Before writing a new post or rewriting a weak one, state the story in one sentence: who does what, in which situation and what follows. For a new full post, state the story for the chosen angle: propose 1 to 3 stories the material actually supports for that angle, never the same point told differently, and mark the recommended one. An opinion can be a story too when someone or something stands opposite it: a line someone says, a belief, a number everyone trusts. Skip this step for a narrow edit or when the user already chose the story.

## Choose the form

Keep the author's voice whatever the structure. Choose the form that best fits the concrete material in this post. Don't reuse a familiar structure by reflex or switch forms just for variety. Recommend dialogue again if the exchange itself makes the point, even if the previous post used dialogue. Never invent quotes.

Offer a story with a late reveal as a form to test when the supplied material already contains a concrete result or human consequence worth saving for the ending. A short teaser can make the opening's question precise, with or without parentheses; parentheses are optional, not part of the form. If there is no distinct payoff, give the result upfront rather than manufacturing suspense.

The form is how the story is told; it serves the story, never the reverse. Show 3 to 5 forms from [the form catalogue](references/forms.md) that fit the recommended story, then say in one line which one you would use and why. Make what carries the story visible: time becomes timestamps, an exchange becomes lines of dialogue, a number becomes a calculation.

Read the author's private writing playbook if available (`~/.config/barakasocial/writing-playbook.md` by default, or the path the user chose; never package or publish it). Prefer forms and topics it marks as confirmed by the author's results, and mention its warnings when the post runs into one (for example a topic that consistently underperforms for this author). Treat hypotheses as hints, not rules. Suggest a form marked "to test" only when it fits the material. A missing playbook is normal: use the catalogue alone.

## Choose the voice and compare versions

There are many ways to tell the same story. Before writing, state the chosen angle and its open question, the why (said or implicit), who speaks (the author's posture, based on true facts), to whom, the target emotion and who or what stands opposite when there is one, the goal and lever, and, only when one exists, why now (a current fact, date or trigger, sourced or supplied, never invented; optional, never required or asked for), each on its own line so the user can check them at a glance. If the subject rests on a scene the author has not confirmed, or feels thin, search for real, sourced material first (public incidents, studies, the author's own published posts) and show it in a short table (fact, source and date, possible angle) for the user to pick before writing. Then write the chosen count (one post, or the requested number of versions; three when versions are requested without a count), each version in a different voice from [the voice catalogue](references/voices.md), and show them side by side as separate copyable blocks, each labelled with its voice and one line on what it changes. Under the versions, show the reader grid the review returned (one row per version: emotion, understood in 1 second, holds reading, share, comment, opposing opinion, each ✅, ⚠️ or ❌ with a few words), so the author chooses knowing what each version delivers. A version with a required ❌ is fixed before showing, or shown marked to strengthen with what is missing (a face, the author's own line, a later answer). Prefer voices the author's playbook supports. If the user brings a reference author, borrow their mechanics, not their persona.

## Takeaway line

Once a version is chosen, flag in one line when it holds no line the reader can take away and quote out of context, in the middle or at the end (an opening line does not count). Suggest linkedin-takeaway-line for that step and do not add such a line yourself.

After the versions, always offer the exits: choose one, combine (for example this opening with that ending), modify a version, more versions in other voices, back to the story or form, or stop. Not choosing means none fits. Never re-propose a rejected version. When the client can render a richer view (cards, an HTML preview), use it; otherwise use numbered blocks.

By default, let the user pick: first the angle, then the story, then the form, using the native question tool actually available and permitted (`AskUserQuestion` in Claude Code; `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question and numbered options repeated in the final message; `clarify` in Hermes; another client's exposed choice tool; otherwise one short numbered question in chat). Put the recommended option first, wait for the answer, and do not ask again for something already chosen. An asynchronous tool returning, a preselected option or silence is not a choice. Only when the author literally asks you to decide in their place ("choose for me", "decide"), take the recommended angle, story and form, quote that request with `--answer` and say so in one line. Asking for versions or a count is not such a request. The user can redirect the story, form, opening or text afterwards; rewrite from the point they change.

## Choose the opening

**What shows before "see more".** Aim for an opening that fits in about 3 visible lines, blank lines included: one sentence that wraps or up to 3 short lines kept together, then a blank line. Without an image, more text may show: keep the essential in those 3 lines anyway. LinkedIn publishes no threshold and the display varies: call it an estimate, never a rule of the network. Run `scripts/check_post.py --hook` to see the visible part on phone and desktop. Shorten without removing a fact the reader needs, and leave the author's validated lines as they are unless they agree.

**LinkedIn only.** These rules and estimates are for LinkedIn. When the target is Facebook, Instagram or another network, say in one line that this skill is not adapted to it, before writing or judging, and never present the result as adapted. When the destination is unknown, assume LinkedIn.

Keep an opening the user has already selected. If its promise requires a missing fact, flag the conflict instead of silently changing the choice or inventing the fact.

Otherwise, write the opening yourself, directly from the material, as part of the writing step: no separate hook skill, no hidden selection among unshown candidates. Choose a concrete scene, contrast, consequence, opinion, or useful question already supported by the material, rather than vague suspense. Give each version its own distinct opening where the facts allow it, and adapt each body and ending to its opening.

## Write

1. Preserve the author's point and chosen opening. Make the reader's stake tangible through available people, actions, decisions, and concrete details. Let a real scene unfold before explaining it when a story fits; an opinion, resource, direct offer, or demonstration need not become a fabricated anecdote. A detail that makes something matter is more useful than announcing the emotion the reader should feel. Do not add unsupported dialogue, intentions, inner feelings, or a resolution to an account presented as real. Explicitly requested fiction or illustration stays recognizable as such.
2. Make each paragraph advance the story or argument with an event, explanation, consequence, or decision. Connect ideas naturally, vary sentence lengths, and avoid a slogan on every line. Do not impose a fixed length or stretch a post to chase reading time.
3. Write against the reader grid from the brief, in every version, not only at review: the target emotion carried by something the reader can see (a person who acts, a precise figure, a line someone said; a group named in general stays abstract, so use one person when the material or a sourced account offers one); the next relevant action, consequence or piece of evidence; the reader action the brief targets built into the content (a recipient to share with, a real trade-off to comment on, a position someone can reasonably contest).
4. Make each block understood on first reading: who does what and what it changes, with no re-reading and no ambiguous wording ("at the same price" can mean the day rate or the total). Never delay an answer to create suspense. A direct answer can open the post if the rest adds something.
5. **Read the opening and the paragraph that follows it together.** When the post rests on a discovery (a surprising behaviour, a reveal, a why), check where the reader discovers each thing. The opening gives what opens the question, often the surprising fact alone. The next paragraph starts to answer it with something the opening did not say (the cause, the context), and each later passage adds an explanation, a proof or a consequence the reader did not have yet; a passage that repeats the opening in other words brings nothing. Do not pack the surprising fact, its cause and what the person does about it into the opening: the rest is then left with nothing to discover. For example, « Elle a refusé l'augmentation. » is enough to open the question; why, and what she asked for instead, come next. An opening may give the result upfront when the rest brings an explanation, a proof or a consequence worth reading. When a fix (for example the priority fix of linkedin-post-compare-top) moves the stake up, move up only what opens the question and keep the cause and the consequences further down, following the discovery path the fix names.
6. Deliver what the opening invites the reader to discover. End with an earned observation, consequence, or change of perspective. Include a question or call to action only when requested or genuinely useful, using only supplied destinations and offers. No automatic promotion or BarakaSocial signature.
7. Read the whole post for fidelity, chronology, voice, transitions, repetition, and the opening's promise. When a brief includes an editorial question, check that the post contributes the supported answer or clarifies the alternatives and limits. Do not force that question into the visible text or invent a resolution. Fix specific weaknesses without repeatedly generating more versions.

**Layout (default layout, adjusted by the author's playbook or preferences when they state another one):** go to the line after each sentence; at most two short linked sentences on one line, never three; short lines that read at a glance on a phone. Air the text: a blank line between most sentences, so each fact or idea stands alone; a block of 2 or 3 short lines without a blank line stays fine for a hook pair, a rhythm ("Il analyse... Il observe... Il sélectionne...") or a list. Example: "Camille a perdu son plus gros client un lundi. / Le vendredi, elle en signait deux." as a two-line hook, then each following fact on its own paragraph. `scripts/check_post.py` flags three sentences or more on one line and very long lines: fix them before showing. When the author's private layout catalogue exists (`~/.config/barakasocial/layout-catalogue.md`, or the path the playbook gives; never package or publish it), lay out each case (hook, list, dialogue, calculation, rhythm, news with a source, ending, offer and link) the way its examples do.

Let the requested reader response shape the content, not just its closing line: saving needs reusable substance, sharing needs a recognizable recipient or use, debate needs a real trade-off, and an inquiry needs a relevant next step. Do not force a question, checklist, opposing camp, or commercial pivot. Preserve uncertainty that affects the meaning; keep editorial commentary outside the copyable post. For campaign posts, retain distinct roles without repeating the same argument under different hooks or inventing urgency, proof, prices, or destinations.

Write in the language of the request unless the user explicitly chooses another. Prefer natural, active narration; in French, tell the action in the passé composé or the narrative present, never the plus-que-parfait or the passé simple (see "Tense and who acts"). Preserve intentional literary effects and exact quotations. When the author asks for code-style quotation around an interface label, preserve literal backticks in the copyable text rather than converting them to French guillemets or changing unrelated quotes, and say once that LinkedIn renders no markdown so the backticks show as typed; if the author then drops them, use straight double quotes like the post's other quotations. Use digits for quantities (2 calls, 6 months), preserving articles such as un client and explicit author preferences. In French, use straight apostrophes, no em dashes, and no comma before et or ou.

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

Follow [the shared process](references/process.md). Every run, including after a targeted fix or a verdict on a finished post, ends in this order, one question block per decision, recommended option first, waiting for each answer:

1. **Before saving** (optional): flag a missing takeaway line in one line, then offer to save, adjust again, add a takeaway line (linkedin-takeaway-line) or run the official analysis (linkedin-post-analyzer). A skill picked here runs in its routed mode, with its own flow, and hands the post back without asking to save; this skill then continues.
2. **Save**: save the chosen version as a draft in BarakaSocial when a connector is available, only after a fresh, explicit yes to that question; update an existing draft instead of creating a second one. Ask save in its own card, never bundled with the image question: the author tends to answer only one block, and `flow.py` rejects an image answer given before the image step opened, so both questions get asked twice. Without a connector, give the text and say nothing was saved.
3. **Image or stop**: once the save step is done (saved or refused), always ask whether to find an image (linkedin-image-finder, passing the post, the choices made and the draft id so the image goes on that draft) or stop.
4. **Next steps**: 2 to 4 options plus "stop here": first comment (linkedin-comment-writer, routed), official analysis when not done yet, takeaway line when flagged and not done. When a called skill hands back, ask the remaining options again.

Post to strengthen: targeted fix, or back to the angle, story, form or voice. When the user picks a step, load that skill and pass the post and the choices already made.
