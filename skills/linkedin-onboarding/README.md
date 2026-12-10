# LinkedIn Onboarding

**Alice · Welcome**, the welcome desk of your [editorial team](../../README.md#your-editorial-team), who gets to know you.

[← All skills](../../README.md) · [Français](README.fr.md)

Tell the skills who you are, who you write for, what you can prove and what you sell, one section at a time. Stop whenever you want and resume later.

**Requires:** nothing. No BarakaSocial account needed (with the connector, your published posts can pre-fill answers, only if you agree).

[Install](#install) · [Use](#use) · [Copyable examples](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-onboarding in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-onboarding
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.34 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.34/linkedin-onboarding.zip) once that release is published, and upload the complete archive through skill management. It contains `SKILL.md` with three shared references. Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

<a id="use"></a>
## Use the skill

```text
Use linkedin-onboarding.
Set up my profile. Start with what my objective needs most.
```

**The five sections:**

| Section | What it holds | Needed to |
| --- | --- | --- |
| Who I am | Job, posture, voice, what you refuse | Every objective |
| My target | Who exactly (role, company size), their stakes (money, time, risk), their situations and questions | Build trust, show expertise, generate opportunities |
| My proof | Missions, figures and results, each with its source | Show expertise, generate opportunities |
| My offer | What you sell, to whom, which problem it solves | Generate opportunities (targeted sales posts) |
| My references | Authors whose mechanics you borrow, never their persona | Optional |

**What you get:** where you stopped last time, then the section to fill first for your objective (be discovered, build trust, show expertise, generate opportunities). Each section takes at most 3 questions with proposed answers, already pre-filled when the skill can find them (your profile, your playbooks, your published posts if you allow it), each marked as a guess with its source. You validate, edit or skip. Nothing is written before you agree, and no fact is invented: a proof without a source is not recorded.

The profile is saved privately to `~/.config/barakasocial/editorial-profile.json` (or the path you choose) and read by every writing skill.

**Just in time:** you never have to do the full onboarding first. When another skill (Topic Finder, Post Writer...) needs a missing section, it offers to fill that section right there in the chat, in 3 questions at most, then picks the task up where it stopped. You can also say "continue without": the skill goes on and tells you what will be weaker.

**Next step:** at the end of a full run, the skill offers in one question another missing section, finding a topic or writing a post, recommended first, and waits for your choice.

<a id="examples"></a>
## Ready-to-copy requests

### One section only

```text
Use linkedin-onboarding.
Fill only the "My proof" section. Pre-fill from my published posts and show me the sources.
```

### Resume

```text
Use linkedin-onboarding.
Where did I stop? Continue with the next missing section.
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
