---
name: linkedin-hook-generator
description: Generate or improve LinkedIn opening lines from a finished post. Judge whether the post is strong enough, ask how many hooks and which types, rank them, then graft the chosen one onto the post. Use for hook requests, not full-post writing.
metadata:
  version: "0.1.0-preview.40"
  author: BarakaSocial
---

# LinkedIn Hook Generator

For image handoffs follow [Image reuse](references/process.md#image-reuse). Pass sources, credits, reuse status and restrictions to Image Finder. Its transfer decision includes the bold warning on the exact visual for unknown rights. Text approval never covers transfer or the separate draft attachment approval after preview.

The opening has one job: make the intended reader understand, in one second, what the post is about and why the next line is worth reading. The post must deliver what its opening promises.

## Workflow lock (do this first, every time)

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Start the flow**: `python3 <skill-dir>/scripts/flow.py start full` (`<skill-dir>` is this file's folder). The flow id defaults to this skill's folder name, so another skill's flow is never overwritten. A follow-up message in the same conversation is still this skill: keep the flow, or start a new one for a new post.
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included). Steps that belong to the author need a quote of their words (`--answer`). When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."` and tell the author the reason) and **show the line it prints** at the top of your reply, for example `Étape 5/14 · génération`. The script refuses a step whose earlier steps are neither done nor skipped.
4. **Before showing any text**, run `scripts/check_post.py` on it (and `lint_post` when BarakaSocial is connected), then the reviewer contract in [references/reviewer.md](references/reviewer.md), passing it the lines the author wrote or explicitly validated in this conversation (it never asks to change them for style or tone, only flags a factual problem); show only after `disposition: show`. Saving (`save`) is a consent step: it needs a yes quoted from a message received after the question was asked; after it (saved or refused), the `image` step always asks: image, no image, or stop. Image means linkedin-image-finder in its `routed` mode (`flow.py start routed` in its folder) with the post and the draft id; it hands back here and this skill then always asks `next` (first comment once the post is saved).
5. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Steps:** read → strength → weak (only when the post is weak) → settings → generate → check → review → choice → use → graft → graft_ok → save → image → next.

**Exits:** a weak post can stop at `weak` (rework with linkedin-post-writer, or stop); at `choice`, "none" stops; at `use`, "rewrite from this hook" stops and starts linkedin-post-writer in `refine` mode with the post and the hook, and "just copy" stops with the reason « copie seule ». Always tell the author why the flow ends.

**Showing text to publish:** in the final message, each hook and each post goes inside a code block (three backticks on their own lines), never as plain paragraphs and never only in an earlier message of the turn.

**Loops** (only those declared in flow.json): `flow.py back <step> --answer "<the author's words>"` resets that step and every later one, so check and review run again before anything is shown. Declared: at `choice`, `back generate` (other hooks) or `back settings` (another type or count); at `use`, `back choice`; at `graft_ok`, `save`, `image` or `next`, `back graft` (adjust) or `back choice` (another hook; a saved draft is then updated after a fresh yes).

**Display rule.** Whatever the author must read (hooks, tables, the grafted post) goes in the final message of the turn, after the last tool call, and the turn ends on that content with a one-line invitation ("Regardez, puis dites go ou donnez votre choix"): in Hermes desktop, text written before a question card is folded away. The native question card (`clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question repeated in the final message) then comes at the start of the next turn. Use the native card directly only when nothing has to be read right before it. One question block per independent decision.

The sections below describe how to do each step.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared across the five skills for 48 hours. Never block the requested work or replace files without the user's approval.

## Personalization

Read [shared personalization](references/personalization.md) to reuse an author profile (audience, voice, things to avoid). Configuration is optional.

Read the author's private writing playbook if available (`~/.config/barakasocial/writing-playbook.md` by default, or the path the user chose; never package or publish it), especially its section on openings. Treat each line as a hypothesis with its evidence: say in one line whether it is confirmed for this author, still to test or dropped, and let the confirmed figures decide which types you recommend first and which you mark as risky: they override the defaults below. A missing playbook is normal: use the defaults below.

## 1. Read (`read`)

Use the finished post: pasted, or read from BarakaSocial by its id with an authorized read tool. Identify the central idea, the intended reader, the stake, the strongest fact (a scene, someone opposite, a number) and what the rest of the post delivers. Quote the current opening word for word. With only notes or a topic, say that no graft is possible and suggest linkedin-post-writer when the author wants a whole post; hooks can still be written and copied.

## 2. Strength (`strength`, `weak`)

Give one verdict with its reason. **Strong**: the post holds a fact, a tension or a stake that its body delivers. **Weak**: no fact, no tension, no stake, or a body that does not keep the promise. Judge the current opening too: keeping it is an option when it is strong, with a concrete reason.

A weak post gets no hooks: say so plainly, propose 2 or 3 stronger angles taken from the post's own material (never invented), and ask: start from one angle, rework the post (linkedin-post-writer), or stop. A strong post skips `weak` with the reason « post assez fort ».

## 3. Settings (`settings`)

Always ask, in one native card with one block per decision, unless the request already says it (quote it): how many hooks (3, 5 or 10), and mixed types (recommended) or one type from the table below (the numbered promise included, marked "to test").

## 4. Generate (`generate`)

| Type | Mechanism | Use when the material contains... |
| --- | --- | --- |
| Lived scene | Enter a precise moment where someone does or says something | A moment the author lived or saw, someone opposite (client, recruiter, manager, tool) |
| Contrarian | Contradict a common belief | A real disagreement the body argues |
| Failure | A system, company or institution that did not answer or let someone down | A documented source or the author's own experience, never an invented drama |
| Curiosity | Open a question without giving the answer | A surprising fact the body explains |
| Stake | What the reader can lose or gain | A concrete, supported cost or benefit (money, time, work, health) |
| Number or proof | Start with a precise fact or result | A true, sourced number |
| Numbered promise (to test) | How many + what + who + feeling + promise ("3 mistakes that cost freelancers their missions"): the first half says what it is, the second touches a pain, the gap pulls the reader in | A body that really delivers that list; offer it about one time in five in mixed types, marked "to test", unless the author's playbook says otherwise |

Defaults to test, used only when the author's playbook says nothing (its confirmed ranking replaces them):
- By default, put first a lived scene with someone opposite, told in the past (« Une recruteuse m'a dit… »), when the post contains one.
- By default, mark a contrarian alone or a flat statement as risky: it often reads as an opinion without proof. Drop the mark when the author's playbook confirms these types work for them.
- Impose no word limit: the hook is understood in one second and fits in the visible part (below).
- Never force a type the material does not hold, never invent a fact, quote, emotion or drama. Several hooks may share a type when the material supports no other.
- Use digits for counts, durations, amounts and comparisons (2 appels, 6 mois). Preserve exact quotations and the author's voice; in French, favor the passé composé for the fact and keep chronology.

**What shows before "see more".** Aim for an opening that fits in about 3 visible lines, blank lines included: one sentence that wraps or up to 3 short lines kept together, then a blank line. Without an image, more text may show: keep the essential in those 3 lines anyway. LinkedIn publishes no threshold and the display varies: call it an estimate, never a rule of the network. Run `scripts/check_post.py --hook` to see the visible part on phone and desktop. Shorten without removing a fact the reader needs, and leave the author's validated lines as they are unless they agree.

**LinkedIn only.** These rules and estimates are for LinkedIn. When the target is Facebook, Instagram or another network, say in one line that this skill is not adapted to it, before writing or judging, and never present the result as adapted. When the destination is unknown, assume LinkedIn.

## 5. Check and review (`check`, `review`)

For each hook: understood in one second; **who**: the intended reader recognizes themselves or someone stands opposite; **promise**: what the reader gains by reading on, and the body keeps it; specific to this post; a tension or stake. Drop or rewrite the ones that fail. Run `scripts/check_post.py` on each hook, then the reviewer contract.

## 6. Choice (`choice`)

Show a table, top 3 first, with a one-sentence recommendation:

| Hook | Type | Why keep reading? | Risk |
| --- | --- | --- | --- |
| Opening text | Lived scene | The question or benefit the body delivers | Promise the body may not keep, or none |

The current opening may be an option, clearly labelled. Each hook also goes in its own code block so it can be copied. Then ask: one hook, others, another type, none.

## 7. Use and graft (`use`, `graft`, `graft_ok`)

Ask how to use the chosen hook: replace only the opening (recommended when a finished post is there), rewrite the post from this hook (linkedin-post-writer in `refine` mode), or just copy it.

Graft: replace only the opening; adjust the transition to the body when needed (one or two lines, flagged); keep the rest of the post word for word and the author's layout. Show the whole post in a code block, then ask: it suits me, adjust, another hook.

## 8. Save, image, next (`save`, `image`, `next`)

Save the exact post as an undated draft only after a fresh yes (an existing draft read at the start is updated, not duplicated); report the id. Then always ask for an image (linkedin-image-finder, routed, with the draft id), no image, or stop. Then ask the next step, recommended first, plus "stop here": first comment (linkedin-comment-writer, routed) once the post is saved, official analysis (linkedin-post-analyzer, routed), other hooks. Follow [the shared process](references/process.md).

## Boundaries

- Preserve supplied facts and distinguish opinion, inference and explicitly fictional scenes. Never invent numbers, quotations, client results or personal experiences, or turn fiction into a testimonial. Style examples are not factual sources.
- No promises of virality, click rates or reading time. Recommendations are editorial judgments.
- Work without an account. When the user requests BarakaSocial context, use only available, authorized read tools. Disclose unavailable data and continue from supplied material when possible.
- Never publish or schedule. Do not rewrite the body beyond the transition of a graft.
- In everything the author reads (hooks, tables, explanations), no em dash (—): use a colon, a comma or a new sentence.
