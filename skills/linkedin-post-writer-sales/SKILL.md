---
name: linkedin-post-writer-sales
description: Write a LinkedIn sales or opportunity post in 5 beats (a real human story in tension the target reader recognizes, why it is told and what it cost, the turn and the before/after transformation, true proof, the offer with its price and link), from the author's profile and material. Proposes human stories and forms to pick, then 3 versions in different voices. Never invents a person, a result, a price or a link. Use when a post must sell an offer or generate opportunities; linkedin-post-writer routes here.
metadata:
  version: "0.1.0-preview.21"
  author: BarakaSocial
---

# LinkedIn Post Writer Sales

A sales post makes the target reader think "that's me", shows them a change they can picture for themselves, proves it with true results, then names the offer that produces it. It stays useful to a reader who never buys. Respond in the user's language.

This skill is a specialist of linkedin-post-writer, which routes sales and opportunity posts here. It can also be used alone.

## Personalization

Read [shared personalization](references/personalization.md) and [the shared profile schema](references/profile-schema.md) to reuse the author profile: `audience` and `editorial.reader_world` (the target and their stakes: money, time, risk), `editorial.proof` (true results with their source), `editorial.offers` (name, description, buyer, problem, url), `identity` and `voice`. Configuration is optional. This preview has no automatic update check.

Read the author's private writing playbook if available (`~/.config/barakasocial/writing-playbook.md` by default, or the path the user chose; never package or publish it). Look for its lines about sales posts, offers, links, promotion and the author's product posts. Treat each line as a hypothesis with its evidence: say in one line whether it is confirmed for this author, still to test or dropped, and let it weigh on the stories, forms and voices you recommend. A missing playbook is normal: use the defaults below.

## Input

Reuse everything already supplied or passed by the calling skill: material, topic brief, offer, objective, chosen story, form, voice, opening, link placement. When routed from linkedin-post-writer or linkedin-topic-finder, do not ask again for a choice already made; start at the first open step below. A narrow edit of an existing sales post stays a narrow edit.

When the user supplies a finished sales post and asks for a verdict, use the 5 beats below as the criteria table (one row per beat, the quoted line concerned, present / weak / missing), then the single most useful fix. Rewrite nothing until the user picks.

## The 5 beats (mandatory structure)

Every sales post follows these 5 beats, in this order. Their length and form vary; none is skipped.

1. **Human story in tension.** A person the reader recognizes, caught in a negative or tense moment ("I spent months on LinkedIn for 0 clients"). That person is the author (human story = me) or someone else who is REAL (a client, a peer) and agreed to be told. Never an invented person presented as real. The situation is the target's own (the profile's `audience` and `reader_world`): the reader must think "that's me". A composite or illustrative character is allowed only when the post says so plainly.
2. **The why.** Why the author tells this story: what it really cost (money, time, family, risk) and how it connects to the target's stake. Concrete, with the author's true figures or details, never an announced emotion. The why is the scene (the author or someone in tension, lived, seen or heard), never the product: the product only appears at the offer. Never invent the scene.
3. **The turn and the transformation.** What changed, shown as a before and after the reader can picture and project into: the same day, week or number, before and after. The reader must be able to see themselves in the "after".
4. **The proof.** True results, from `editorial.proof` (only `reported` entries; an `inferred` entry is a candidate to confirm) or supplied by the author with their source. Never invented, never rounded up. When a figure looks doubtful, inconsistent with another one or unsourced, stop and check it with the author before using it.
5. **The offer.** What the author built for this problem, its price and its link, from `editorial.offers` or supplied by the author. Never invent a price, a link, a discount, a deadline or a testimonial; when one is missing, ask for it (or write the post with a visible placeholder such as `[price]` the author must fill, and list it). The link goes in the post body by default, or in the first comment if the author prefers. Tell the author ONCE per conversation that an external link can reduce reach and that a sales post is judged on sign-ups or requests, not impressions.

The post must stay useful to a reader who never buys: the story, the cost and the turn carry something they can keep. Do not open on the product, the author's credentials or a price.

## 1. Profile sections needed

An opportunity post needs the sections who_i_am, target, proof and offer (see "Objectives and required sections" in the schema). Check target, proof and offer first: they decide whether the reader recognizes themselves, whether the results are true and what is sold. When one is missing or partial, apply the just-in-time rule of [the shared process](references/process.md) ("Missing profile section"): offer to fill that section now in this chat with linkedin-onboarding (that section only, 3 questions at most, written after explicit agreement) or to continue without it, then resume here exactly where you stopped. Continuing without proof means no figures; continuing without an offer means placeholders for the offer, price and link.

## 0. Offer sheet, angle and type

**Offer sheet.** A sales post starts from a sheet of the offer, given once and reused: promise, transformation (from → to), for whom and not for whom, unique mechanism, price and link, main problems (with sub-problems), objections (with the beliefs behind them), triggers (the event that makes the reader act, and its emotion), desires (expressed and real), social proof (with its source), usage figures (sign-ups, active users, ratings, with their source), the customers' own words (short quotes, first name by default), alternatives (what the target does today without the offer), risk reversal (free plan, trial, cancel anytime: only what is true), behind the scenes (the product's true figures, decisions, mistakes) and novelties (a real new feature or launch, with its date).

Each block opens post types; say which ones a missing block blocks, in a short table, before proposing angles (no social proof: no customer case; no behind-the-scenes figures: no behind-the-scenes post; no novelty: no announcement). Read it from the profile (`editorial.offers`, extra fields kept as unknown fields) or from what the author supplies. When fields are missing, pre-fill what the author's site, posts or playbook state (marked inferred, with source) and ask only for the rest. Check the sheet for contradictions (two prices, two promises, two targets) and resolve them with the author before writing. A social proof without a verifiable source or the person's agreement is a candidate, not a fact.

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

