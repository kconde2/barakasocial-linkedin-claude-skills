# LinkedIn Image Infographic

**Inès · Visuals - Infographics** creates the infographics of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

Turn the facts of your post into an infographic that ends on a punchline: comparison, before and after, panels (2 stacked panels, 2×2 grid) or iceberg.

**Requires:** a finished post. No BarakaSocial account needed.

[Install](#install) · [Use](#use) · [Copyable examples](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-image-infographic in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-image-infographic
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.39 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-image-infographic.zip) and upload the complete archive through skill management. Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

Works alone or through [Image Finder](../linkedin-image-finder/README.md), which decides whether your post needs an image and which type. Install both to get the full flow.

<a id="use"></a>
## Use the skill

No proof is requested for an image you supply or a compatible licence. Credits and watermarks stay in place. Even when reuse rights are unknown, you can search, prepare, render normally and select without proof. Before transfer a bold warning accompanies the exact visual. In the same question choose to continue despite uncertainty, change the image or cancel. Attachment to the BarakaSocial draft requires separate approval after the uploaded preview. Nothing goes to LinkedIn. Private previews stay local. For prohibited or incompatible use the skill offers an alternative.

```text
Use linkedin-image-infographic.
Make me an infographic for this post:
[paste your post]
```

**What you get:** the recommended variant with its reason (or the one you name), then 3 drafts in a table (mock-up thumbnail, layout, exact text of each panel, punchline panel, why). The cut follows the post's beats and the `Winning layouts` section of your private playbook when it exists, without an extra question. You pick, edit, ask for others, change variant or go back to the image type. The skill then writes the final prompt (white background, large black text, red accents, vertical 4:5), generates the image if your agent can, otherwise gives you the prompt, and checks the result.

Only facts and numbers from your post, or ones you give with a source, are used: no invented figure. Every infographic ends with a large punchline at the bottom. The skill warns you before a list, checklist or tutorial, which tends to explain instead of hitting. If you have one, your private visual playbook (`~/.config/barakasocial/visual-playbook.md`) is read for evidence. Nothing is published.

**Next step:** At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (when run alone: save the post and the infographic as a BarakaSocial draft, another image type), recommended first, and waits for your choice. Saving a draft in BarakaSocial happens only with your explicit agreement; nothing is ever scheduled or published.

<a id="examples"></a>
## Ready-to-copy requests

### Pick the variant yourself

```text
Use linkedin-image-infographic.
Make an iceberg infographic for this post, 5 drafts:
[post]
```

### Through Image Finder

```text
Use linkedin-image-finder for this post. I want an infographic:
[post]
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
