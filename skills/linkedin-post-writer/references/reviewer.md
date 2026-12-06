# Reviewer contract

Fresh eyes on the versions before the author sees them. When the client can run a sub-agent, give it this file, the author's material, the choices made (mode, story, form, brief), the texts, the mechanical check result and the exact source excerpts with references for load-bearing claims. Include qualifiers such as whether a figure is an average or under what conditions it was measured: a source summary can omit the very words the reviewer needs to check. It reads only this material, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

## Checks, in order

1. **Mode kept.** Refine or fix: the author's structure, sentences and form are unchanged outside the requested change; at most one plain line was added for a why. Full path: the texts follow the chosen story and form.
2. **Facts.** Every fact, figure, date and quote comes from the author's material or a cited source; external facts are attributed ("according to..."). Nothing is presented as lived that the author did not supply. Keep testimony with the person who gave it: what a speaker says another person heard or saw does not establish how that other person felt.
3. **Why.** Said or implicit as recorded in the brief; never the author's product.
4. **Material.** Each version tells something: a fact, a scene or a person who acts. A version made only of general statements fails.
5. **Who acts and tense.** A real person acts; a past event is told in the past; no abstract advice to the reader.
6. **Mechanics.** `scripts/check_post.py` returned OK for every text.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas, as the author writes; no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check: the check number, the version, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a version that failed.
