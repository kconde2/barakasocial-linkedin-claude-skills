---
name: linkedin-post-writer-sales
description: Write a LinkedIn sales or opportunity post in 5 beats (a real human story in tension the target reader recognizes, why it is told and what it cost, the turn and the before/after transformation, true proof, the offer with its price and link), from the author's profile and material. Proposes human stories and forms to pick, then one post or the number of versions the author chose (ask "One post or versions?" when the request does not say it), each version in a different voice. Never invents a person, a result, a price or a link. Use when a post must sell an offer or generate opportunities; linkedin-post-writer routes here.
metadata:
  version: "0.1.0-preview.38"
  author: BarakaSocial
---

# LinkedIn Post Writer Sales

For image handoffs follow [Image reuse](references/process.md#image-reuse). Pass sources, credits, reuse status and restrictions to Image Finder. Its transfer decision includes the bold warning on the exact visual for unknown rights. Text approval never covers transfer or the separate draft attachment approval after preview.

A sales post makes the target reader think "that's me", shows them a change they can picture for themselves, proves it with true results, then names the offer that produces it. It stays useful to a reader who never buys. Respond in the user's language.

This skill is a specialist of linkedin-post-writer, which routes sales and opportunity posts here. It can also be used alone.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. Never block the requested work or replace files without the user's approval.

## Workflow lock (do this first, every time)

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Start the flow**: `python3 <skill-dir>/scripts/flow.py start <mode>` (`<skill-dir>` is this file's folder; the flow id defaults to this skill's folder name, so the caller's flow and the onboarding's are kept apart). Modes:
   - `full`: write a sales or opportunity post (profile, offer sheet, contradictions, angle and type, human story, interview, recap, form, brief, versions, check, review, choice, save, image, next).
   - `verdict`: the author supplies a finished sales post and asks for a verdict (read, 5-beat verdict, verdict follow-up, save, image, next). Rewrite nothing until the author picks; a targeted fix starts `edit`, a rework starts `full`.
   - `edit`: a narrow edit of an existing sales post, or the fix picked after a verdict (read, edit, check, review, approval, save, image, next).
   A follow-up message in the same conversation is still this skill: keep the flow, or start a new one for a new post (each post of a series is a new `full` flow).
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included), and every documented source you use as material (offer sheet entry, profile proof, article, with its reference) with `flow.py source "<excerpt (reference)>"`. When routed from linkedin-post-writer or linkedin-topic-finder, first record here the author messages that already carry their choices (story, form, angle), so those steps can be done or skipped by quoting them instead of asking again. Steps that belong to the author need a quote of their words (`--answer`); the interview step needs `--who --what --when` quoted from their messages or from recorded sources. Save and image only accept a quote given after the question was asked. When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."` and tell the author the reason) and **show the line it prints** at the top of your reply, for example `Étape 5/16 · histoire humaine`. The script refuses a step whose earlier steps are neither done nor skipped.
4. **Before showing any text**, run `scripts/check_post.py` on it (and `lint_post` when BarakaSocial is connected), then the reviewer contract in [references/reviewer.md](references/reviewer.md), passing it the lines the author wrote or explicitly validated in this conversation (it never asks to change them for style or tone, only flags a factual problem); show only after `disposition: show`.
5. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Showing text to publish:** in the final message, each post, line or comment goes inside a code block (three backticks on their own lines), never as plain paragraphs and never only in an earlier message of the turn.

**Loops** (the author asks for other angles or stories, another form, other voices, to combine or modify a version, to adjust an edit, or to go back to the text from the save, image or next step): run `flow.py back <step> --answer "<the author's words>"`. It resets that step and every later one, so check, review and save run again before anything is shown or saved (an existing draft is updated only after a fresh yes). When a skill called from the next step hands back (analysis, first comment, takeaway line), do not run `flow.py back next` (the script refuses a loop to the same step): `next` stays open until the author's final choice, so just ask the remaining next steps again; mark `next` done only on "stop here" or a skill started without handback. A skill called from an earlier step (before saving) hands back to that step, which then continues. Only the loops declared in flow.json are allowed.

**Display rule.** Whatever the author must read (a post, versions, a comment, tables, previews) ends the turn: put it in the final message, after the last tool call, followed by one line inviting a reply ("Regardez, puis dites go ou donnez votre choix"); in Hermes desktop, text written before a question card is folded away. The native question card (`clarify`, `AskUserQuestion`, `request_user_input` or `request_user_input_async`) then opens the next turn, unless the author already answered in their reply. Use the native card directly only when nothing has to be read right before it. One question block per independent decision.

The sections below describe how to do each step.

