---
name: linkedin-image-infographic
description: Build an infographic for a LinkedIn post (comparison, before and after, iceberg) from facts already in the post, always ending on a large punchline. Recommends a variant, proposes three content drafts for the user to pick, writes the final prompt, generates the image when the agent can or hands over the prompt, then checks it. Use directly or through linkedin-image-finder.
metadata:
  version: "0.1.0-preview.17"
  author: BarakaSocial
---

# Build an infographic for a post

This skill is the Infographic specialist of the `linkedin-image-*` family. It works alone ("make me an infographic for this post") or when linkedin-image-finder routes the Infographic type here. Respond in the user's language unless they request another language.

An infographic here is not a lesson. It shows two sides or a hidden part of the post's situation, then hits with a punchline at the bottom.

## Inputs

When linkedin-image-finder routed here, it passes the post, its mechanism, tone, count, playbook findings and constraints: use them and do not ask again. When invoked directly, use the post supplied; if it is missing, ask for it or read it through an available connector when the user authorized that reading. Do not run the readiness check again: if the user asks whether the post is ready, suggest linkedin-image-finder or linkedin-post-analyzer.

Read the author's private visual playbook if available, following [the playbook guide](references/playbook.md). Look for lines about infographics (with or without punchline, comparison, list or checklist, iceberg) and quote the ones that apply. A missing playbook is normal: work from the post alone. If the playbook says `Mode: proven only`, recommend only variants matching its Confirmed lines and say so when a request matches a Dropped line.

## Let the user choose

Start each step with one short line naming it, for example "Step 2/5 · Proposals". At each choice, show the options first, then ask with the native question tool actually available and permitted (in Claude Code `AskUserQuestion` when exposed; in Codex `request_user_input_async` when available and permitted, otherwise `request_user_input` if the mode allows it; elsewhere the client's exposed choice tool). Put the recommended option first and allow free text when supported. Without a native tool, ask one short question in chat with numbered options. Do not assume a tool exists from the product name. An asynchronous tool returning, a preselected option or silence is not a choice. If the user asks you to decide, pick the recommended option and say so in one line.

## 1. Variant

The variants live in [the variant catalogue](references/variants.md): comparison, before and after, iceberg. Adding a variant means adding one row there.

If the user names a variant, use it. Otherwise recommend the one that best fits the post, with its reason in one line (the post's mechanism: two sides, a change over time, a visible part hiding the real cost), and let the user pick another. Ask the variant and the count in one question when the tool allows it: 3 proposals by default, or the number the user wants. Never ask again once answered.

### Warn first

Before writing one of these, warn the user in one line that it tends to explain instead of hitting, and quote the playbook line with its evidence when one exists:
- a list, a checklist or a step-by-step tutorial;
- an infographic without a punchline at the bottom.

Go ahead if the user still wants it.

## 2. Proposals

Propose the requested number of drafts (3 by default) as a small table, one row per draft:

| Variant | Why it fits | Proposed content |
| --- | --- | --- |
| Comparison | {one line} | Headers "{A}" / "{B}"; rows: {…}; punchline: "{…}" |

The proposed content gives the exact on-image text: title or headers, each row, and the punchline. Vary the angle or the variant across drafts unless the user asked for one variant. Recommend one without promising reach.

Facts and numbers: use only those present in the post or supplied by the user with a source. Never invent a number, a percentage or a study. If a draft needs a figure the post does not give, leave a visible placeholder and ask for the real figure and its source. Every draft ends with a punchline in large type at the bottom; it can reuse the post's own punchline or takeaway line.

Then ask, always with these exits:
1. **Choose** one draft (the recommended one first). The user may edit its text in the answer.
2. **More**: other drafts, with a new count if they want.
3. **Change variant**: back to step 1.
4. **Back to the image type** in linkedin-image-finder (meme, generated image, no image) when it routed here, or suggest it when invoked directly.
5. **Stop** here.

Not choosing means none fits: offer the exits again. Never re-propose a rejected draft.

## 3. Write the final prompt

Write one complete prompt for the chosen draft, in a copyable block: the variant skeleton from the catalogue filled with the exact text, then this default style unless the user asks for another:

- house visual: white background, large black text, red accents, simple clean shapes or icons;
- vertical 4:5, 1080×1350;
- readable on mobile, the punchline is the largest text, at the bottom;
- exact text without spelling mistakes, accents kept, no other text;
- no logo, no real brand, no watermark.

The infographic is always generated from this prompt, never copied or traced from someone else's infographic.

## 4. Generate or hand over

- If an image generation tool is actually available in this session, generate the image from that prompt and show it in the conversation.
- Otherwise say plainly that this agent cannot generate images and give the prompt so the user can run it in another tool. Never pretend an image was generated.

Do not send the post or prompt to a service the user did not choose.

## 5. Check and record

When an image is generated or the user shares one, inspect it: exact text and accents, red accents where planned, row and column order, the punchline readable on mobile at the bottom, nothing cropped or overflowing, no logo. Check the downloaded file when the preview may hide part of it. Propose one targeted fix per defect rather than starting over.

Then offer once to record the choice in the author's private visual journal, only with their agreement, as described in [the playbook guide](references/playbook.md): image type infographic, variant, reason, final prompt. When linkedin-image-finder routed here, hand the result back to it instead: it runs the journal step.

Do not rewrite the post, attach media or publish on LinkedIn or BarakaSocial. This preview ships without an automatic update check: the user updates it manually.
