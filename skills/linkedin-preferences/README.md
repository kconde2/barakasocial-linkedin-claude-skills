# LinkedIn Preferences

**Précilia · Preferences**, the keeper of your preferences in your [editorial team](../../README.md#your-editorial-team), who remembers what you prefer, only once you validated it.

[← All skills](../../README.md) · [Français](README.fr.md)

When you say "I prefer", "always", "never", or correct the form of a text a skill wrote (quotes, wording, layout), Précilia proposes the exact rule to keep, with its scope and an example. You validate, refuse or refine it. Only validated rules go into your profile, and every writing skill then applies them without asking.

**Requirements:** no account. A client that can read and write your private profile (`~/.config/barakasocial/editorial-profile.json`); otherwise you get the rule to copy.

[Install](#install) · [Use](#use) · [Examples to copy](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-preferences in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-preferences
Use the repository version and copy SKILL.md with all references/ and scripts/ folders.
Read the instructions before installing. If this skill already exists,
compare its origin and content before replacing it.
Keep my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.33 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-preferences.zip) once this version is published, then import the whole archive in skill management. Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

<a id="use"></a>
## Use the skill

Run it yourself, or pick "remember a preference" among the next steps offered at the end of Post Writer, Post Writer Sales, Post Writer From Image, Hook Generator, Takeaway Line, Post Analyzer, Post Compare Top or Profile Optimizer. They offer it only when you stated a preference or corrected the form of their text.

**What you get:** a table, one row per rule:

| Column | What it says |
| --- | --- |
| Action | Add, correct or remove a rule |
| Rule | The exact text that will be written to your profile |
| Scope | Posts, comments, images, profile or all |
| Example | Before → after, taken from the conversation |
| Duplicate or conflict | A rule already there, or a confirmed line of your playbook it contradicts |

Then one question per rule: validate, refuse or refine. Refining rewrites the rule with your words and shows it again.

**The rules it follows:**

- Nothing is written without your yes, given after the question, rule by rule. Never "validate all".
- The rule written is exactly the one you saw.
- A refused rule is not proposed again unless you ask for it.
- A preference is your choice, not a measured result: it never goes into your playbook. A correction of a fact is not a preference.
- It writes only your private profile. It changes neither your posts, your playbook nor your account: applying a new rule to the current post goes through Post Writer, with its own save question.

**Next step:** apply the rules to the current post (Post Writer), another preference, or stop. Called by another skill, it hands back.

<a id="examples"></a>
## Requests to copy

### Remember a preference

```text
Use linkedin-preferences.
Remember that I prefer straight quotes "" over « » in my posts.
```

### Collect the preferences of this conversation

```text
Use linkedin-preferences.
Collect the form corrections I made in this conversation.
```

### See and manage my preferences

```text
Use linkedin-preferences.
Show me my saved preferences.
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
