# LinkedIn Image Meme ProgrammerHumor

**Hugo · Visuals - ProgrammerHumor** looks for developer memes for your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

Find ready-made memes already captioned for developers on ProgrammerHumor, matched to the situation and the punchline of your post, to translate and adapt.

**Requires:** a finished post. No BarakaSocial account needed. Works best through [Image Meme](../linkedin-image-meme/README.md), which asks which meme sources to search, shows the tables and edits the chosen meme.

[Install](#install) · [Use](#use) · [Copyable examples](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-image-meme-programmerhumor and linkedin-image-meme in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-image-meme-programmerhumor and skills/linkedin-image-meme
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.38 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.38/linkedin-image-meme-programmerhumor.zip) once this version is published and upload the complete archive through skill management. Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

It is a source specialist of [Image Meme](../linkedin-image-meme/README.md), itself called by [Image Finder](../linkedin-image-finder/README.md) for the Meme image type. Install the three to get the full flow.

<a id="use"></a>
## Use the skill

No proof is requested for an image you supply or a compatible licence. Credits and watermarks stay in place. Even when reuse rights are unknown, you can search, prepare, render normally and select without proof. Before transfer a bold warning accompanies the exact visual. In the same question choose to continue despite uncertainty, change the image or cancel. Attachment to the BarakaSocial draft requires separate approval after the uploaded preview. Nothing goes to LinkedIn. Private previews stay local. For prohibited or incompatible use the skill offers an alternative.

```text
Use linkedin-image-meme for this post. Source: ProgrammerHumor.
[paste your post]
```

**What you get:** Searches programmerhumor.io with English keywords built from the topic and the mechanism of your post, opens and looks at each image, drops off-topic, political or sexual memes and those already used in your campaign or series (or in your posts of the last 30 days when that history is available), keeps at most one very common classic per table, then ranks by cut: clear panels with the punchline in the last panel first. You get one table titled ProgrammerHumor: thumbnail, layout, the proposed text of each panel taken from your post, punchline panel and why, with the source link.

The skill only searches and proposes: Image Meme shows the table, asks your choice and edits the chosen meme. Used alone, it follows the same display and choice rules (table in the chat, you look then say go or answer with a number). No API, script or account: only your agent's web and image tools. Credits and watermarks are kept. Nothing is published.

**Next step:** Through Image Meme, the table goes back to it and it asks the next step. Used alone, at the end of the run the skill offers the possible next steps of the BarakaSocial process in one question (save the post and the meme as a BarakaSocial draft, another image type), recommended first, and waits for your choice. Saving a draft in BarakaSocial happens only with your explicit agreement; nothing is ever scheduled or published.

<a id="examples"></a>
## Ready-to-copy requests

### Directly

```text
Use linkedin-image-meme-programmerhumor.
Find 5 ready-made ProgrammerHumor memes for this post:
[post]
```

### Both sources through Image Meme

```text
Use linkedin-image-meme. Sources: ProgrammerHumor and Imgflip, 3 each:
[post]
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
