# LinkedIn Comment Writer

**Côme · Comments**, the community manager of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

Write the first comment under your own post: what the post does not say, or a short true story, funny or told seriously. One comment, ready to copy, reworked until you like it.

**Requires:** the post (its text, or its BarakaSocial id when the connector is available) and, if you have one, a true memory that fits. No BarakaSocial account needed; with the connector, the comment can be saved as the post's first comment. Works best with a profile filled by [Onboarding](../linkedin-onboarding/README.md) (who you are, target, voice).

[Install](#install) · [Use](#use) · [Copyable examples](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-comment-writer in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-comment-writer
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.34 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.34/linkedin-comment-writer.zip), and upload the complete archive through skill management. It contains `SKILL.md` with three references (process, profile, personalization). Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

<a id="use"></a>
## Use the skill

```text
Use linkedin-comment-writer.
Write the first comment for this post: [post]
```

**Three flows:**

| Flow | Status |
| --- | --- |
| First comment under your own post (default) | Available |
| Additional comment under your own post | A follow-up, clarification or source. Copy it or manage it with BarakaSocial |
| Reply to someone's comment | Available: you paste the comment, the skill detects its type (question, agreement, nuance, joke, hostile criticism) and asks you to confirm it. To copy, never saved |

Without a named flow, the skill first asks "What do you want to do?".

**The 5 steps of the first comment:**

| Step | What it does |
| --- | --- |
| 1. Read the post | The text you supply or the BarakaSocial post (image included). It notes what the post leaves out and whether it announces a link "in the comments": that link is then mandatory, asked if unknown, never invented |
| 2. One question | The angle (what the post does not say, recommended; a funny story, funny tone; a funny story told seriously) and, optionally, a true memory that fits. Without one, the comment stays an observation |
| 3. Write one comment | 1 to 5 short lines in your voice, shown in a card with a Copy button (Hermes) or in a `text` code block (terminals) |
| 4. Do you like it? | Asked in the chat once the comment is shown. "Adjust" changes only what you name and shows the full comment again, until you like it |
| 5. Save (optional) | As the post's first comment in BarakaSocial, only with your explicit agreement, then checked. Never published |

**Example (synthetic).** The post: a freelance developer tells how a client project was delivered two days early thanks to a simple checklist. Angle chosen: what the post does not say. Material: "no, stay on an observation". The comment adds what the post leaves out (the checklist was born from a missed deadline, and it fits on one sticky note) in three short lines, without "great post" or a summary. The author answers "Adjust: shorter", gets the full comment again in two lines, then "Yes, that's it".

**Rules it follows:**

- One comment, one idea. It extends the post without summarizing it, thanking readers or saying "great post".
- A story is told only from your true material, as if it were happening now (in French, passé composé or narrative present, never plus-que-parfait or passé simple). Without material: an observation, never an invented anecdote.
- It makes the reader feel one thing (recognition, a laugh, surprise); a comment that only explains or reassures is flagged flat.
- The reviewer never asks to change the lines you wrote or validated for style or tone, only for a factual problem.
- A serious story is never told in a joking tone.
- The announced link goes in on its own line. No other link, no hashtags, no engagement bait.
- No invented memory, person, quote, figure or result. The skill never publishes the post itself.

**With a compatible connector:** before publication, the first comment is still just saved with the post with your consent. For additional comments on your personal profile, the skill lists managed comments before drafting. You can edit a pending comment, reschedule it or cancel it without rewriting. Cancellation deletes nothing on LinkedIn.

Before publication, choose a delay of 1 to 20,160 minutes after actual publication. After publication, choose immediate delivery or a future date with a time zone. For each action, check the profile, post, action, exact text and timing. Separate approval is required within 10 minutes of that preview. The skill checks the list afterwards and never retries on uncertainty. You can always copy or stop, even without the connector.

<a id="examples"></a>
## Ready-to-copy requests

### What the post does not say

```text
Use linkedin-comment-writer.
First comment for this post: [post]
Add what the post does not say. Do not invent a memory.
```

### A true story

```text
Use linkedin-comment-writer.
First comment for my BarakaSocial post [id or title].
A funny story told seriously. What happened: [when, who, what].
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