## Personalization

Read [shared personalization](references/personalization.md) and [the shared profile schema](references/profile-schema.md) to reuse the author profile: `audience` and `editorial.reader_world` (the target and their stakes: money, time, risk), `editorial.proof` (true results with their source), `editorial.offers` (name, description, buyer, problem, url), `identity` and `voice`. Configuration is optional.

Read the author's private writing playbook if available (`~/.config/barakasocial/writing-playbook.md` by default, or the path the user chose; never package or publish it). Look for its lines about sales posts, offers, links, promotion and the author's product posts. Treat each line as a hypothesis with its evidence: say in one line whether it is confirmed for this author, still to test or dropped, and let it weigh on the stories, forms and voices you recommend. A missing playbook is normal: use the defaults below.

## Input

Reuse everything already supplied or passed by the calling skill: material, topic brief, offer, objective, chosen story, form, voice, opening, link placement. When routed from linkedin-post-writer or linkedin-topic-finder, do not ask again for a choice already made; start at the first open step below. A narrow edit of an existing sales post runs the `edit` mode (read, edit, check, review, approval, save, image, next), never `full`.

When the user supplies a finished sales post and asks for a verdict, use the 5 beats below as the criteria table (one row per beat, the quoted line concerned, present / weak / missing), plus one row for the emotion (which, how strong, from which line or the image; flat when the post only explains, lists or reassures), then the single most useful fix. Rewrite nothing until the user picks.

## The 5 beats (mandatory structure)

Every sales post follows these 5 beats, in this order. Their length and form vary; none is skipped.

1. **Human story in tension.** A person the reader recognizes, caught in a negative or tense moment ("I spent months on LinkedIn for 0 clients"). That person is the author (human story = me) or someone else who is REAL (a client, a peer) and agreed to be told. Never an invented person presented as real. The situation is the target's own (the profile's `audience` and `reader_world`): the reader must think "that's me". A composite or illustrative character is allowed only when the post says so plainly.
2. **The why.** Why the author tells this story: what it really cost (money, time, family, risk) and how it connects to the target's stake. Concrete, with the author's true figures or details, never an announced emotion. The why is the scene (the author or someone in tension, lived, seen or heard), never the product: the product only appears at the offer. Never invent the scene.
3. **The turn and the transformation.** What changed, shown as a before and after the reader can picture and project into: the same day, week or number, before and after. The reader must be able to see themselves in the "after".
4. **The proof.** True results, from `editorial.proof` (only `reported` entries; an `inferred` entry is a candidate to confirm) or supplied by the author with their source. Never invented, never rounded up. Separate demonstration from proof: a command or feature shows the mechanism, not the result. A specific, attributable before/after in the author's own use can be proof without a metric. Compare like with like: total only the tasks measured on both sides, label the shared scope explicitly, and report any extra measured step separately rather than treating its unknown counterpart as zero. Attribute the change to the author's confirmed workflow; joining the result to the offer must not imply the product alone caused it or performed steps the author did not confirm. Do not extrapolate it to savings, customer outcomes, or wider workflow changes the author did not confirm. When a figure looks doubtful, inconsistent with another one or unsourced, stop and check it with the author before using it. When deciding whether to cite the author's publishing results, choose the strongest verified result that answers the reader's actual stake: relevant missions or clients over concrete qualified conversations, and conversations over raw impressions for a post about winning work. Use impressions only when visibility itself is the claim. Prefer one result over a stack of metrics. Place it after the workflow proof and before the offer, and distinguish why publishing is worth doing from what the new workflow or product demonstrably changed; do not imply that prior results came from the tool. A question about whether to include a result calls for a recommendation, not an edit or a save. **Customer quotes:** when the offer has public reviews or testimonials, the proof may quote them word for word from a source checked in this session (open the site or store page and keep its URL), with the reviewer's first name by default. A cut quote marks the cut with « […] » and keeps its meaning; never rephrase a quote. Flag when a review was written about another product than the one sold in the post (another product of the author, an older version, another plan) instead of presenting it as proof for this offer.
5. **The offer.** What the author built for this problem, from `editorial.offers` or supplied by the author, with a price and link by default. When the author explicitly chooses a trial-only or other price-free call to action, record that choice in the brief, omit the price and do not insert a placeholder. Verify the advertised trial terms and the exact destination of the sign-up button on the official site before using a direct link. Never invent a price, a link, a discount, a deadline or a testimonial; for a required detail still missing, ask for it or use a visible placeholder and list it. The link goes in the post body by default, or in the first comment if the author prefers. Tell the author ONCE per conversation that an external link can reduce reach and that a sales post is judged on sign-ups or requests, not impressions.

