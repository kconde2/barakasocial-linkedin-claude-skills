# Layouts and render styles

This catalogue serves the **Generated image** type of linkedin-image-finder. Memes and infographics have their own specialist skills. A generated image has two independent choices:

- the **layout**: how the content is organized (two columns, stacked panels, one scene, a screen);
- the **render style**: how it looks (house visual, comic, realistic photo, 3D…).

The same prompt can be rendered in another style by changing only the style line. Choose the layout from the post's mechanism, then the render style. Write on-image text in the user's language and keep it short.

Adding a layout or a style means adding one row or section here.

## Layouts

| Layout | When | Prompt skeleton |
| --- | --- | --- |
| **Two columns** | The post contrasts two things (expectation and reality, them and us, before and after, two prices) | Split into two columns by a thin vertical line. Left header "{A}", right header "{B}". {Matching content under each}. Bottom line across both: "{punchline}". |
| **Stacked panels** | The story has 2 or 3 beats (situation, turn, punchline) | {N} panels stacked vertically. Panel 1: {situation}, caption "{…}". Panel 2: {turn}, caption "{…}". Panel 3: {outcome}, large caption "{punchline}". |
| **Steps** | The punchline is a sentence or a short sequence | {2 or 3} steps stacked vertically, each a short line with an illustration. Final line in large type: "{punchline}". |
| **Single scene** | An absurd idea gains from looking real, or one moment says it all | One scene: {ordinary believable place}. {Key element with the exact text "{text}"}. |
| **Fake screen** | The punchline is a number or a notification | A fictional {app / dashboard / notification} screen, minimal interface not copying a real brand. Values: {list}. "{key value}" circled in red. |
| **Existing meme** | The mechanism matches a meme the audience knows | Not generated here: route to linkedin-image-meme. |
| **Infographic** | The post holds two numbers, two prices, a before and after or a visible-versus-hidden gap | Not generated here: route to linkedin-image-infographic (variants comparison, before and after, iceberg, in its own catalogue). |

Common to all: vertical 4:5 (1080×1350) by default, readable on mobile, exact text without spelling mistakes, the punchline is the largest text, no real brand logos, no other text.

## Render styles

| Style | Style line for the prompt | Fits |
| --- | --- | --- |
| **House visual** | White background, large black text, red accents, simple clean illustrations. | Recognizable author identity; text-led punchlines |
| **Comic** | Clean simple comic style, bold outlines, expressive faces, white background, red accents. | Stories with emotions and reactions |
| **Realistic photo** | Realistic photo, natural light, smartphone framing, believable people and places. | Realistic absurdity; relatable scenes |
| **3D render** | Soft 3D render, rounded characters, studio lighting, pastel background with red accents. | Light, friendly tone |
| **Flat illustration** | Flat vector illustration, limited palette, geometric shapes, lots of white space. | Clean explanations, comparisons |
| **Hand sketch** | Black ink hand-drawn sketch on white paper, slightly imperfect lines, red marker highlights. | Whiteboard feel, ideas and diagrams |
| **Pixel art** | Retro 16-bit pixel art, limited palette, crisp pixels, large pixel font. | Developer and gaming nostalgia |

When the user does not name a style, recommend the one that best fits the post and the author's playbook, and show 2 alternatives. Realistic photos must not show a recognizable real person unless the user supplies their own image and rights.

## Checks

After generation: exact text and accents, panel or column order, the punchline readable on mobile, nothing cropped, no logo, same character across panels.
