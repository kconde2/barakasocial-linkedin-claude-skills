# Private visual playbook and journal

The playbook records what has worked for one author. It is private: never package it in a skill, publish it, or copy one author's playbook to another.

## Location

In a local file-capable client, use the path the user chose. Otherwise you may check the single conventional path `~/.config/barakasocial/visual-playbook.md`, subject to the client's file permissions. Do not search unrelated personal files. A missing file is normal. Report an unreadable file without overwriting it.

Without persistent file access, keep notes in the conversation or give the user a file to keep. Do not promise cross-session memory.

## Playbook format

```markdown
# Visual playbook: {author}

Reader: {who the posts are for}
Tone: {e.g. humour, self-mockery}
Visual identity: {colours, format}
Mode: {proven only | explore}

## Winning layouts (apply by default)
| Pattern | Evidence (post ids, results) | Since |

## Confirmed
| Pattern | Evidence (post ids, results) | Since |

## Hypotheses
| Pattern | Evidence (post ids, results) | Since |

## Dropped
| Pattern | Why | Date |
```

Mode: `proven only` limits proposals to Confirmed patterns (the author tests new ones on request); `explore` (default) also proposes one direction outside the playbook.

`## Winning layouts (apply by default)` is optional. Its lines are patterns proven by the author's own data that the image skills apply by default, without asking again: ranking search results, choosing templates and variants, cutting prompts into panels (see [the panel layouts](panels.md)). Same table format as Confirmed; a short paragraph may follow the table (for example layouts ranked from strongest to weakest). The user keeps control: asking for "something else" or naming another layout overrides it for this image. When a proposal departs from a Winning layouts line, say so in one line.

Status rules:
- **Hypothesis**: seen once, or only among top posts.
- **Confirmed**: clearly more frequent among top posts than among weak posts, in at least two reviews.
- **Dropped**: contradicted by results. Keep the line so it is not retested.
- **Winning layout**: a Confirmed pattern about cutting or composing the image that the author agreed to apply by default. linkedin-performance-review may propose it; it moves there only with the author's agreement.

Only linkedin-performance-review proposes changes to the playbook, including new or removed Winning layouts lines, and only the user approves them. linkedin-image-finder and the `linkedin-image-*` specialists read it.

## Journal

Same folder, `visual-journal.md` by default. One entry per visual decision, appended at the end, only with the user's agreement:

```markdown
## {date} · post {id or first line}
- Post ready: yes / fixed first / no
- Image needed: useful / optional / harmful
- Image type: meme / infographic / generated image
- Style: {style, infographic variant or meme}
- Layout: {panel layout, or single image}
- Reason for the choice: {user's words}
- Prompt: {final prompt}
- Published: yes/no, date
```

Never store credentials, private messages or other people's personal data in either file.
