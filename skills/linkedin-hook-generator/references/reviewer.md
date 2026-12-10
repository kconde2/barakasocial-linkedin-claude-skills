# Reviewer contract

Fresh eyes on the hooks (and on the grafted post) before the author sees them. When the client can run a sub-agent, give it this file, the original post, any source the author picked, the settings (count, types) and the hooks with their table, or the grafted post; it reads only these, edits nothing and returns the format below. Without a sub-agent, run the same list yourself, honestly, before showing anything.

Always pass the reviewer the lines the author wrote or explicitly validated in this conversation (quoted word for word, not the passages they asked to change). **Those lines are the author's:** never ask to change them for style, tone, rhythm, emotion or tense; flag them only for a factual problem (a wrong figure, an unsourced claim, a contradiction). A `check_post.py` finding on such a line is reported to the author as a note, never rewritten without their yes, and does not alone set `disposition: fix`.

## Checks, in order

1. **Built from the post.** Each hook uses only the post's own facts, numbers, words, scene or point, or a source the author picked; no invented number, quote, client, result, memory, emotion or drama.
2. **One second.** Each hook is understood in one second: subject and reason to read on are clear without the rest. It names or evokes **who** it is for (the reader recognizes themselves or someone stands opposite) and a **promise** (what reading on brings).
3. **Promise kept.** The body delivers what each hook promises; a risk is flagged in the table when it may not.
4. **Settings respected.** The requested count and types; no type forced where the material does not hold it; a contrarian alone or a flat statement is marked as risky unless the author's playbook says otherwise.
5. **Graft intact.** For a grafted post: only the opening changed, plus a flagged transition of one or two lines at most; the rest is word for word.
6. **Mechanics.** `scripts/check_post.py` returned OK for every hook and the grafted post.

- **Layout.** A new line after each sentence (two short linked sentences at most on one line), a blank line between most sentences or ideas (the default layout, unless the author's playbook or preferences set another one); no dense block of several sentences on one line.

## Output

First line, one word: `disposition: show` or `disposition: fix`. Then one line per failed check: the check number, the hook, the quoted passage, the fix. `fix` means correct and run the review again before showing; never show a hook that failed.
