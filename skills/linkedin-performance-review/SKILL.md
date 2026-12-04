---
name: linkedin-performance-review
description: Compare an author's best and weakest LinkedIn posts through the BarakaSocial MCP (topics, forms, openings, habits and images) to find what actually makes the difference, then propose updates to the author's private writing and visual playbooks. Read-only on the account. Use for weekly or monthly reviews, "what worked?" questions, or to build a first playbook.
metadata:
  version: "0.1.0-preview.19"
  author: BarakaSocial
---

# Review what worked

The author's published posts and their statistics are the source of truth. Rules, habits and guardrails, including ones already written in a playbook, are hypotheses until the data supports them. Keep the result simple: a few patterns with evidence, not a rulebook. Respond in the user's language.

## Requirements

Discover the BarakaSocial MCP tools and inspect their current schemas. This review needs `list_posts` (full view, or `get_post`, for texts) and `get_post_images` for images. If the MCP is missing or authorization fails, explain what is missing and stop. Never invent statistics.

Read-only: do not save, modify, schedule, publish or delete posts, images or campaigns.

## 1. Choose the scope

Use the user's period, or the last 30 days for a routine review. To build a first playbook, use all posts of the last 12 to 24 months. If the user names a week or specific posts, review those and compare them with the rest of the period. Keep only posts whose statistics were read at least 7 days after publication and say how many were excluded. Fewer than 3 days of data never supports a judgment.

## 2. Select the groups

Audiences grow, so compare each post with its own period: divide its impressions by the median of its quarter (or month for short reviews). Take the top 15% and bottom 15% by that ratio, or the top and bottom 10 for small sets. Also look at reactions and comments: a post can lose on reach and win on engagement.

## 3. Describe each post

Label posts without looking at their group, to avoid bias. Record:

- **Topic**: what it is about, including whether it is about the platform itself, writing posts, or the author's own product or offer.
- **Form**: the form from linkedin-post-writer's catalogue when installed (line and comeback, confession, calculation, absurd scene…), or a short new name.
- **Opening**: first line; whether someone or something is opposite the reader in the first lines.
- **Text habits**: concrete money or numbers, punchline at the end, humour, promotion or external link, list structure, length, form of address.
- **Image** when present: none or its style (house visual, comic panels, realistic photo, side-by-side comparison, fake screen, existing meme, raw screenshot, infographic, other) and whether the punchline is visible on it. View each image before describing it; if images cannot be viewed, say so.
- **Context**: other posts the same day, saturated news.

## 4. Compare

A pattern counts only if it is clearly more frequent among the best posts **than** among the weakest. Give both percentages. Look for counter-examples: a weak post with every "winning" trait points to another cause. Do not attribute to the image what the text, a link or the calendar explains. Few posts mean weak evidence: say so.

Test the author's existing rules and guardrails the same way. Flag those the data does not support so the author can drop them: extra rules make texts smoother, not better.

## 5. Report and propose

Report the groups compared, a short table of patterns with both percentages and post ids, counter-examples, and existing rules the data does not support. Then propose at most five changes per playbook: add a hypothesis, confirm one, drop one, promote a form from "to test" to "confirmed".

Status rules, for both playbooks:
- **Hypothesis**: seen once, or only among the best.
- **Confirmed**: clearly more frequent among the best than among the weakest, in at least two reviews.
- **Dropped**: contradicted or unsupported. Keep one line so it is not retested.

Compare past choices recorded in the visual journal (see linkedin-image-finder) with their results when it exists.

## 6. Update only with approval

Playbooks are private and live outside any skill: `~/.config/barakasocial/writing-playbook.md` (topics, forms, openings, habits) and `~/.config/barakasocial/visual-playbook.md` (images), or paths the user chose. Read them first. Write only approved changes, preserving existing entries and dates. Never package or publish a playbook. Report the paths and the changes written, or that nothing was saved.

Writing playbook format:

```markdown
# Writing playbook: {author}

Reader: {who the posts are for}
Source: {period, number of posts compared, review date}

## Confirmed
| Pattern | Best | Weakest | Evidence (post ids) | Since |

## Forms
| Form | Status (confirmed / to test / dropped) | Evidence | Since |

## Hypotheses
| Pattern | Best | Weakest | Evidence | Since |

## Dropped or unsupported
| Rule or pattern | Why | Date |
```

## Next step

Follow [the shared process](references/process.md). After the report (and the approved playbook updates, if any), propose the next steps in one question, recommended first, plus "stop here": find the next topic with the updated playbooks (linkedin-topic-finder), write a post (linkedin-post-writer), rework a weak post as a new draft (linkedin-post-writer; a published post is never modified). This skill stays read-only: it never saves itself.
