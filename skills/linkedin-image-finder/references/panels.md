# Panel layouts

Shared by linkedin-image-finder, linkedin-image-meme and linkedin-image-infographic. A panel layout says how one image is cut into clear panels and where the punchline lands. It applies to every image type: a generated image, a meme template or a ready-made meme, an infographic.

Adding a layout means adding one row here, in every copy of this file.

## Pick the layout from the post's beats

Count the beats of the post: the setup (the situation the reader recognizes), the build-up (each step that makes it worse or funnier) and the punchline. Then pick the row whose beats match:

- 2 beats (setup, punchline) → 2 stacked panels or text on top + reaction below;
- 3 beats → 3 stacked panels, or the object + reaction staircase when the same reaction repeats while things get more absurd;
- 4 beats → 2×2 grid;
- two parallel sides then one verdict → 2 parallel columns + full-width punchline;
- one moment says it all → single image.

When the author's private playbook holds a `## Winning layouts (apply by default)` section, follow it without asking: rank and pick the layouts it supports first and flag any proposal that departs from it in one line. Never ask the user which layout they want unless they ask about it; they keep control by choosing "something else" or naming a layout.

## Layouts

| Layout | When | Skeleton |
| --- | --- | --- |
| **3 stacked panels** | A build-up in 3 beats: situation, turn, punchline | 3 panels stacked vertically, separated by clear lines. Panel 1: {situation}, caption "{short line}". Panel 2: {turn}, caption "{short line}". Panel 3: {outcome}, larger caption "{punchline}". |
| **Object + reaction staircase** | The same reaction to something that gets more absurd at each step | 3 rows × 2 columns separated by clear lines. Left: {object 1}, {object 2}, {object 3}, each more absurd than the last, with a short label. Right: the same character, reaction growing from row to row. Last row: the most absurd object and the biggest reaction, largest text "{punchline}". |
| **2 stacked panels** | Expectation then reality, before then after, what they say then what happens | 2 panels stacked vertically, separated by a clear line. Top: {expectation or before}, caption "{short line}". Bottom: {reality or after}, larger caption "{punchline}". |
| **2×2 grid** | A mini story in 4 beats | 4 panels in a 2×2 grid separated by clear lines, read left to right then top to bottom. Panels 1 to 3: {beat}, caption "{short line}" each. Panel 4: {punchline scene}, larger caption "{punchline}". |
| **Text on top + reaction below** | One line sets the situation, one face says the rest | Top band: white background, short text "{situation}", keyword in red. Below, separated by a clear line: {character} with {reaction}, optional short caption "{punchline}". |
| **2 parallel columns + full-width punchline** | Two sides followed in parallel (them and us, two prices, two approaches), then one verdict | 2 columns separated by a thin vertical line, headers "{A}" and "{B}", matching short rows. Bottom panel across both columns, largest text: "{punchline}". |
| **Single image** | One moment or one number says it all; nothing to cut | One scene or one block, one short text "{text}". Use it when the post really has one beat. Flag it when the author's Winning layouts favour panels. |

## Rules common to every layout

- Clear separations between panels (lines or gaps), read in an obvious order.
- One short sentence per panel, in the user's language.
- The keyword of each panel highlighted in red when the author's style uses red accents.
- The same character from one panel to the next.
- The punchline in the last panel, in larger type than the other captions.
- 4 panels at most, except the staircase (6).

## Proposal table

Proposals always appear as a table in the chat, one row per proposal, never as a bare list:

| Thumbnail | Layout | Panel 1 | Panel 2 | Panel 3 | Punchline | Why |
| --- | --- | --- | --- | --- | --- | --- |
| {small image} | 3 stacked panels | "{exact text of beat 1}" | "{exact text of beat 2}" | **"{exact text of beat 3}"** | Panel 3 | {one line quoting the post's sentence that carries the punchline} |

- Add or remove panel columns to match the largest layout in the set; leave unused cells empty. Panel text is the exact on-image text, taken from the post's own beats.
- The Punchline column names the panel holding the punchline; mark that panel's text in bold.
- Thumbnail: the real image when it exists (meme, template, generated image). When it does not exist yet (generated image, infographic), draw a quick mock-up with the tools available (Pillow, HTML/CSS, SVG): the panels drawn as boxes with their exact text, the punchline in red. Without any image tool, put a text sketch of the panels instead (for example `[1: …] / [2: …] / [3: PUNCHLINE …]`) and say that no thumbnail could be drawn.
- The recommendation says in one line which sentence of the post is the real punchline and why it goes in the last panel.

## Too busy

Warn the user in one line, before writing the prompt or captions, when a draft has more panels than its layout allows or more than one short sentence in a panel. Propose the cut: merge two beats, shorten the caption or move the explanation back to the post text. Go ahead if the user still wants it.
