---
name: linkedin-image-meme-imgflip
description: Find blank meme templates on Imgflip that carry a LinkedIn post's mechanism, inspect each template, propose a caption per panel from the post's beats, rank by panel layout and return a proposal table. Search specialist of linkedin-image-meme, which asks the source, shows the tables and captions the chosen template. Use through linkedin-image-meme or directly when the user asks for Imgflip templates.
metadata:
  version: "0.1.0-preview.22"
  author: BarakaSocial
---

# Find blank templates on Imgflip

This skill is a search specialist of linkedin-image-meme (router of the meme sources). It only searches blank templates on https://imgflip.com/memetemplates, to be captioned from scratch for the post. linkedin-image-meme asks the source and the count, shows the tables, lets the user choose and captions the chosen template. Respond in the user's language.

## Inputs

Reuse what the router or linkedin-image-finder passed: the post, its mechanism, beats, recommended layout, count, playbook findings (Winning layouts included) and the memes already used in the campaign or series. Do not ask again. Used alone, take the post supplied (ask for it if missing) and 3 proposals by default.

## Search

Find a template that carries the post's mechanism (expectation then disappointment, a difficult choice, false victory, escalation, contradiction, a recognizable reaction…), not one that only matches a keyword. Search Imgflip with targeted queries, for example `site:imgflip.com/memetemplate expectation reality` or the mechanism's English name, and open the template pages and images. Popularity is not evidence of fit. Use only the host agent's native web and image tools: no Imgflip API, integration script, API key or account.

## Inspect and filter

Actually view each template before proposing it: panels, order, characters, expression, room for text, readability. A template name alone does not establish its content. Drop:
- templates already used in the same campaign or series, or in the author's posts of the last 30 days when that history is available;
- more than one very common classic per table (Drake, Gru's Plan, Distracted Boyfriend, Anakin and Padmé, Expanding Brain…), unless the author asks for it.

## Rank by layout

Read [the panel layouts](references/panels.md). Rank first templates cut into clear panels with 2 to 4 beats and the punchline in the last panel, with room for one short sentence per panel; then single-block templates, each flagged in one line as departing from the Winning layouts. Apply the author's `## Winning layouts (apply by default)` section without asking when the playbook has one.

## Return

Return exactly the requested count when enough verified templates exist (fewer with an explanation otherwise), as one table titled with the source, one row per template: **Thumbnail | Layout | Panel 1 | Panel 2 | Panel 3** (more panel columns when needed) **| Punchline | Why**. Panel cells hold the proposed caption for each panel, taken from the post's beats, clearly not yet applied; Why quotes the post's sentence that carries the punchline and gives the template page link. Mark the recommended one. The router displays the table and asks; do not caption an image here.

Used alone (not through the router), follow the router's display and choice rules: show the table with the host's display directive, let the user look then say go or answer, then hand the chosen template to linkedin-image-meme for captioning, or caption it following that skill's "Edit the selected candidate" section when the router is not installed.

## Next step

Through linkedin-image-meme, hand the proposal table back to it: it shows the tables, asks the choice and the next-step question. Used alone, once the chosen meme is edited, follow [the shared process](references/process.md) and ask one question with the next steps, as linkedin-image-meme does: **save the post and this image as a draft in BarakaSocial** (recommended when a connector is available and authorized; only with the user's explicit agreement, draft without a date), another image type (linkedin-image-finder), stop here.

This preview ships without an automatic update check: the user updates it manually.
