# Reviewer contract: external post

Fresh eyes on the versions before the author sees them. When the client can run a sub-agent, give it this file, the author's material, the choices made (mode, story, form, brief) and the texts; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

Always pass the reviewer the lines the author wrote or explicitly validated in this conversation (quoted word for word, not the passages they asked to change). **Those lines are the author's:** never ask to change them for style, tone, rhythm, emotion or tense; flag them only for a factual problem (a wrong figure, an unsourced claim, a contradiction). A `check_post.py` finding on such a line is reported to the author as a note, never rewritten without their yes, and does not alone set `disposition: fix`.

## Checks, in order

- **Anchor.** Identify the specific passage and the contribution. Reject interchangeable praise, paraphrase or any pitch. Do not impersonate the original author.
- **Stance.** 1 to 8 lines. Ground disagreement fairly, humour without ridicule and support in a precise reason. Experience must be supplied by the user. No invented thread.

- **Facts and voice.** No invented memories, figures or quotes. Keep the author's register. French action in passé composé or narrative present, never in the plus-que-parfait or passé simple; the imparfait only for setting and habits.
- **Emotion.** Flag generic filler as `flat`. Ground the correction in the exchange, never an invented fact or feeling. A clear factual answer need not dramatize anything.
- **Delivery.** One local checked text for copying, no connector action, no hashtags, bait or unsolicited link.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check (a failed emotion check starts with `flat`): the check number, the version, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a version that failed. When `flat` cannot be fixed from the author's material, the version may be shown only marked not ready, with the flat line and one question asking the author for the missing moment.