---
name: linkedin-takeaway-line
description: Check whether a finished LinkedIn post holds a takeaway line (a line the reader can remember and quote out of context), give an honest verdict, and when useful propose a few candidates built only from the post's material, each with where to insert it, for the user to pick. Adds or replaces one line, never rewrites the post. Use after writing a post, not for openings or full rewrites.
metadata:
  version: "0.1.0-preview.38"
  author: BarakaSocial
---

# LinkedIn Takeaway Line

For image handoffs follow [Image reuse](references/process.md#image-reuse). Pass sources, credits, reuse status and restrictions to Image Finder. Its transfer decision includes the bold warning on the exact visual for unknown rights. Text approval never covers transfer or the separate draft attachment approval after preview.

A takeaway line is a sentence the reader can carry away and repeat without the rest of the post: a formula, a punchline, a sticky line. It helps a post that already holds up. It never saves a weak subject. Respond in the user's language.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. Never block the requested work or replace files without the user's approval.

## Workflow lock (do this first, every time)

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Start the flow**: `python3 <skill-dir>/scripts/flow.py start <mode>` (`<skill-dir>` is this file's folder). Mode: `full` (direct request) or `routed` (called mid-flow by another skill, for example linkedin-post-writer after the choice of a version: it ends with `handback`, with no save, image or next question here; the caller keeps its own flow and asks save, then image, then next). The flow id defaults to this skill's folder name, so the caller's flow is never overwritten. When the verdict is "does not need one", "subject too weak", or "already there" with no sharper wording, say so, propose the next step (linkedin-post-writer first when the subject is too weak) and end the flow with `flow.py stop --reason "<verdict>"` (in `routed`, hand that verdict back to the caller first), unless the author insists on candidates. A follow-up message in the same conversation is still this skill: keep the flow, or start a new one for a new request.
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included). Steps that belong to the author need a quote of their words (`--answer`). When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."` and tell the author the reason) and **show the line it prints** at the top of your reply, for example `Étape 4/10 · candidates`. The script refuses a step whose earlier steps are neither done nor skipped.
4. **Before showing any text**, run `scripts/check_post.py` on it (and `lint_post` when BarakaSocial is connected), then the reviewer contract in [references/reviewer.md](references/reviewer.md), passing it the lines the author wrote or explicitly validated in this conversation (it never asks to change them for style or tone, only flags a factual problem); show only after `disposition: show`. Saving (`save`) is a consent step: it needs a yes quoted from a message received after the question was asked; after it (saved or refused), the `image` step always asks (direct mode only): image, no image, or stop. Image means linkedin-image-finder in its `routed` mode (`flow.py start routed` in its folder) with the post, the chosen line and the draft id; it hands back here and this skill then always asks `next` (first comment once the post is saved). Routed modes never offer an image: the caller does.
5. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Showing text to publish:** in the final message, each post, line or comment goes inside a code block (three backticks on their own lines), never as plain paragraphs and never only in an earlier message of the turn.

**Loops** (only those declared in flow.json): `flow.py back <step> --answer "<the author's words>"` resets that step and every later one, so check and review run again before anything is shown. Declared: at `choice`, `back candidates` (modify one, other candidates); at `save`, `image` or `next`, `back choice` or `back candidates` (the author changes the line; a saved draft is then updated after a fresh yes).

**Display rule.** Whatever the author must read (posts, versions, lines, tables, reports, previews) goes in the final message of the turn, after the last tool call, and the turn ends on that content with a one-line invitation ("Regardez, puis dites go ou donnez votre choix"): in Hermes desktop, text written before a question card is folded away. The native question card (`clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question repeated in the final message) then comes at the start of the next turn. Use the native card directly only when nothing has to be read right before it. One question block per independent decision.

The sections below describe how to do each step.

## Personalization

Read [shared personalization](references/personalization.md) to reuse an author profile (audience, voice, things to avoid). Configuration is optional.

Read the author's private writing playbook if available (`~/.config/barakasocial/writing-playbook.md` by default, or the path the user chose; never package or publish it). Look for lines about takeaway lines, formulas, punchlines or contrast. Treat each line as a hypothesis with its evidence: say in one line whether it is confirmed for this author, still to test or dropped, and let it weigh on the verdict and on the devices you prefer. A missing playbook is normal: use the defaults below.

## Input

A finished post, supplied in the conversation, from linkedin-post-writer, or read from BarakaSocial when the user asks and an authorized read tool is available. If there is no post yet, say so and suggest linkedin-post-writer. Do not ask for a brief.

## 1. Find existing takeaway lines

Read the whole post. List the lines that already work as takeaway lines, quoted word for word, with their position (middle, ending). The opening line alone does not count: it pulls the reader in, it is not what they keep. A line counts when it still makes sense and says something worth repeating once lifted out of the post.

## 2. Give a one-line verdict

Pick exactly one and give the reason in one sentence:

- **Already there**: quote it. Optionally suggest a sharper wording of that same line, nothing more.
- **Can gain one**: the post holds up and has material for a line (a contrast, a number, an image, a decision).
- **Does not need one**: the post holds by a calculation, a life story or a scene the reader will remember on its own. Say so and stop unless the user insists.
- **Subject too weak**: a line would only decorate a vague or unconvincing subject. Say what is missing and point to linkedin-post-writer (rework the story or form) or linkedin-post-analyzer (verdict on the draft). Do not propose lines unless the user insists, and then label them as not fixing the subject.

## 3. Propose candidates

When the verdict is "can gain one" (or the user asks), propose 3 candidates by default, or the requested count. Build them only from the post's own material: its facts, numbers, words, scene and point. By default, prefer contrast ("it's not A, it's B") when the post contains a real opposition, unless the author's playbook confirms another device, then vary devices so the user has a real choice.

| Device | Use when the post contains... |
| --- | --- |
| Contrast | Two things the reader confuses, or a belief and what actually happens. |
| Twisted image | A familiar expression or object that the post's situation turns around. |
| Aphorism | A general rule the post's facts actually support. |
| Sting | A sharp final turn that closes the scene. |
| Number | A figure already in the post that says the point on its own. |

For each candidate, show:

1. The line itself.
2. Its device.
3. Where it goes: the exact line it follows or the line it replaces, quoted.
4. The modified post in one copyable block, identical to the original except for that one added or replaced line.

Keep the author's voice, language and conventions (in French: straight apostrophes, no em dash, no comma before et or ou). Avoid motivational slogans, rhymes for their own sake and lines that contradict or overstate the post.

**Missing material.** If the post lacks the fact or number a strong line would need and web access is available, offer to search for one. Show each result with its source and date, clearly marked as external, and use it only if the user picks it. Never present an external fact as the author's own experience.

## 4. Let the user choose

Ask with the native question tool actually available and permitted (`AskUserQuestion` in Claude Code; `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question and numbered options repeated in the final message; `clarify` in Hermes; otherwise one short numbered question in chat). Options: pick one (recommended first), modify one, other candidates, none. An asynchronous tool returning, a preselected option or silence is not a choice. Never re-propose a rejected line.

Never rewrite the whole post. Only add or replace one line (two if the user explicitly asks). If the post needs more than that, say so and point to linkedin-post-writer.

## 5. Image (direct mode)

After the save question (direct mode only), always ask: find an image, no image, or stop. Offer once to check whether the line could also be the text on the post's image (short, readable, works without the post). If the user wants an image, start linkedin-image-finder in its `routed` mode with the post, the chosen line and the draft id; it hands back here, then ask the next steps. Do not create the image here. In the routed mode, never offer an image: the caller asks it.

## Truth rules

- Never invent a number, quotation, client, result, memory or emotion. A takeaway line may only condense what the post or a picked external source already says.
- Keep external material labelled as external, with source and date.
- No promise of reach, virality or engagement. Verdicts are editorial judgments.

## Boundaries

Work without an account. Use BarakaSocial read tools only when the user asks and they are available and authorized. Do not update, schedule or publish posts. Save the post as a draft only through the save step of the shared process, with the user's explicit agreement; otherwise return the modified text for the user to copy. Do not change the opening (it belongs to linkedin-post-writer) or rework the story (that is linkedin-post-writer).

## Next step

Follow [the shared process](references/process.md). Routed: hand the post with the chosen line (or none) back to the caller, no question here. Direct, after the choice (a line added, replaced, or none), in this order: save the post as a draft in BarakaSocial when a connector is available (explicit agreement); then always image (linkedin-image-finder in its `routed` mode, possibly carrying the line, with the draft id), no image, or stop; then, after the image step (and after linkedin-image-finder hands back), always the next steps in one question, recommended first, plus "stop here": first comment (linkedin-comment-writer, routed) once the post is saved, official analysis (linkedin-post-analyzer, routed). A routed skill hands back here and the question is asked again with the remaining options. When the verdict was "subject too weak", recommend linkedin-post-writer instead.
