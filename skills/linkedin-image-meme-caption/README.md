# LinkedIn Image Meme Caption

**Léo · Visuals - Captioned montage**

Version `0.1.0-preview.37` · [All skills](../../README.md) · [Français](README.fr.md)

Turn a post into a square meme using real photos. Put a photo over a white caption with a larger payoff. Compare two objects or different characters under a title in two rows with photos on the left, text on the right and black dividers. Or add a bold centered title on white above a realistic scene with one outlined white speech bubble. Move the bubble and its tail to point at the speaker without covering faces.

<a id="install"></a>
## Install

Local candidate: copy `skills/linkedin-image-meme-caption` without the READMEs into your client's skills directory. Standalone. Optional: [Image Meme](../linkedin-image-meme/README.md) for multiple sources and [Image Finder](../linkedin-image-finder/README.md) for image types. Rendering needs Python 3.9+, Pillow 9.1+ and a bold TrueType font. No account needed for pasted text.

## Use

> Use linkedin-image-meme-caption with my photos. Compare the desk I planned with the desk I got. Show two options for this post: [text].

Review the gallery in chat before choosing. A number selects, “go” opens choices. Use your own photos or inspected originals. Check rights, consent and privacy per photo. No personal data or invented quotes attributed to real people. Denied use is excluded. Uncertain rights allow only a requested private local preview, never upload. With BarakaSocial, approve the undated draft and upload first, then separately approve attachment after the uploaded preview. Never schedules or publishes.

For local rendering see the manifest and placement coordinates in [SKILL.md](SKILL.md). Run `python3 scripts/caption.py items.json new-gallery` from the skill folder. Inspect `gallery.html` and the PNGs. Shorten overflowing text rather than clipping it.
