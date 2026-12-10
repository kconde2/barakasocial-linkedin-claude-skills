# Reviewer contract

Fresh eyes on the versions before the author sees them. When the client can run a sub-agent, give it this file, the author's material, the choices made (mode, story, form, brief) and the texts; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

Always pass the reviewer the lines the author wrote or explicitly validated in this conversation (quoted word for word, not the passages they asked to change). **Those lines are the author's:** never ask to change them for style, tone, rhythm, emotion or tense; flag them only for a factual problem (a wrong figure, an unsourced claim, a contradiction). A `check_post.py` finding on such a line is reported to the author as a note, never rewritten without their yes, and does not alone set `disposition: fix`.

## Checks, in order

1. **Mode kept.** Refine or fix: the author's structure, sentences and form are unchanged outside the requested change; at most one plain line was added for a why. Full path: the texts follow the chosen story and form.
2. **Facts.** Every fact, figure, date and quote comes from the author's material or a cited source; external facts are attributed ("according to..."). Nothing is presented as lived that the author did not supply.
3. **Why.** Said or implicit as recorded in the brief; never the author's product.
4. **Material.** Each version tells something: a fact, a scene or a person who acts. A version made only of general statements fails.
5. **Who acts and tense.** A real person acts; a lived action is told as if it were happening now, in French in the passé composé or the narrative present, never in the plus-que-parfait (« j'avais commenté ») or the passé simple; the imparfait only for setting and habits; the lesson is in the present; no abstract advice to the reader.
6. **Mechanics.** `scripts/check_post.py` returned OK for every text.

7. **Sales beats.** Each version holds the 5 beats in order (human story in tension, why, turn, true proof, agreed offer and link). Check the same scope on both sides of any measured before/after; extra steps with no baseline stay outside the comparison. Check that the transition into the offer does not credit the product with an unconfirmed role or causal effect. Verify figures and commercial details against the recorded sources. A customer quote is word for word from a source checked in this session, with the first name by default; a cut is marked « […] » and keeps the meaning; a rephrased quote fails; a review written about another product than the one sold is flagged. A price explicitly omitted by the author is not a defect; flag only required details still missing.

8. **Emotion.** The brief names the target emotion and, when there is one, who or what stands opposite. Each version makes the reader feel it, through the text or the image. A version that only explains, lists or reassures, or (by default, unless the author's playbook shows it works for them) leans on generic hope or motivation, is `flat`: quote the passage and give a direction drawn from the author's material (a scene, a line someone said, a figure, what stands opposite), never an invented fact or feeling. By default, emotion does not save a post about the author's own tool or with a link: say so rather than pushing for more emotion, unless the author's playbook shows otherwise.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas (the default layout, unless the author's playbook or preferences set another one); no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check (a failed emotion check starts with `flat`): the check number, the version, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a version that failed. When `flat` cannot be fixed from the author's material, the version may be shown only marked not ready, with the flat line and one question asking the author for the missing moment.
