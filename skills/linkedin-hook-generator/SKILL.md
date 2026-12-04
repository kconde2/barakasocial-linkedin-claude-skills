---
name: linkedin-hook-generator
description: Generate or improve LinkedIn opening lines from a post, notes, or a topic. Compare hooks that fit the available material, assess an existing opening, and identify missing information when needed. Use for hook requests, not full-post writing.
metadata:
  version: "0.1.0-preview.19"
  author: BarakaSocial
---

# LinkedIn Hook Generator

Give the intended reader a concrete reason to keep reading. The post must deliver what its opening promises.

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared across the five skills for 48 hours. Never block the requested work or replace files without the user's approval.

## Personalization

Read [shared personalization](references/personalization.md) to reuse an author profile or handle setup and preference changes. Configuration is optional and does not require a separate skill or MCP.

## Input

Use the supplied post or notes and the conversation context. Infer the audience when clear; ask only when it materially changes the result. Do not require a completed brief.

## Process

1. Identify what happens, who is involved, what matters to the reader, and what the rest of the post offers. Prefer available actions, choices, dialogue, or details that help the reader picture the situation. An opinion or explanation without characters is still usable; do not manufacture a story.
2. Assess the existing opening before replacing it. Preserve distinctive voice, storytelling, or literary devices when they serve the post. Recommend keeping a strong original when appropriate, with a concrete reason. Respect an explicit request to replace it.
3. Choose angles actually present in the material using the table below. Do not force an angle, invent an emotion, or change the author's message to obtain variety. Several openings may use the same angle when the material supports no others. Leave a specific reason to continue; revealing a result is fine when its explanation remains worth reading. Check the promise against the body or identify the development still needed from notes.

| Angle | Use when the material contains... |
| --- | --- |
| Identification | A situation, thought, or behavior the intended reader can recognize. |
| Contrast | Comparable approaches, expectations, or outcomes with a meaningful difference. |
| Consequence | A supported cost, benefit, or risk of a choice. Keep risks distinct from actual outcomes. |
| Injustice | Unequal treatment or a broken expectation of fairness. Do not invent a victim or antagonist. |
| Discovery | An observation that changes how the reader understands the subject. |
| Dilemma | A real choice with competing benefits or costs. Do not manufacture a false choice. |
| Practical value | A specific answer, distinction, or method the body can actually deliver. |
| Someone opposite | A line someone said to the author or reader (client, recruiter, manager, tool), quoted or reported. |
| Refusal | The author said no where most people say yes. |
| Confession | Something the author did that the reader may also do without admitting it. |
| Found object | A real object, sign, message or screen that says the point better than the author. |

Prefer openings that say what happened (a fact, a decision, a line heard, a number) over suspense, and that put someone or something opposite the reader early, when the material contains them. If the author's private writing playbook (see linkedin-post-writer) confirms other openings for them, follow their results.

Use this table to select openings, not as a checklist to display. A scene, dialogue, opinion, or question can express an angle; none is mandatory.

## Output

By default, provide three options in a compact table:

| Hook | Why keep reading? | My assessment |
| --- | --- | --- |
| Opening text | The specific question or benefit the rest delivers | Fit, tradeoff, or transition to adjust |

Recommend one option in one sentence. The original may be an option, clearly labelled. If alternatives are explicitly requested, provide that many new alternatives and assess the original separately. Alternatives are not automatically improvements. Do not display a full diagnostic before every answer.

Respect the requested count and format. For hooks only, omit explanations. For a targeted revision, revise only the selected option. Write hooks, headings, and explanations in the language of the request unless another output language is explicitly chosen. Preserve the user's voice. Prefer natural, active narration. In French, favor the narrative present or passé composé when they bring the scene to life. Preserve chronology, exact quotations, and intentional literary effects; do not mechanically convert every tense. If a tense change requires a transition in the body, flag it without rewriting the post.

## Missing material

If a useful, honest opening is possible, provide it and name only the most useful missing detail, if any. If a promised result, event, or method is absent, narrow the promise or ask one focused question before proposing an opening that depends on it. Never fill the gap with invented facts. Do not reject a post merely because it lacks a scene or a number.

## Boundaries

- Preserve supplied facts and distinguish opinion, inference, and explicitly fictional scenes. Never invent numbers, quotations, client results, or personal experiences, or turn fiction into a testimonial. Style examples are not factual sources.
- Use digits for counts, durations, amounts, and comparisons (2 calls, 6 months). Keep articles and natural expressions (a client; un client). Use 1 when emphasizing a count (1 seul appel). Preserve exact quotations and explicit author preferences.
- No promises of virality, click rates, or reading time. Recommendations are editorial judgments.
- Work without an account. When the user requests BarakaSocial context, use only available, authorized read tools. Disclose unavailable data and continue from supplied material when possible.
- Produce opening lines in the conversation. Do not rewrite the body, save, schedule, publish, or claim to invoke an unavailable writing skill. If another task is requested, make the change of scope explicit.

## Next step

Follow [the shared process](references/process.md). After the hooks (or a targeted revision), propose the next steps in one question, recommended first, plus "stop here": develop the chosen hook into a full post (linkedin-post-writer), a verdict on the post with this opening (linkedin-post-analyzer), other hooks. When linkedin-post-writer called this skill, return the chosen opening to it instead of asking.
