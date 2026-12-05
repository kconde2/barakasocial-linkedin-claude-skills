---
name: linkedin-image-meme
description: Router of the meme sources for a LinkedIn post. Asks which sources to search (ProgrammerHumor ready-made memes, Imgflip blank templates, one or both, multiple choice) and how many per source, runs the source specialists linkedin-image-meme-programmerhumor and linkedin-image-meme-imgflip, shows one proposal table per source, then edits the chosen meme with available tools. Use directly or through linkedin-image-finder, which routes the Meme image type here. Formerly linkedin-meme-finder.
metadata:
  version: "0.1.0-preview.22"
  author: BarakaSocial
---

# Find and prepare a suitable meme

This skill was named linkedin-meme-finder up to preview.16. It is the Meme specialist of the `linkedin-image-*` family (linkedin-image-finder decides whether the post needs an image and which type, then routes memes here) and the router of the meme sources:

| Source | Specialist | What it finds |
| --- | --- | --- |
| ProgrammerHumor | linkedin-image-meme-programmerhumor | Ready-made memes already captioned for developers, to translate and adapt |
| Imgflip | linkedin-image-meme-imgflip | Blank templates, captioned from scratch for the post |

Adding a source means adding one row and its specialist. Use the post and constraints supplied by the user or orchestrator; if no usable post is available, ask for the text. Reading posts through a connector requires a corresponding request or authorization. Do not ask again for supplied information. Respond and propose captions in the user's language unless they request another language.

## 1. Sources and count

Always know the sources before searching. Reuse the sources passed by linkedin-image-finder or named by the user. Otherwise ask, with the native question tool, ONE multiple-choice question listing each source (ProgrammerHumor first, recommended: its memes are already captioned for developers; Imgflip second), so the user ticks one or several; no separate "both" option. Ask the count in the same call, as its own block: 3 by default or any positive integer. Never pick a source silently.

**The count applies to EACH source ticked**: ProgrammerHumor + Imgflip with 3 means 3 + 3 = 6 proposals, searched separately. Never fill one source's quota with another's results; if a source yields fewer verified candidates, say so and show fewer for that source.

## 2. Run the specialists

Identify the post's mechanism and beats (or reuse those passed by linkedin-image-finder) and read the author's private visual playbook if available (`~/.config/barakasocial/visual-playbook.md`, format in ../linkedin-image-finder/references/playbook.md when installed), including its `## Winning layouts (apply by default)` section. For each ticked source, load its specialist (sibling path `../<specialist>/SKILL.md` first, otherwise the host's skill catalogue) and pass the post, mechanism, beats, recommended layout, count, playbook findings and the memes already used in the campaign or series (and in the author's posts of the last 30 days when that history is available). If a specialist is missing, say so and offer to install it or to search that source with the general rules of [the panel layouts](references/panels.md); never claim to have run it. Routing means loading instructions; it does not require a subagent.

No repeats across the tables: a meme or template shown for one source is not shown again for the other, and never one already used in the campaign or series.

## 3. Show, then choose

Show one table per source, ProgrammerHumor first, each titled with its source, one row per meme with its own small thumbnail (no montage): **Thumbnail | Layout | Panel 1 | Panel 2 | Panel 3** (more panel columns when needed) **| Punchline | Why**, as returned by the specialists, the recommended one marked. Proposals always appear as tables, never as a bare list. The tables belong in the chat itself: if the host can render images or an inline HTML widget inside the conversation, use that, never a separate browser window. Only if the client cannot show images in the conversation at all (for example a terminal), write the same tables as a small local HTML page, open it with the system's default browser when permitted, and give its path. Never ask the user to choose among images they cannot see. Writing the table file is not showing it: the reply must carry the host's display directive for each table (in Hermes desktop `::preview{file="/abs/path/table.html"}` alone on its line). Never fall back to a list of large images instead of the tables.

**Look, then go, then choose.** Some hosts render the tables only once the reply ends (Hermes desktop does), so a question asked in the same reply appears before the tables exist. There, work in two steps: (1) show the tables for one post or version at a time and end the reply with one line such as "Take your time to look, then say go (or answer with a number)"; (2) when the user says go, ask with the native question tool, the tables now visible above. A direct answer (a number, a name) is the choice: do not ask again. Where the host shows tables immediately, tables and question can share one reply.

Ask with these exits: choose one (numbered across both tables), more proposals (new count allowed), the user's own idea, change sources, back to the image type choice in linkedin-image-finder when it routed here, or stop. Not choosing means none fits: offer the exits again. Never re-propose a rejected meme. During research, do not generate an image, send the post to a creation service, attach media or publish.

## 4. Edit the selected candidate

Once the candidate and its text are chosen, prepare that meme with the image tools actually available. Selection in this workflow is enough to proceed with the proposed text; clarify first if the text remains undecided. Do not request authorization already given.

Use the selected template or ready-made meme as the reference. Add or replace text in the correct panels without substituting a different meme. Keep the panels: one short sentence per panel, the punchline in the last panel, the keyword in red when the author's style uses red accents (playbook visual identity or Winning layouts). Warn before writing more than one short sentence in a panel (see Too busy in [the panel layouts](references/panels.md)). For a ready-made meme, cover the original text cleanly (match the background, check the edges at full size) before writing the new one. Follow the host's tool instructions. In Codex, use the image editing tool when available. In another host, use its available editing or composition tool. Never assume a Claude or Codex subscription guarantees editing tools. If no tool can do the work, supply text and placement instructions and clearly state that editing remains undone.

Do not use the Imgflip API for editing either. Preserve credits and watermarks. Inspect the result for exact text, accents, panel order, contrast, leftovers of the old text, overflow and mobile readability. Correct defects before presenting the final image in chat with a downloadable file when available. Do not save or attach the result to a remote account without the user's explicit agreement; never schedule or publish.

## Next step

When linkedin-image-finder routed here, return the chosen image to it: it runs the check and asks the next-step question. When invoked directly, follow [the shared process](references/process.md) and ask one question with the next steps: **save the post and this image as a draft in BarakaSocial** (recommended when a connector is available and authorized; draft without a date, image uploaded then confirmed by the user), another image type (linkedin-image-finder), stop here. Without a connector, hand over the image file and say nothing was saved. Record the choice in the author's private visual journal only when the user asks, using the journal format of linkedin-image-finder (../linkedin-image-finder/references/playbook.md when installed).

This preview ships without an automatic update check: the user updates it manually.
