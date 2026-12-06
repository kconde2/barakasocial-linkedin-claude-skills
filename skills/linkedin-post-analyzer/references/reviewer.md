# Reviewer contract

Fresh eyes on the corrected version before the author sees it. When the client can run a sub-agent, give it this file, the original text, the diagnostic (findings with their quoted passages), the passages the author asked to correct and the revised text; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

## Checks, in order

1. **Scope kept.** Only the requested passages changed. Every change is tied to a finding of the diagnostic. The author's facts, choices, form and the passages outside scope are unchanged.
2. **Facts.** No event, number, quotation or result was added that the author did not supply. A missing scene is asked for, never written.
3. **Why and who acts.** A change that follows a why or who-acts warning uses only the author's material (a real event told in the past tense); the why is never the author's product.
4. **Score honesty.** The revised version is labeled separately from the analyzed one; the original score is not presented as applying to it; it was not reanalyzed or saved unless requested.
5. **Mechanics.** `scripts/check_post.py` returned OK for the revised text.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas, as the author writes; no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check: the check number, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a version that failed.
