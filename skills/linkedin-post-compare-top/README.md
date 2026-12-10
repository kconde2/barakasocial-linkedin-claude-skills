# LinkedIn Post Compare Top

**Corentin · Comparer**, the comparer of your [editorial team](../../README.md#your-editorial-team), who puts your draft next to your best posts.

[← All skills](../../README.md) · [Français](README.fr.md)

One question: this draft, compared with my best posts of the same type, where does it stand? Post Compare Top finds your draft's family (topic, form, opening, who speaks), puts it next to 3 to 5 of your published posts of the same family with their real impressions, checks the ingredients your playbook confirms, then gives one priority fix.

**Requires:** a BarakaSocial account and its MCP connector to read your draft and your published posts. Without a connector, paste your draft and your reference posts with their impressions. Works best with a writing playbook built by [Performance Review](../linkedin-performance-review/README.md).

[Install](#install) · [Use](#use) · [Copyable examples](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-post-compare-top in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-post-compare-top
Use the repository version and copy SKILL.md with the entire references/ and scripts/ folders.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.33 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-post-compare-top.zip) once this version is published, then import the complete archive into skill management. It contains `SKILL.md` with three references (process, profile, personalization) and its workflow script. Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

<a id="use"></a>
## Use the skill

```text
Use linkedin-post-compare-top on post [postId].
Compared with my best posts of the same type, where does it stand?
```

**What you get:** first the draft's family on 4 lines (topic, form, opening mechanism, posture), each with the quoted line. Then two tables.

The reference family, one row per published post:

| Column | What it says |
| --- | --- |
| Post | The start of its first line |
| Impressions | The real figure read in BarakaSocial, flagged when older than 7 days |
| Date | Its publication date |
| What its opening does | A figure, a line someone said, a scene, a contrast… |
| Close by | Topic or form |

The ingredients of your best posts, one row per confirmed line of your playbook:

| Column | What it says |
| --- | --- |
| Ingredient | The confirmed playbook line |
| Best / weakest | Its rates in the playbook |
| In this post | ✅ present, ❌ absent, ⚠️ partial |
| Quoted line | The line of the draft concerned |

Then a one-sentence verdict and one priority fix. It looks first for the smallest fix that needs no new fact (often moving your best line up to the opening, or cutting a passage that repeats). It shows the corrected version only when it invents nothing. When the real fix needs a fact your draft does not hold (a lived scene, a line someone said, a figure), it asks you the exact question instead of writing.

**The rules it follows:**

- It reads only the post you name and your published posts with their statistics, for this comparison. Nothing else.
- A statistic is an observation, never a cause.
- Only the confirmed lines of your playbook count as ingredients. Hypotheses stay hints.
- No reach or score prediction. A range, if shown, is your usual spread, never a forecast.
- Nothing invented: no fact, figure, line or scene. Every inference is marked as such.
- The corrected version respects your voice and what you avoid, as noted in your profile.
- When your scheduled draft goes out within 48 hours, it says so first.
- Nothing is written to your account.

**Next step:** the end of the message lists the possible next steps, numbered, recommended first: apply the fix with Post Writer (which updates the post only after your yes), give the missing fact, run the official analysis with Post Analyzer, or stop. Answer with a number or your own words; "go" opens the choice card. No other action is accepted: this skill never saves or schedules anything itself.

**Where you are:** every answer starts with the step line followed by the trail of the flow (✓ done, – skipped, ● current, ○ to do).

<a id="examples"></a>
## Copyable requests

### A saved draft

```text
Use linkedin-post-compare-top on post [postId].
```

### A pasted text

```text
Use linkedin-post-compare-top.
Here is my draft: [text]. Compare it with my best posts of the same type.
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
