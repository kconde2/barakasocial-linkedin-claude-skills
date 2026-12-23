# LinkedIn Post Writer

> **Discovery**: Start with any material or no idea. A clear intent carries forward. If only you can clarify it, expect one question about your situation. The internal brief contains the subject and intent plus known facts and your stated position when available. When you request writing, you get one draft by default. Variants and guided writing remain available on request. No saving or transfer without consent.

**Rémi · Writer**, the writer of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

Turn your notes or draft into a complete LinkedIn post while keeping your facts and voice.

**Requires:** a topic, notes or a draft. No BarakaSocial account needed.

[Install](#install) · [Use](#use) · [Copyable examples](#examples) · [Personalize](#personalize)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-post-writer in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-post-writer
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.39 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-post-writer.zip) and upload the complete archive through skill management. It contains `SKILL.md`, its references (including the forms and voices catalogues) and the update helper. [Installation options](../../docs/guide.md).

[Installation options and updates](../../docs/guide.md)

<a id="use"></a>
## Use the skill

After installation, copy this example and replace the material with your own:

```text
Use linkedin-post-writer.
Write one post: a client approves my mockup, then requests 2 extra screens. I propose a separate estimate. Keep a direct tone and do not invent the outcome.
```

**What you get:** One post or coherent variants, according to your request. For a new post without a chosen angle, it first asks [Angle Finder](../linkedin-angle-finder/README.md) for 5 to 6 genuinely different angles in your material (each opens its own discussion), you pick one, then it finds the story and form for that angle. Post Writer keeps your voice and recommends a structure based on the facts you provide. It can suggest dialogue twice in a row if the exchange makes the point, without inventing quotes. Each block must be understood on first reading without delaying the answer. Tell what happens directly. The last action can be enough. A chosen opening is preserved. Missing essential material is flagged rather than invented. The skill also looks for the post's why (a scene you saw or lived): if it finds none, it asks you one optional question, writes it in the brief, says it or leaves it to guess depending on the post, and never makes it your product. When your material holds a lived event, it tells the action as if it were happening now (in French, passé composé or narrative present: « J'ai commenté le post d'un prospect. Il a répondu. On a continué en message. »), never in the plus-que-parfait or the passé simple, then draws the lesson in the present, lets a real person act and avoids abstract advice to the reader. The brief names the emotion the reader should feel and who or what stands opposite; a post that only explains, lists or reassures is flagged flat and not ready, without inventing a fact or a feeling. Before you see anything, a reviewer rereads the versions; the lines you wrote or explicitly validated are passed to it and it never asks to change them for style or tone, only for a factual problem.

The skill responds in the requested language. It never publishes posts.

**Next step:** Paste a finished post without asking for a rewrite and you first get a verdict table (facts, who speaks, someone opposite, punchline, takeaway line, link or promotion); nothing is rewritten without your agreement. At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (image, takeaway line, official analysis, save as a draft), recommended first, and waits for your choice. Saving a draft in BarakaSocial happens only with your explicit agreement; nothing is ever scheduled or published.

<a id="examples"></a>
## Ready-to-copy requests

Paste these requests into your conversation after installation. Replace bracketed placeholders with your information. These are not terminal commands.

### Write one post

```text
Use linkedin-post-writer.
Write one post for [audience] from these notes:
[notes]
Voice: [voice]. Do not invent facts. If the material is too thin, explain what is missing.
```

### Compare alternatives

```text
Use linkedin-post-writer.
Suggest 3 versions with distinct angles. Preserve my facts and voice. Use linkedin-hook-generator if available, then choose a fitting hook for each version:
[draft]
```

### Develop an approved hook

```text
Use linkedin-post-writer.
Keep this hook: [approved hook]. Write one post from this material:
[facts and notes]
If the material cannot deliver the hook's promise, flag it.
```

### Write a selected topic

```text
Use linkedin-post-writer. Write one post from the topic I selected with linkedin-topic-finder.
Keep the audience, intent, desired response, and evidence in the brief. Do not restart topic discovery.
```

The writer also works without Topic Finder. Discussion or saving goals guide the substance without forcing a final question or promotion. A sales or opportunity post (opportunities objective, an offer in the brief or an explicit request) goes to [Post Writer Sales](../linkedin-post-writer-sales/README.md) with every choice already made. If that skill is not installed, Post Writer says so and offers to install it. A post built on an image you already have (meme, screenshot, photo) goes the same way to [Post Writer From Image](../linkedin-post-writer-from-image/README.md), which writes a text that tells what the image does not show.

<a id="personalize"></a>
## Personalize

Provide your audience, tone and things to avoid. The skill asks only for missing preferences. This step is optional.

> Personalize this skill for small-agency leaders. Direct tone, light humor and no automatic final question. Keep these choices in this conversation.

[Keep shared preferences](../../docs/guide.md#personalize-the-skills)

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
