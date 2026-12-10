# LinkedIn Angle Finder

**Angèle · Angles**, the angle finder of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

You already have the material (a news item, notes, a story, a draft, a chosen topic). Angle Finder turns it in every direction and shows you the 5 to 6 genuinely different posts it holds, before anything is written. It also shows up to 3 strong angles to unlock: each lacks only one fact, which it asks you for.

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

**In Claude with ZIP import:** download the [preview.34 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.34/linkedin-angle-finder.zip) once that release is published, and upload the complete archive through skill management. It contains `SKILL.md` with four references (process, profile, personalization, levers) and its workflow script. Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

<a id="use"></a>
## Use the skill

```text
Use linkedin-angle-finder.
Here is my material: [news with its source, notes or story]. Find the angles before I write.
```

**What an angle is.** What the post is really about: the discussion it opens and the punchline it ends on. Two angles are different only if the post would open another discussion and end on another punchline. Telling the same point as a joke, a dialogue or a timeline is not another angle: that is the form and the voice, chosen later by Post Writer.

**What you get:** two tables. First the possible angles, which your material supports, one row per angle:

| Column | What it says |
| --- | --- |
| Angle | Its short name |
| What the post is really about | One sentence |
| Target emotion | Laughter, recognition, pride, anger, compassion, curiosity, surprise or another strong emotion from the [levers catalogue](references/leviers.md) (in French), and the fact of your material it comes from |
| Open question | What the reader understands at once but only sees answered at the payoff (what keeps them reading) |
| Reader action | Share, comment or disagree, and what the comment might say |
| Risk or missing fact | For example your own lived scene, or your position on the debate; `stronger with: <fact>` when one more fact would strengthen it |

Below it, the angles to unlock (3 at most): strong, but one precise fact is missing. For each: the angle, what the post would really be about, the target emotion, the missing fact asked as an exact question and where it would come from (you or an external source). An angle to unlock is never written while the fact is missing. An angle whose fact nobody can supply (what a third party felt or thought) is not shown. An angle to unlock that opens the same discussion as a possible angle is not added: it becomes that angle's "stronger with" note.

Then one recommended angle with its reason in one line. You choose with your client's native question buttons: a possible angle, an angle to unlock, other angles, your own angle or stop. If you pick an angle to unlock, it asks you the missing-fact question, waits for your answer, then continues: the angle then becomes a possible angle. Choosing is not a request to write.

**Example (synthetic).** News: an accountant at a small firm moves to a 4-day week on full pay; the boss says part of the AI gains should go back to the workers. Six distinct angles: what a freelancer invoices when AI makes them deliver faster; why only 5 out of 20 employees get the freed time; the employee better off than the freelancer; the freelancer who waits for nobody (fewer days if each day is worth more); the time we refill as soon as we save it; and, to validate, the gain belongs to the client.

**Rules it follows:**

- The emotion comes from a fact, a scene, a figure or a line someone said in your material. Never an invented outrage or enemy.
- Every fact keeps its provenance: sourced (with its reference), lived by you, your position, or an inference marked as such. No invented scene, figure or quote.
- A stance you have not confirmed is marked "to validate" and is never written as your view.
- Understood in 1 second is not resolved in 1 second: no ambiguous wording ("at the same price" can mean the day rate or the total), and the open question stays open until the payoff. Both are only proven on the written text; the angle makes them possible.
- Fewer than 5 angles when your material honestly supports fewer, never padding.
- Your material goes through every family of the [levers catalogue](references/leviers.md) (strong emotion, curiosity, surprise, relevance, value, proof, identity, conflict or opinion). A lever that only tells the same point another way is not an angle.
- Your private writing playbook (`~/.config/barakasocial/writing-playbook.md`) is read, never changed, to prefer the mechanisms that work for you. Its warnings override the levers catalogue.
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
