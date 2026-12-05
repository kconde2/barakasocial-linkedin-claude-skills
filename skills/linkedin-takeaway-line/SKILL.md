---
name: linkedin-takeaway-line
description: Check whether a finished LinkedIn post holds a takeaway line (a line the reader can remember and quote out of context), give an honest verdict, and when useful propose a few candidates built only from the post's material, each with where to insert it, for the user to pick. Adds or replaces one line, never rewrites the post. Use after writing a post, not for openings or full rewrites.
metadata:
  version: "0.1.0-preview.22"
  author: BarakaSocial
---

# LinkedIn Takeaway Line

A takeaway line is a sentence the reader can carry away and repeat without the rest of the post: a formula, a punchline, a sticky line. It helps a post that already holds up. It never saves a weak subject. Respond in the user's language.

## Personalization

Read [shared personalization](references/personalization.md) to reuse an author profile (audience, voice, things to avoid). Configuration is optional. This preview has no automatic update check.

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

When the verdict is "can gain one" (or the user asks), propose 3 candidates by default, or the requested count. Build them only from the post's own material: its facts, numbers, words, scene and point. Prefer contrast ("it's not A, it's B") when the post contains a real opposition, then vary devices so the user has a real choice.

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

Ask with the native question tool actually available and permitted (`AskUserQuestion` in Claude Code; `request_user_input_async` or `request_user_input` in Codex when permitted; `clarify` in Hermes; otherwise one short numbered question in chat). Options: pick one (recommended first), modify one, other candidates, none. An asynchronous tool returning, a preselected option or silence is not a choice. Never re-propose a rejected line.

Never rewrite the whole post. Only add or replace one line (two if the user explicitly asks). If the post needs more than that, say so and point to linkedin-post-writer.

## 5. Optional: carry it on the image

After the choice, offer once to check whether the line could also be the text on the post's image (short, readable, works without the post). If the user wants an image, point to linkedin-image-finder with the chosen line. Do not create the image here.

## Truth rules

- Never invent a number, quotation, client, result, memory or emotion. A takeaway line may only condense what the post or a picked external source already says.
- Keep external material labelled as external, with source and date.
- No promise of reach, virality or engagement. Verdicts are editorial judgments.

## Boundaries

Work without an account. Use BarakaSocial read tools only when the user asks and they are available and authorized. Do not update, schedule or publish posts. Save the post as a draft only through the save step of the shared process, with the user's explicit agreement; otherwise return the modified text for the user to copy. Do not change the opening (that is linkedin-hook-generator) or rework the story (that is linkedin-post-writer).

## Next step

Follow [the shared process](references/process.md). After the choice (a line added, replaced, or none), propose the next steps in one question, recommended first, plus "stop here": find an image, possibly carrying the line (linkedin-image-finder), official analysis (linkedin-post-analyzer), save the post as a draft in BarakaSocial when a connector is available. When the verdict was "subject too weak", recommend linkedin-post-writer instead.
