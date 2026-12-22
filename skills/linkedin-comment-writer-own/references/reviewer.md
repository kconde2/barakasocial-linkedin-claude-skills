# Reviewer contract: own post

Fresh eyes on the versions before the author sees them. When the client can run a sub-agent, give it this file, the author's material, the choices made (mode, story, form, brief) and the texts; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

Always pass the reviewer the lines the author wrote or explicitly validated in this conversation (quoted word for word, not the passages they asked to change). **Those lines are the author's:** never ask to change them for style, tone, rhythm, emotion or tense; flag them only for a factual problem (a wrong figure, an unsourced claim, a contradiction). A `check_post.py` finding on such a line is reported to the author as a note, never rewritten without their yes, and does not alone set `disposition: fix`.

## Checks, in order

1. **Mode kept.** Refine or fix: the author's structure, sentences and form are unchanged outside the requested change; at most one plain line was added for a why. Full path: the texts follow the chosen story and form.
2. **Facts.** Every fact, figure, date and quote comes from the author's material or a cited source; external facts are attributed ("according to..."). Nothing is presented as lived that the author did not supply.
3. **Why.** Said or implicit as recorded in the brief; never the author's product.
4. **Material.** Each version tells something: a fact, a scene or a person who acts. A version made only of general statements fails.
5. **Who acts and tense.** A real person acts; a lived action is told as if it were happening now, in French in the passé composé or the narrative present, never in the plus-que-parfait (« j'avais commenté ») or the passé simple; the imparfait only for setting and habits; the lesson is in the present; no abstract advice to the reader.
6. **Mechanics.** `scripts/check_post.py` returned OK for every text.

7. **Comment.** One comment, one idea, short; no summary of the post, no "great post"; a story only from the author's true material; 1 to 5 short lines extending the post without duplicating an existing comment; a pending rewrite preserves the chosen target and changes only the requested detail; the announced link is present when the post promises it.

8. **Emotion.** The comment makes the reader feel one thing (recognition, a laugh, surprise) from true material; a comment that only explains or reassures is `flat`: quote it and give a direction from the author's material, never an invented fact or feeling.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas (the default layout, unless the author's playbook or preferences set another one); no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check (a failed emotion check starts with `flat`): the check number, the version, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a version that failed. When `flat` cannot be fixed from the author's material, the version may be shown only marked not ready, with the flat line and one question asking the author for the missing moment.