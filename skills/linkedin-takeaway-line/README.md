# LinkedIn Takeaway Line

**Flora · Takeaways**, the takeaway line specialist of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

Check whether your finished post holds a line readers can remember and quote, and add one only if it helps.

**Requires:** a finished post. No BarakaSocial account needed.

[Install](#install) · [Use](#use) · [Copyable examples](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-takeaway-line in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-takeaway-line
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.33 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-takeaway-line.zip) and upload the complete archive through skill management. It contains `SKILL.md` with two shared references. Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

<a id="use"></a>
## Use the skill

After writing a post (with [Post Writer](../linkedin-post-writer/README.md) or by hand), copy this example:

```text
Use linkedin-takeaway-line.
Does this post have a line readers can take away? If not, suggest some without changing the rest:
[paste your post]
```

**What you get:** the existing takeaway lines quoted word for word, a one-line verdict (already there, can gain one, does not need one, subject too weak), then if useful 3 candidates built from your post, each with its device, where it goes and the modified post ready to copy. You pick, edit, ask for others or refuse.

The skill only adds or replaces one line. It never invents a number, quotation or memory. A takeaway line does not save a weak subject: in that case it sends you back to Post Writer or Post Analyzer. If you write one, your private writing playbook (`~/.config/barakasocial/writing-playbook.md`) is read to see whether takeaway lines work for you.

**Next step:** At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (image, official analysis, save as a draft), recommended first, and waits for your choice. Saving a draft in BarakaSocial happens only with your explicit agreement; nothing is ever scheduled or published.

<a id="examples"></a>
## Ready-to-copy requests

### More candidates

```text
Use linkedin-takeaway-line.
Suggest 5 takeaway lines for this post, contrasts first:
[post]
```

### Line for the image too

```text
Use linkedin-takeaway-line.
Find a takeaway line for this post and tell me if it could also be the text on its image:
[post]
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