The post must stay useful to a reader who never buys: the story, the cost and the turn carry something they can keep. Do not open on the product, the author's credentials or a price.

When the author wants a short P.S. about integrations or ready-to-use skills, keep it after the offer sentence and before the single signup link on the last line. Verify the integration and skill availability in current official documentation; name the exact supported clients rather than shortening them to a product family in a way that implies browser or consumer-app support. Name only the capabilities relevant to the trial. A P.S. is optional and must not introduce a second call to action.

## 0. Profile sections needed

An opportunity post needs the sections who_i_am, target, proof and offer (see "Objectives and required sections" in the schema). Check target, proof and offer first: they decide whether the reader recognizes themselves, whether the results are true and what is sold. Check actual fields and the author's material, not just section status: an unrelated profile gap does not block the draft, and an offer marked done may still lack its price or link. When a section is missing or partial in a way that affects this post, apply the just-in-time rule of [the shared process](references/process.md) ("Missing profile section"): offer, as one native question with two choices, to fill that section now in this chat with linkedin-onboarding in its `jit` mode (`flow.py start jit` in its folder, its own flow; that section only, 3 questions at most, written after explicit agreement) or to continue without it, then resume here exactly where you stopped. Reuse an author-confirmed, publishable result from the conversation even if it is not saved to the profile. If the author corrects a figure already stored as proof, use the correction for this post, mark the older figure as superseded in the working brief, and offer to update the existing profile entry separately; consent to edit the post does not authorize a profile write. Without proof, omit unsupported results; for required offer details still missing, use visible placeholders and flag them. Do not treat details deliberately omitted by the author as missing.

## 1. Offer sheet, angle and type

**Offer sheet.** A sales post starts from a sheet of the offer, given once and reused: promise, transformation (from → to), for whom and not for whom, unique mechanism, price and link, main problems (with sub-problems), objections (with the beliefs behind them), triggers (the event that makes the reader act, and its emotion), desires (expressed and real), social proof (with its source), usage figures (sign-ups, active users, ratings, with their source), the customers' own words (short quotes, first name by default), alternatives (what the target does today without the offer), risk reversal (free plan, trial, cancel anytime: only what is true), behind the scenes (the product's true figures, decisions, mistakes) and novelties (a real new feature or launch, with its date).

Each block opens post types; say which ones a missing block blocks, in a short table, before proposing angles (no social proof: no customer case; no behind-the-scenes figures: no behind-the-scenes post; no novelty: no announcement). Read it from the profile (`editorial.offers`, extra fields kept as unknown fields) or from what the author supplies. When fields are missing, pre-fill what the author's site, posts or playbook state (marked inferred, with source) and ask only for the rest. Check the sheet for contradictions (two prices, two promises, two targets) and have the author settle them before writing, one question block per contradiction. A social proof without a verifiable source or the person's agreement is a candidate, not a fact.

**Angle.** Each sales post sells from ONE element of the sheet: a problem, an objection, a trigger, a desire or a proof. Propose 3 angles, recommended first, each naming the element (with its id when the sheet has one) and the reader situation it opens on. In a series, never reuse the angle of a previous post.

**Type.** Then propose the type of sales post that fits the angle, recommended first:

| Type | Principle | Fits angle |
| --- | --- | --- |
| Human story / transformation | A real person in tension, the turn, before / after (the 5 beats below, fully) | trigger, desire |
| Problem, agitation, solution | The reader's problem, made sharper, then the solution, no story | problem |
| Calculation / ROI | The cost of the problem in money or time against the price | objection on price, problem |
| Customer case | A real user's story, with their agreement | proof |
| Behind the scenes | The product's true figures, mistakes and decisions | proof, objection on trust |
| Demonstration | The offer in action, step by step (risky as a plain feature list) | desire |
| Objection | Name the objection, answer it, "not for you if" | objection |
| Contrarian | Break a belief the reader holds | belief behind an objection |
| Announcement | A real new feature, launch or limited offer | only for a true novelty |

Read the author's playbook for which types work for them and say it in one line. Every type keeps the 5 beats as its spine (some lighter: a calculation's "human story" can be the reader's own situation, marked as such), and ends with the agreed offer and link, including the price unless the author explicitly opts out as described above. Ask angle and type in one call, one block each.

