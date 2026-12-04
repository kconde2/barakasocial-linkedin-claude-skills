# LinkedIn Image Meme

[Catalogue](../../README.md) · [Français](README.fr.md) · [English](README.md)

Search the web for memes (blank Imgflip templates or ready-made ProgrammerHumor memes), show images and captions, then edit the selected candidate.

> **Renamed.** Meme Finder (`linkedin-meme-finder`) is now called Image Meme (`linkedin-image-meme`), like every image skill (`linkedin-image-*`). Install the new folder, then delete the old `linkedin-meme-finder` folder so your agent does not load two meme skills.

<a id="install"></a>
## Installation

```text
Install linkedin-image-meme
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-image-meme
Copy the complete folder.
If linkedin-meme-finder is installed, delete that old folder after installing this one.
Compare existing installations before replacing them. Preserve personal preferences.
```

[ZIP preview.19](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.19/linkedin-image-meme.zip). This preview has no automatic update check: update it manually. Older ZIPs under the former name: [Meme Finder preview.16](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.16/linkedin-meme-finder.zip).

[Image Finder](../linkedin-image-finder/README.md) decides whether your post needs an image and which type, then hands memes over to this skill.

## Usage

```text
Use linkedin-image-meme. Suggest three memes with their images and captions for this post:
[paste the post]
```

Candidates are ranked by their cut: memes in clear panels with the punchline in the last panel first, single-block images after and flagged, following the `Winning layouts` section of your private playbook when it exists. The table shows the thumbnail, the layout, the proposed text of each panel, the punchline panel and why. The montage keeps the panels with one short sentence each.

Requires web search. Editing depends on the tools available in your agent. No Imgflip API key or BarakaSocial account is needed for pasted text. Reading a saved BarakaSocial post requires its connector. Three candidates by default or your requested count. Nothing is published.

**Next step:** At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (when run alone: save the post and the meme as a BarakaSocial draft, another image type), recommended first, and waits for your choice. Saving a draft in BarakaSocial happens only with your explicit agreement; nothing is ever scheduled or published.
