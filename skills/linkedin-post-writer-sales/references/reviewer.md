# Reviewer contract

Fresh eyes on the versions before the author sees them. When the client can run a sub-agent, give it this file, the author's material, the choices made (mode, story, form, brief) and the texts; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

## Checks, in order

1. **Mode kept.** Refine or fix: the author's structure, sentences and form are unchanged outside the requested change; at most one plain line was added for a why. Full path: the texts follow the chosen story and form.
2. **Facts.** Every fact, figure, date and quote comes from the author's material or a cited source; external facts are attributed ("according to..."). Nothing is presented as lived that the author did not supply.
3. **Why.** Said or implicit as recorded in the brief; never the author's product.
4. **Material.** Each version tells something: a fact, a scene or a person who acts. A version made only of general statements fails.
5. **Who acts and tense.** A real person acts; a past event is told in the past; no abstract advice to the reader.
6. **Mechanics.** `scripts/check_post.py` returned OK for every text.

7. **Sales beats.** Each version holds the 5 beats in order (human story in tension, why, turn, true proof, agreed offer and link). Check the same scope on both sides of any measured before/after; extra steps with no baseline stay outside the comparison. Check that the transition into the offer does not credit the product with an unconfirmed role or causal effect. Verify figures and commercial details against the recorded sources. A price explicitly omitted by the author is not a defect; flag only required details still missing.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas, as the author writes; no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check: the check number, the version, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a version that failed.
