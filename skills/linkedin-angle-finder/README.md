# LinkedIn Angle Finder

**Margot · Angles**, the angle finder of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

You already have the material (a news item, notes, a story, a draft, a chosen topic). Angle Finder turns it in every direction and shows you the 5 to 6 genuinely different posts it holds, before anything is written.

**Requires:** your material. No BarakaSocial account needed. Works best with a profile filled by [Onboarding](../linkedin-onboarding/README.md) (who you are, target, your positions). [Post Writer](../linkedin-post-writer/README.md) calls it by itself for a new post without a chosen angle; install both.

[Install](#install) · [Use](#use) · [Copyable examples](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-angle-finder in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-angle-finder
Use the repository version and copy SKILL.md with the entire references/ and scripts/ folders.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.27 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.27/linkedin-angle-finder.zip) once that release is published, and upload the complete archive through skill management. It contains `SKILL.md` with three references (process, profile, personalization) and its workflow script. This preview has no automatic update check: update it manually.

<a id="use"></a>
## Use the skill

```text
Use linkedin-angle-finder.
Here is my material: [news with its source, notes or story]. Find the angles before I write.
```

**What an angle is.** What the post is really about: the discussion it opens and the punchline it ends on. Two angles are different only if the post would open another discussion and end on another punchline. Telling the same point as a joke, a dialogue or a timeline is not another angle: that is the form and the voice, chosen later by Post Writer.

**What you get:** one compact table, one row per angle:

| Column | What it says |
| --- | --- |
| Angle | Its short name |
| What the post is really about | One sentence |
| Target emotion | Laughter, recognition, pride, anger, compassion, curiosity or surprise, and the fact of your material it comes from |
| Open question | What the reader understands at once but only sees answered at the payoff (what keeps them reading) |
| Reader action | Share, comment or disagree, and what the comment might say |
| Risk or missing fact | For example your own lived scene, or your position on the debate |

Then one recommended angle with its reason in one line. You choose with your client's native question buttons: an angle, other angles, your own angle or stop. Choosing is not a request to write.

**Example (synthetic).** News: an accountant at a small firm moves to a 4-day week on full pay; the boss says part of the AI gains should go back to the workers. Six distinct angles: what a freelancer invoices when AI makes them deliver faster; why only 5 out of 20 employees get the freed time; the employee better off than the freelancer; the freelancer who waits for nobody (fewer days if each day is worth more); the time we refill as soon as we save it; and, to validate, the gain belongs to the client.

**Rules it follows:**

- The emotion comes from a fact, a scene, a figure or a line someone said in your material. Never an invented outrage or enemy.
- Every fact keeps its provenance: sourced (with its reference), lived by you, your position, or an inference marked as such. No invented scene, figure or quote.
- A stance you have not confirmed is marked "to validate" and is never written as your view.
- Understood in 1 second is not resolved in 1 second: no ambiguous wording ("at the same price" can mean the day rate or the total), and the open question stays open until the payoff. Both are only proven on the written text; the angle makes them possible.
- Fewer than 5 angles when your material honestly supports fewer, never padding.
- Your private writing playbook (`~/.config/barakasocial/writing-playbook.md`) is read, never changed, to prefer the mechanisms that work for you.
- Nothing is written, saved, scheduled or published.

**Next step:** called by Post Writer, it hands the chosen angle back and Post Writer continues with the story and form. Used directly, it offers to write this angle with Post Writer (or Post Writer Sales for a sales angle), to choose another angle or to find other topics with Topic Finder, recommended first, and waits for your choice.

<a id="examples"></a>
## Ready-to-copy requests

### From a news item

```text
Use linkedin-angle-finder.
News: [article or summary, with its source and date].
Give me the different angles, not different ways to tell the same one.
```

### From my draft

```text
Use linkedin-angle-finder.
Here is my draft: [draft]. Which angle is it really on, and which other angles does my material hold?
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
