# LinkedIn Hook Generator

**Achille · Hooks**, the hook specialist of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

Find an opening that makes readers want to continue, using the facts in your post. It first says whether the post is strong enough, asks how many hooks and which types, then grafts the one you choose onto your post.

**Requires:** a topic, notes or a draft. No BarakaSocial account needed.

[Install](#install) · [Use](#use) · [Copyable examples](#examples) · [Personalize](#personalize)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-hook-generator in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-hook-generator
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.30 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.30/linkedin-hook-generator.zip) and upload the complete archive through skill management. It contains `SKILL.md`, its references, the update helper and the workflow gate. [Installation options](../../docs/guide.md).

[Installation options and updates](../../docs/guide.md)

<a id="use"></a>
## Use the skill

After installation, copy this example and replace the material with your own:

```text
Use linkedin-hook-generator.
My audience is freelancers. A client adds a request after approving the estimate. Suggest 3 understated openings without inventing facts.
```

**What you get:** a verdict on the post's strength, then the number of hooks you asked for, ranked in a table (type, why keep reading, risk) with one recommendation. An effective original opening can be kept. A weak post gets stronger angles instead of hooks. The workflow is locked step by step ([diagram](../../docs/processus/flows/linkedin-hook-generator.md)).

The skill responds in the requested language. It does not save or publish posts.

**Next step:** At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (develop the hook into a post, get a verdict on it), recommended first, and waits for your choice. This skill itself saves nothing.

<a id="examples"></a>
## Ready-to-copy requests

Paste these requests into your conversation after installation. Replace bracketed placeholders with your information. These are not terminal commands.

### Improve an existing post

```text
Use linkedin-hook-generator.
Suggest 3 hooks for this post. Compare them in a table and recommend the best fit. Preserve the facts and do not rewrite the body:
[paste your post]
```

### Start from notes

```text
Use linkedin-hook-generator.
My audience: [audience]. My point: [idea]. My facts: [available facts]. Suggest hooks without inventing a scene. Ask if essential information is missing.
```

### Refine a selected hook

```text
Use linkedin-hook-generator.
Refine only this hook: [hook]. Use a [desired tone] voice. Here is the post so you can check the opening matches its content:
[post]
```

<a id="personalize"></a>
## Personalize

Provide your audience, tone and things to avoid. The skill asks only for missing preferences. This step is optional.

> Personalize this skill for small-agency leaders. Direct tone, light humor and no automatic final question. Keep these choices in this conversation.

[Keep shared preferences](../../docs/guide.md#personalize-the-skills)

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
