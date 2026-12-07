# Reviewer contract

Fresh eyes on the versions before the author sees them. When the client can run a sub-agent, give it this file, the author's material, the choices made (mode, angle, story, form, brief), the texts, the mechanical check result and the exact source excerpts with references for load-bearing claims. Include qualifiers such as whether a figure is an average or under what conditions it was measured: a source summary can omit the very words the reviewer needs to check. It reads only this material, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

Always pass the reviewer the lines the author wrote or explicitly validated in this conversation (quoted word for word, not the passages they asked to change). **Those lines are the author's:** never ask to change them for style, tone, rhythm, emotion or tense; flag them only for a factual problem (a wrong figure, an unsourced claim, a contradiction). A `check_post.py` finding on such a line is reported to the author as a note, never rewritten without their yes, and does not alone set `disposition: fix`.

## Checks, in order

1. **Mode kept.** Refine or fix: the author's structure, sentences and form are unchanged outside the requested change; at most one plain line was added for a why. Full path: the texts follow the chosen angle, story and form (the post opens the chosen angle's discussion, not a neighbouring one).
2. **Facts.** Every fact, figure, date and quote comes from the author's material or a cited source; external facts are attributed ("according to..."). Nothing is presented as lived that the author did not supply. Keep testimony with the person who gave it: what a speaker says another person heard or saw does not establish how that other person felt.
3. **Why.** Said or implicit as recorded in the brief; never the author's product.
4. **Material.** Each version tells something: a fact, a scene or a person who acts. A version made only of general statements fails.
5. **Who acts and tense.** A real person acts; a lived action is told as if it were happening now, in French in the passé composé or the narrative present, never in the plus-que-parfait (« j'avais commenté ») or the passé simple; the imparfait only for setting and habits; the lesson is in the present; no abstract advice to the reader.
6. **Mechanics.** `scripts/check_post.py` returned OK for every text.

7. **Emotion.** The brief names the target emotion and, when there is one, who or what stands opposite. Each version makes the reader feel it, through the text or the image. A version that only explains, lists or reassures, or leans on generic hope or motivation, is `flat`: quote the passage and give a direction drawn from the author's material (a scene, a line someone said, a figure, what stands opposite), never an invented fact or feeling. Emotion does not save a post about the author's own tool or with a link: say so rather than pushing for more emotion.

8. **Understood in 1 second.** Each block is understood on first reading: who does what and what it changes, with no re-reading and no ambiguous wording (for example "at the same price" can mean the day rate or the total). The open question set by the opening stays open until the payoff: understood at once, not resolved at once. Quote the block that needs re-reading or the line that answers the question too early.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas, as the author writes; no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check (a failed emotion check starts with `flat`): the check number, the version, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a version that failed. When `flat` cannot be fixed from the author's material, the version may be shown only marked not ready, with the flat line and one question asking the author for the missing moment.
