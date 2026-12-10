# LinkedIn Performance Review

**Anaïs · Analyst**, the results analyst of your [editorial team](../../README.md#your-editorial-team).

[Catalogue](../../README.md) · [Français](README.fr.md) · [English](README.md)

Compare your best and weakest recent posts, images included, find what made the difference and update your private visual playbook.

<a id="install"></a>
## Installation

```text
Install linkedin-performance-review
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folders: skills/linkedin-performance-review
Copy the complete folder.
Compare existing installations before replacing them. Preserve personal preferences.
```

[ZIP preview.33](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-performance-review.zip)

Works with [Image Finder](../linkedin-image-finder/README.md), which reads the playbook.

## Usage

```text
Use linkedin-performance-review. What worked in my posts of the last 30 days?
```

Requires a BarakaSocial account with the MCP connector. Read-only on your account. Only posts with at least 7 days of statistics are compared. Proposed playbook changes are written only after your approval, to `~/.config/barakasocial/visual-playbook.md`. Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

**Next step:** At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (next topic or new post with the updated playbooks), recommended first, and waits for your choice. This skill itself saves nothing.
