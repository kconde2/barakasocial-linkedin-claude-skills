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

## Confirmed
| Pattern | Evidence (post ids, results) | Since |

## Hypotheses
| Pattern | Evidence (post ids, results) | Since |

## Dropped
| Pattern | Why | Date |
```

Mode: `proven only` limits proposals to Confirmed patterns (the author tests new ones on request); `explore` (default) also proposes one direction outside the playbook.

Status rules:
- **Hypothesis**: seen once, or only among top posts.
- **Confirmed**: clearly more frequent among top posts than among weak posts, in at least two reviews.
- **Dropped**: contradicted by results. Keep the line so it is not retested.

Only linkedin-performance-review proposes changes to the playbook, and only the user approves them. linkedin-image-finder and the `linkedin-image-*` specialists read it.

## Journal

Same folder, `visual-journal.md` by default. One entry per visual decision, appended at the end, only with the user's agreement:

```markdown
## {date} · post {id or first line}
- Post ready: yes / fixed first / no
- Image needed: useful / optional / harmful
- Image type: meme / infographic / generated image
- Style: {style, infographic variant or meme}
- Reason for the choice: {user's words}
- Prompt: {final prompt}
- Published: yes/no, date
```

Never store credentials, private messages or other people's personal data in either file.