Read the author's playbook for which types work for them and say it in one line. Every type keeps the 5 beats as its spine (some lighter: a calculation's "human story" can be the reader's own situation, marked as such), and always ends with the offer, its price and its link. Ask angle and type in one call, one block each.

**Tense and who acts, in every type.** A real person acts in the post (the author or someone real), the story is told in the past tense when it is a lived event, and the lesson is drawn in the present. The reader may be placed in a situation ("For you if you...", "You open LinkedIn for 5 minutes...") but never receives abstract advice ("Stop scrolling", "You must comment"), even in the PAS and Objection types. The Calculation type keeps its exception: a raw calculation may stay abstract.

## 2. Human stories

Propose 2 or 3 human stories the material actually supports, as a table, recommended first:

| # | Person (author or real person, with agreement) | Tension (the negative moment) | Transformation (before → after) | Proof available | To confirm |
| --- | --- | --- | --- | --- | --- |

Each row says which target situation the reader will recognize. Put in "To confirm" every fact the story needs and the material does not hold (a date, a figure, the other person's agreement). Never fill a cell with an invented fact. If the material supports no human story in tension, say so and ask one focused question (a moment when the author or a client lived the target's problem), rather than inventing one.

Let the user choose with the native question tool actually available and permitted (`AskUserQuestion` in Claude Code; `request_user_input_async` or `request_user_input` in Codex when permitted; `clarify` in Hermes; another client's exposed choice tool; otherwise one short numbered question in chat). Recommended option first, with its reason in one line. Always offer: choose one, more stories, my own story, stop. Silence, a preselected option or an asynchronous tool returning is not a choice.

## 2b. Collect the material (interview)

Once the human story is chosen, and before choosing a form, collect what the post needs in one call to the native question tool: one question block per beat that is not already covered by the profile, the conversation or the material, 5 questions at most. Pre-fill each block with what is already known (marked inferred, with its source) as the first choices, and always accept a free answer.

| Beat | What to ask |
| --- | --- |
| 1. Tension | The exact moment: when, where, what the author saw or did, a line someone said (real words). When the material holds no scene, ask "What made you think of this? Did you live it, see it or hear it?" with a "none, write without it" option |
| 2. Why | What it cost: hours, money, missed clients, family time; why tell it now only if a current fact exists (optional, never required) |
| 3. Turn | The trigger (what made them change) and what they did differently, concretely |
| 4. Proof | The results with their figure, date and source; what may be said publicly |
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

These forms are a starting set, not a closed list. Prefer forms the author's playbook supports. Ask with the native question tool, with the same exits (choose, others, back to the stories, stop).

## 4. Brief and 3 versions

Before writing, show the brief, each item on its own line so the user checks it at a glance: the why (the scene, said or implicit), who speaks (posture, based on true facts), to whom (the target), the human story, the offer with its price and link (or what is missing), link placement (body or first comment), and, only when one exists, why now (a current fact, date or trigger, sourced or supplied, never invented; optional).

Then write 3 versions by default (or the requested count), each in a different voice from [the voice catalogue](references/voices.md) that fits a sales post (for example confidant, I in the scene, practitioner, mirror), and show them side by side as separate copyable blocks, each labelled with its voice and one line on what it changes. Each version holds the 5 beats in order. Keep the author's facts, words and figures; use digits for quantities. In French, use straight apostrophes, no em dashes, no comma before et, ou, ni, mais, donc, or, car.

After the versions, list **the facts to confirm** (any figure, date, quote, person's agreement, price or link the author has not confirmed in this conversation), then offer the exits: choose one, combine (this opening with that offer), modify a version, other voices, back to the story or form, stop. Never re-propose a rejected version.

## Series of sales posts

For several sales posts (a launch, a campaign), write one post at a time and wait for the choice before the next. Vary the human stories and the proofs between posts: never reuse the same person, tension or figure twice in a row, and say which story and proof the previous posts already used.

## Boundaries

Never present an invented person, testimonial, result, figure, price, link, emotion or event as real. Never imitate a reference author's persona. No promise of reach, sales or sign-ups. This skill does not schedule or publish. It does not save a draft or attach media without the user's explicit agreement; saving is the save step of the shared process.

## End of writing: save, then image

When the versions are written and checked, close in this order, one question at a time, with the native question tool:

1. **Save?** Offer to save the versions as drafts in BarakaSocial when a connector is available: all versions (recommended when the author wants to compare them later), only the chosen one, or none. On agreement, save without a date and say which draft holds which version. Without a connector, hand over the texts and say nothing was saved.
2. **Image?** Then ask whether to find and attach an image. No: stop here. Yes: run linkedin-image-finder with the post (the chosen version) and every choice already made; once the image passes its check, attach it to that draft through the connector's upload, confirmed by the author.

Campaigns, dates and scheduling are not part of this flow: the author handles them, or asks for them explicitly.

## Next step

Follow [the shared process](references/process.md). At the end of each run, propose 2 to 4 next steps in one question, recommended first, plus "stop here", and wait for the choice: find an image (linkedin-image-finder), official analysis (linkedin-post-analyzer), save the post as a draft in BarakaSocial when a connector is available (explicit agreement, no date), the next sales post of the series. When routed from linkedin-post-writer, these steps replace the writer's own next-step question. When the user picks a step, load that skill and pass the post and the choices already made.
