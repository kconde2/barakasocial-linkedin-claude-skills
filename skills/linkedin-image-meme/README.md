# LinkedIn Image Meme

**Mehdi · Visuals - Memes** picks and edits the memes of your [editorial team](../../README.md#your-editorial-team).

[Catalogue](../../README.md) · [Français](README.fr.md) · [English](README.md)

Router of the meme sources: ask which sources to search (ready-made ProgrammerHumor memes, blank Imgflip templates, Human faces and Captioned montage) and how many per source, run the source specialists, show one table per source, then edit the selected meme.

> **Renamed.** Meme Finder (`linkedin-meme-finder`) is now called Image Meme (`linkedin-image-meme`), like every image skill (`linkedin-image-*`). Install the new folder, then delete the old `linkedin-meme-finder` folder so your agent does not load two meme skills.

<a id="install"></a>
## Installation

```text
Install linkedin-image-meme, linkedin-image-meme-programmerhumor, linkedin-image-meme-caption, linkedin-image-meme-human and linkedin-image-meme-imgflip
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-image-meme, skills/linkedin-image-meme-programmerhumor, skills/linkedin-image-meme-caption, skills/linkedin-image-meme-human and skills/linkedin-image-meme-imgflip
Copy each complete folder.
If linkedin-meme-finder is installed, delete that old folder after installing this one.
Compare existing installations before replacing them. Preserve personal preferences.
```

[ZIP preview.39](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-image-meme.zip). Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates. Older ZIPs under the former name: [Meme Finder preview.16](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.16/linkedin-meme-finder.zip).

[Image Finder](../linkedin-image-finder/README.md) decides whether your post needs an image and which type, then hands memes over to this skill. This skill routes each source to its specialist: [Image Meme ProgrammerHumor](../linkedin-image-meme-programmerhumor/README.md) for ready-made memes already captioned for developers and [Image Meme Imgflip](../linkedin-image-meme-imgflip/README.md) for blank templates. When a specialist is missing, the skill says so and offers to install it.

[Contextual photo](../linkedin-image-photo/README.md) is an image type in Image Finder: a real photograph with no added text, not a generated scene. For a meme, choose [Captioned montage](../linkedin-image-meme-caption/README.md): one photo above a caption on white, or a title over two rows with contrasting photos on the left and text on the right. The subjects can differ. Install the matching specialist for each route or use it directly. Naming the format skips that question.

[Human faces](../linkedin-image-meme-human/README.md) compares two reactions of the same person. Name this source to select it directly. The gallery precedes the buttons. Local history only after verified association.

## Usage

No proof is requested for an image you supply or a compatible licence. Credits and watermarks stay in place. Even when reuse rights are unknown, you can search, prepare, render normally and select without proof. Before transfer a bold warning accompanies the exact visual. In the same question choose to continue despite uncertainty, change the image or cancel. Attachment to the BarakaSocial draft requires separate approval after the uploaded preview. Nothing goes to LinkedIn. Private previews stay local. For prohibited or incompatible use the skill offers an alternative.

```text
Use linkedin-image-meme. Sources: ProgrammerHumor and Imgflip, 3 each, for this post:
[paste the post]
```

The sources are one multiple-choice question (ProgrammerHumor first, recommended; Imgflip, Human faces and Captioned montage), with no separate "both" option, asked together with the count. The count applies to each source ticked: ProgrammerHumor and Imgflip with 3 give 3 + 3 proposals in two tables, ProgrammerHumor first, and one source never fills the other's quota. No meme appears in both tables, and none already used in your campaign or series comes back. The tables are shown in the chat (in Hermes desktop through its preview directive); when your agent displays them only at the end of its reply, it asks you to look, then say go or answer with a number, and only then asks the question.

Candidates are ranked by their cut: memes in clear panels with the punchline in the last panel first, single-block images after and flagged, following the `Winning layouts` section of your private playbook when it exists. The table shows the thumbnail, the layout, the proposed text of each panel, the punchline panel and why. The montage keeps the panels with one short sentence each.

Requires web search. Editing depends on the tools available in your agent. No Imgflip API key or BarakaSocial account is needed for pasted text. Reading a saved BarakaSocial post requires its connector. Three candidates per source by default or your requested count. Nothing is published.

**Next step:** At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (when run alone: save the post and the meme as a BarakaSocial draft, another image type), recommended first, and waits for your choice. Saving a draft in BarakaSocial happens only with your explicit agreement; nothing is ever scheduled or published.
