# LinkedIn Comment Writer

**Côme · Comments**

[← Catalogue](../../README.md) · [Français](README.fr.md)

Côme preserves context and hands off. An ID identifies the post, not whether to add a comment or reply. Only the intent is requested. Include a received comment and Rita takes over. A first comment requested by a writer or Image Finder returns to the original caller.

“My post today” refers to the personal LinkedIn profile and the account time zone. The skill checks the publication date across all pages. If several posts match, it asks which one. The personal `postNumber` is distinct from the public link, UUID and destination.

Your post: text, an unambiguous accessible earlier exchange or a connected BarakaSocial ID. Any write requires ID verification. Third-party posts require supplied text, including text already in accessible context. A link is not enough. No LinkedIn or BarakaSocial lookup.

<a id="install"></a>
## Install

Also install the relevant specialist: [Mona](../linkedin-comment-writer-own/README.md#install), [Rita](../linkedin-comment-writer-reply/README.md#install), [Oscar](../linkedin-comment-writer-external/README.md#install). Updating Côme does not install them.

Copy the complete `skills/linkedin-comment-writer` folder from this repository into personal skills, including `SKILL.md`, `scripts/` and `references/`. Check existing files before replacing them.

Once released: [ZIP preview.39](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-comment-writer.zip).

<a id="use"></a>
## Use

```text
linkedin-comment-writer : Post #42, Lea wrote: “What about the 30 days?”
```
