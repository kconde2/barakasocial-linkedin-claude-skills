# LinkedIn Image Finder

**Iris · Visuals**, the art director of your [editorial team](../../README.md#your-editorial-team).

[Catalogue](../../README.md) · [Français](README.fr.md) · [English](README.md)

Check that the post is ready, decide whether it needs an image and which type (Contextual photo, meme, infographic, generated image), then route to the right specialist or propose generated directions and hand over the prompt.

<a id="install"></a>
## Installation

```text
Install linkedin-image-finder, linkedin-image-photo, linkedin-image-meme, linkedin-image-meme-programmerhumor, linkedin-image-meme-caption, linkedin-image-meme-human, linkedin-image-meme-imgflip and linkedin-image-infographic
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-image-finder, skills/linkedin-image-photo, skills/linkedin-image-meme, skills/linkedin-image-meme-programmerhumor, skills/linkedin-image-meme-caption, skills/linkedin-image-meme-human, skills/linkedin-image-meme-imgflip and skills/linkedin-image-infographic
Copy each complete folder, including references/ and scripts/.
If linkedin-meme-finder is installed, delete that old folder after installing linkedin-image-meme.
Compare existing installations before replacing them. Preserve personal preferences.
```

[ZIP preview.39](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-image-finder.zip)

Image Finder routes each image type to its specialist: [Image Photo](../linkedin-image-photo/README.md) for real photos, [Image Meme](../linkedin-image-meme/README.md) for memes (formerly Meme Finder: delete the old `linkedin-meme-finder` folder after installing it) and [Image Infographic](../linkedin-image-infographic/README.md) for infographics. For a meme, the sources are asked in the same call as the type, as a multiple-choice block: ProgrammerHumor (ready-made developer memes, recommended, first), Imgflip (blank templates), Human faces and Captioned montage, no separate "both" option; the number of proposals applies to each source ticked. Image Meme runs the selected specialists: [Image Meme ProgrammerHumor](../linkedin-image-meme-programmerhumor/README.md), [Image Meme Human](../linkedin-image-meme-human/README.md), [Image Meme Caption](../linkedin-image-meme-caption/README.md) and [Image Meme Imgflip](../linkedin-image-meme-imgflip/README.md). [Performance Review](../linkedin-performance-review/README.md) builds the private playbook this skill reads.

[Contextual photo](../linkedin-image-photo/README.md) is an image type in Image Finder: a real photograph with no added text, not a generated scene. For a meme, choose [Captioned montage](../linkedin-image-meme-caption/README.md): one photo above a caption on white, or a title over two rows with contrasting photos on the left and text on the right. The subjects can differ. Install the matching specialist for each route or use it directly. Naming the format skips that question.

[Human faces](../linkedin-image-meme-human/README.md) compares two reactions of the same person. Name this source to select it directly. The gallery precedes the buttons. Local history only after verified association.

## Usage

No proof is requested for an image you supply or a compatible licence. Credits and watermarks stay in place. Even when reuse rights are unknown, you can search, prepare, render normally and select without proof. Before transfer a bold warning accompanies the exact visual. In the same question choose to continue despite uncertainty, change the image or cancel. Attachment to the BarakaSocial draft requires separate approval after the uploaded preview. Nothing goes to LinkedIn. Private previews stay local. For prohibited or incompatible use the skill offers an alternative.

```text
Use linkedin-image-finder for this post:
[paste the post]
```

The skill first checks the post: a weak post is fixed before any image, and some posts need none. It then recommends an image type with its reason and lets you choose: Contextual photo (Image Photo), meme (Image Meme), infographic (Image Infographic), generated image (fake photo, panels, scene, fake screen, handled here), mixed or none. Each type gives three proposals by default. The proposal table is shown in the chat (in Hermes desktop through its preview directive, never a list of large images). When your agent displays it only at the end of its reply, the skill asks you to look, then say go or answer with a number, and asks the question only then. For a generated image it writes the final prompt and generates it if your agent can, otherwise it gives you the prompt to use in another tool.

The skill also picks how the image is cut into panels (3 stacked panels, 2×2 grid, text on top + reaction below…) by counting the post's beats, with the punchline in the last panel. If your private playbook has a `Winning layouts (apply by default)` section, it applies those lines without asking and flags in one line any proposal that departs from them; ask for something else whenever you want. Proposals always come as a table: thumbnail (or a quick mock-up when the image does not exist yet), layout, exact text of each panel, which panel holds the punchline, and why.

Choices appear as native questions where the agent supports them (Claude Code, Codex) and as numbered lists elsewhere. Image previews are shown before each choice.

No BarakaSocial account is needed for pasted text. Reading a saved post requires its connector. Your private playbook stays at `~/.config/barakasocial/visual-playbook.md` and is never packaged. Nothing is published.

**Next step:** The private visual journal is written only when you ask. At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (save the post and its image as a BarakaSocial draft, recommended when the connector is available; another image), recommended first, and waits for your choice. Saving a draft in BarakaSocial happens only with your explicit agreement; nothing is ever scheduled or published.
