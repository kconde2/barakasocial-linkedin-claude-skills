# Reviewer contract

Fresh eyes on the takeaway line candidates before the author sees them. When the client can run a sub-agent, give it this file, the original post, any external source the author picked, the verdict and the candidates with their modified posts; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

Always pass the reviewer the lines the author wrote or explicitly validated in this conversation (quoted word for word, not the passages they asked to change). **Those lines are the author's:** never ask to change them for style, tone, rhythm, emotion or tense; flag them only for a factual problem (a wrong figure, an unsourced claim, a contradiction). A `check_post.py` finding on such a line is reported to the author as a note, never rewritten without their yes, and does not alone set `disposition: fix`.

## Checks, in order

1. **One line only.** Each modified post is identical to the original except for the one added or replaced line (two only if the author asked); the opening is unchanged.
2. **Built from the post.** Each line condenses only the post's own facts, numbers, words, scene or point, or an external source the author picked, labelled with source and date; no invented number, quote, client, result, memory or emotion.
3. **Stands alone.** Each line makes sense and says something worth repeating once lifted out of the post; it does not contradict or overstate the post.
4. **Real choice.** The devices vary; contrast only where the post holds a real opposition; no motivational slogan, no rhyme for its own sake; no line the author already rejected.
5. **Placement.** Each candidate quotes the exact line it follows or replaces.
6. **Mechanics.** `scripts/check_post.py` returned OK for every line and every modified post.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas (the default layout, unless the author's playbook or preferences set another one); no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check: the check number, the candidate, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a candidate that failed.
