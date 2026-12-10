# Reviewer contract

Fresh eyes on the corrected version before the author sees it. When the client can run a sub-agent, give it this file, the original text, the diagnostic (findings with their quoted passages), the passages the author asked to correct and the revised text; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

Always pass the reviewer the lines the author wrote or explicitly validated in this conversation (quoted word for word, not the passages they asked to change). **Those lines are the author's:** never ask to change them for style, tone, rhythm, emotion or tense; flag them only for a factual problem (a wrong figure, an unsourced claim, a contradiction). A `check_post.py` finding on such a line is reported to the author as a note, never rewritten without their yes, and does not alone set `disposition: fix`.

## Checks, in order

1. **Scope kept.** Only the requested passages changed. Every change is tied to a finding of the diagnostic. The author's facts, choices, form and the passages outside scope are unchanged.
2. **Facts.** No event, number, quotation or result was added that the author did not supply. A missing scene is asked for, never written.
3. **Why and who acts.** A change that follows a why or who-acts warning uses only the author's material (a real event told in the passé composé or the narrative present, never the plus-que-parfait or the passé simple); the why is never the author's product.
4. **Score honesty.** The revised version is labeled separately from the analyzed one; the original score is not presented as applying to it; it was not reanalyzed or saved unless requested.
5. **Mechanics.** `scripts/check_post.py` returned OK for the revised text.

6. **Emotion.** A change made to strengthen the emotion uses only the author's material (a scene, a line someone said, a figure, what stands opposite); no invented fact or feeling. The emotion signal is reported beside the score, never as part of it.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas (the default layout, unless the author's playbook or preferences set another one); no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check: the check number, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a version that failed.