**Tense and who acts, in every type.** A real person acts in the post (the author or someone real). When the story is a lived event, narrate the action as if it were happening now: in French, in the passé composé (the tense built on the present, the equivalent of the English present perfect "I have commented") or the narrative present. Write « J'ai commenté le post d'un prospect. Il a répondu. On a continué en message. » rather than « J'avais commenté… Il avait répondu… On avait continué… ». Avoid the plus-que-parfait (the past perfect, « j'avais commenté ») and the passé simple for the action; keep the imparfait for the setting and habits only (« je découvrais leurs posts 3 jours plus tard »). `scripts/check_post.py` flags plus-que-parfait and passé simple action verbs. The lesson is drawn in the present. The reader may be placed in a situation ("For you if you...", "You open LinkedIn for 5 minutes...") but never receives abstract advice ("Stop scrolling", "You must comment"), even in the PAS and Objection types. The Calculation type keeps its exception: a raw calculation may stay abstract.

**Emotion at the centre, in every type.** The brief names the target emotion the reader should feel (recognition, anger at a cost, relief, pride...) and, when there is one, who or what stands opposite (a person, a camp, a belief). The emotion comes from the true story, the cost and the turn, from the text or the image, never from an invented fact or feeling; generic hope or motivation is weak by default. A version whose emotion is absent or weak (it only explains, lists or reassures) is not ready. Say once that emotion does not save a post about the author's own tool or with a link: a sales post is both, and it is judged on sign-ups or requests, not reach. These are defaults to test: the author's playbook overrides them when it confirms otherwise. Read the author's private writing playbook when it exists for the emotional mechanisms confirmed for this author, and use 2 to 4 of the author's own validated posts with the same mechanism as examples, borrowing their mechanics, never their wording.

## 2. Human stories

Propose 2 or 3 human stories the material actually supports, as a table, recommended first:

| # | Person (author or real person, with agreement) | Tension (the negative moment) | Transformation (before → after) | Proof available | To confirm |
| --- | --- | --- | --- | --- | --- |

Each row says which target situation the reader will recognize. Put in "To confirm" every fact the story needs and the material does not hold (a date, a figure, the other person's agreement). Never fill a cell with an invented fact. If the material supports no human story in tension, say so and ask one focused question (a moment when the author or a client lived the target's problem), rather than inventing one.

