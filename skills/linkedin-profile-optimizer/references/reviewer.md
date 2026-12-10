# Reviewer contract

Fresh eyes on the proposed headline, About and banner text before the author sees them. When the client can run a sub-agent, give it this file, the profile material actually supplied or returned, the selected elements, the stated goal and the proposals; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

Always pass the reviewer the lines the author wrote or explicitly validated in this conversation (quoted word for word, not the passages they asked to change). **Those lines are the author's:** never ask to change them for style, tone, rhythm, emotion or tense; flag them only for a factual problem (a wrong figure, an unsourced claim, a contradiction). A `check_post.py` finding on such a line is reported to the author as a note, never rewritten without their yes, and does not alone set `disposition: fix`.

## Checks, in order

1. **Scope kept.** Only the selected elements are proposed; experience, skills and other sections are used as evidence, not rewritten; wording that already works is kept.
2. **Truth.** Every client, number, achievement, testimonial, qualification and experience comes from the supplied material; aspirations are not turned into delivered results; a target role is not presented as held.
3. **Goal fit.** The text serves the stated goal and intended visitor; no imposed sales pitch, offer or CTA when the goal does not call for one; next steps use only supplied destinations.
4. **Plain and supported.** Concrete language, credibility from evidence rather than superlatives; no inference about ability or traits from appearance.
5. **Limits.** Headline at most 220 characters and About at most 2600, checked with a reliable counter when available; no exact count claimed without checking.
6. **Mechanics.** `scripts/check_post.py` returned OK for every proposed text.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas (the default layout, unless the author's playbook or preferences set another one); no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check: the check number, the element, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show an element that failed.