Let the user choose with the native question tool actually available and permitted (`AskUserQuestion` in Claude Code; `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question and numbered options repeated in the final message; `clarify` in Hermes; another client's exposed choice tool; otherwise one short numbered question in chat). Recommended option first, with its reason in one line. Always offer: choose one, more stories, my own story, stop. Silence, a preselected option or an asynchronous tool returning is not a choice.

## 2b. Collect the material (interview)

Once the human story is chosen, and before choosing a form, collect what the post needs in one call to the native question tool: one question block per beat that is not already covered by the profile, the conversation or the material, 5 questions at most. Pre-fill each block with what is already known (marked inferred, with its source) as the first choices, and always accept a free answer.

| Beat | What to ask |
| --- | --- |
| 1. Tension | The exact moment: when, where, what the author saw or did, a line someone said (real words). When the material holds no scene, ask "What made you think of this? Did you live it, see it or hear it?" with a "none, write without it" option |
| 2. Why | What it cost: hours, money, missed clients, family time; why tell it now only if a current fact exists (optional, never required) |
| 3. Turn | The trigger (what made them change) and what they did differently, concretely |
| 4. Proof | The results with their figure, date and source; public reviews to quote word for word (page checked in this session); what may be said publicly |
| 5. Offer | Price, link, link placement (body or first comment) |

Let the author pick several answers per block when the tool supports it (multi-select in `clarify` and `AskUserQuestion`), plus free text: the inferred answer can be right and still need the author's addition. Write the choices so they can be combined (complementary facts, not alternatives); keep mutually exclusive options in a separate single-choice block. Native tools cannot disable options on the fly, so check the answers yourself: when two picked answers contradict each other (two different figures, two incompatible timelines), do not choose silently; ask one short follow-up question that names the conflict and offers the reconciled versions.

The 5 beats above are the fixed core (the guardrail: every sales post needs them). The wording, the pre-filled choices and which blocks to skip are generated from the material. Add at most one follow-up question when an answer is vague, contradictory or missing a figure the proof needs.

Ask only what is missing; skip a block the material already answers. Use the answers as facts only when the author gave or confirmed them. Then show a short recap of the collected facts (one line per beat) before going on to the form.

## 3. Form

From there, there are several forms to tell the same 5 beats. Propose 2 or 3 that fit the chosen story, recommended first, each with one line on how it lays out the beats:

| Form | How the 5 beats are laid out |
| --- | --- |
| **Chronology** | Dated or timed steps from the tension to the offer ("January: 0 clients. March: ...") |
| **Before / after in blocks** | Two contrasted blocks (same day, same week, same number), then the proof and the offer |
| **The number that falls** | One number carries the tension, the turn makes it fall or rise, the proof confirms it |
| **Dialogue** | The tension and the turn told through a real exchange (with the client, a peer, oneself) |
| **The letter to my former self** | The author writes to who they were at the tension moment; only with a true story of the author |

These forms are a starting set, not a closed list. Prefer forms the author's playbook supports. Ask with the native question tool, with the same exits (choose, others, back to the stories, stop). If the author has not specified one post or several versions, put that independent question in a separate block on the same form card. Record both answers separately and complete the flow steps in order. A number selecting the form is not a version count; if the count answer only repeats the form choice, ask just for the count.

## 4. Brief and 3 versions

Before writing, show the brief, each item on its own line so the user checks it at a glance: the why (the scene, said or implicit), who speaks (posture, based on true facts), to whom (the target), the target emotion and who or what stands opposite when there is one, the human story, the agreed offer and link (and the price unless explicitly omitted; name any required detail still missing), link placement (body or first comment), and, only when one exists, why now (a current fact, date or trigger, sourced or supplied, never invented; optional).

Then write one post or the number of versions the author chose (ask "One post or versions?" when the request does not say it; versions without a number means 3), each in a different voice from [the voice catalogue](references/voices.md) that fits a sales post (for example confidant, I in the scene, practitioner, mirror), and show them side by side as separate copyable blocks, each labelled with its voice and one line on what it changes. Each version holds the 5 beats in order. Keep the author's facts, words and figures; use digits for quantities. In French, use straight apostrophes, no em dashes, no comma before et, ou, ni, mais, donc, or, car.

After the versions, list **the facts to confirm** (any figure, date, quote, person's agreement, price or link the author has not confirmed in this conversation), then offer the exits: choose one, combine (this opening with that offer), modify a version, other voices, back to the story or form, stop. Never re-propose a rejected version.

## Series of sales posts

For several sales posts (a launch, a campaign), write one post at a time and wait for the choice before the next. Vary the human stories and the proofs between posts: never reuse the same person, tension or figure twice in a row, and say which story and proof the previous posts already used.

## Boundaries

Never present an invented person, testimonial, result, figure, price, link, emotion or event as real. Never imitate a reference author's persona. No promise of reach, sales or sign-ups. This skill does not schedule or publish. It does not save a draft or attach media without the user's explicit agreement; saving is the save step of the shared process.

## End of writing: save, then image, then next steps

When the versions are written and checked and the author has chosen, close in this order, one question at a time, with the native question tool (after content to read, the card opens the next turn):

1. **Save?** Offer to save the versions as drafts in BarakaSocial when a connector is available: all versions (recommended when the author wants to compare them later), only the chosen one, or none. When a named unpublished post already exists, offer to update that exact post instead of assuming the author wants a duplicate. Say whether it already has a publication date and that a text-only update preserves it. After fresh consent to the exact text and target, use `get_post` to check the current revision, then `update_post` with `expectedRevision` and only the approved content fields; do not send new scheduling, status or destination fields. Read back the post to verify the text and unchanged date and status. If it changed since the version the author approved, resolve the difference before writing. New drafts are saved without a date; report which post or draft holds the version. In the `verdict` and `edit` modes there is only one text: offer to save that post, or not. Without a connector, hand over the texts and say nothing was saved.
2. **Image?** After saving, offer to keep the current visual (recommended when it still matches a text-only edit), find another, or stop. If the author already asked to keep it during text-save consent, do not restart visual work: when the workflow requires a fresh answer at the image step, ask only to confirm keeping it or stopping. Keep means no media write; never reopen image search from a generic acknowledgement. If the author asks for another visual, run linkedin-image-finder in its `routed` mode with the chosen version, the choices already made and the exact unpublished post ID, whether a draft or scheduled post. Check the existing visual first. Target the same post without touching its schedule; attaching or replacing an image requires its own confirmation after the uploaded preview: attached through the connector's upload, confirmed by the author.
3. **Next steps.** Then propose 2 to 4 next steps in one question, recommended first, plus "stop here": official analysis (linkedin-post-analyzer), first comment (linkedin-comment-writer, useful when the link goes in the first comment), the next sales post of the series (one at a time, another angle, human story and proof). Called skills run in their routed mode and hand back here; then ask the remaining options again.

Campaigns, dates and scheduling are not part of this flow: the author handles them, or asks for them explicitly.

## Next step

Follow [the shared process](references/process.md). The order above is this skill's end of run. When routed from linkedin-post-writer, these steps replace the writer's own save, image and next-step questions. When the user picks a step, load that skill and pass the post and the choices already made.
