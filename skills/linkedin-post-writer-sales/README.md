# LinkedIn Post Writer Sales

**Vincent · Writer - Sales** writes the sales posts of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

Write a post that sells your offer without sounding like an ad: a real story your reader recognizes, the change it led to, true proof, then your offer with its price and link.

**Requires:** your offer (name, price, link) and at least one true story or result. No BarakaSocial account needed. Works best with [Post Writer](../linkedin-post-writer/README.md), which sends sales posts here, and with a profile filled by [Onboarding](../linkedin-onboarding/README.md) (target, proof, offer).

[Install](#install) · [Use](#use) · [Copyable examples](#examples)

<a id="install"></a>
## Install this skill

**In Claude Code or Codex**, copy this request into a conversation:

```text
Install linkedin-post-writer-sales in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-post-writer-sales
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.33 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.33/linkedin-post-writer-sales.zip) once that release is published, and upload the complete archive through skill management. It contains `SKILL.md` with four references (process, profile, personalization, voices). Releases after preview.33 check for updates themselves (at most once every 48 hours, nothing replaced without your yes): install one of them once by hand, then the skill offers its next updates.

<a id="use"></a>
## Use the skill

```text
Use linkedin-post-writer-sales.
Write a sales post for my coaching offer. Use my profile for the target, proof and offer.
```

**The 5 beats of every sales post:**

| Beat | What it does |
| --- | --- |
| 1. Human story in tension | A real person (you, or a client or peer who agreed) in a hard moment your reader lives too: "that's me" |
| 2. The why | Why you tell it and what it really cost: money, time, family, risk |
| 3. The turn and the transformation | What changed, as a before and after the reader can picture |
| 4. The proof | True results only, with their source; doubtful figures are checked with you. Public reviews of your offer may be quoted word for word from a page checked in the session (first name by default, a cut marked « […] », never rephrased), flagged when the review is about another product |
| 5. The offer | What you built for this problem, its price and its link |

In every type, a real person acts, a lived story is told as if it were happening now (in French, passé composé or narrative present, never plus-que-parfait or passé simple) and the reader may be put in a situation without receiving abstract advice (except the Calculation type). The brief names the emotion the reader should feel and who or what stands opposite; a version that only explains, lists or reassures is flagged flat and not ready. Emotion does not save a post about your own tool or with a link: the skill says so once.

**Before the story: offer sheet, angle and type.** The skill starts from a sheet of your offer, filled once and reused (promise, from → to, for whom and not for whom, mechanism, price and link, problems, objections and the beliefs behind them, triggers, desires, social proof with its source, usage figures, customers' words, alternatives, risk reversal, behind the scenes, novelties). It tells you which post types a missing block blocks. It pre-fills what your site, posts or playbook already say (marked inferred, with the source), asks only for the rest and has you settle contradictions (two prices, two promises) before writing. Each post then sells from ONE element of the sheet, its angle (a problem, an objection, a trigger, a desire or a proof, never reused within a series), and from one of 9 types, asked together:

| Type | Fits angle |
| --- | --- |
| Human story / transformation | trigger, desire |
| Problem, agitation, solution | problem |
| Calculation / ROI | objection on price, problem |
| Customer case | proof |
| Behind the scenes | proof, objection on trust |
| Demonstration | desire |
| Objection | objection |
| Contrarian | belief behind an objection |
| Announcement | only for a true novelty |

Every type keeps the 5 beats as its spine and ends with the offer, its price and its link.

**Collecting the material.** Once the story is chosen, the skill asks what is missing beat by beat in one call (5 questions at most), each block pre-filled with what it already knows. You can tick several answers and add your own; when two answers contradict each other, it asks you which one holds instead of choosing.

**What you get:** 2 or 3 human stories your material supports, in a table (person, tension, transformation, proof, what to confirm). You pick one. Then 2 or 3 forms to tell it (chronology, before and after in blocks, the number that falls, dialogue...). You pick one. Then 3 versions in different voices side by side, ready to copy, with the list of facts still to confirm. Before you see anything, a reviewer rereads the versions; the lines you wrote or explicitly validated are passed to it and it never asks to change them for style or tone, only for a factual problem.

No invented person, result, price or link: when your offer's price or link is missing, the skill asks for it. The link goes in the post by default, or in the first comment if you prefer; the skill tells you once that an external link can reduce reach and that a sales post is judged on sign-ups rather than impressions. If you have one, your private writing playbook (`~/.config/barakasocial/writing-playbook.md`) is read for what sells for you. For a series, it writes one post at a time and varies the stories and proofs.

**End of writing:** first, saving the versions as BarakaSocial drafts (all of them to compare later, only the chosen one, or none; no date), then whether to find an image: no stops here, yes runs Image Finder on the chosen version and attaches the checked image to its draft once you confirm. Campaigns and dates stay with you.

**Next step:** at the end, the skill offers in one question an image (Image Finder), the official analysis (Post Analyzer), saving as a draft in BarakaSocial (only with your explicit agreement, no date) or the next sales post, recommended first. Nothing is ever scheduled or published.

<a id="examples"></a>
## Ready-to-copy requests

### From your own story

```text
Use linkedin-post-writer-sales.
My offer: [name], [price], [link]. My story: [the hard moment, what it cost, what changed, the results with their source].
Propose the human stories first. Do not invent any figure.
```

### Check a sales post you wrote

```text
Use linkedin-post-writer-sales.
Check this sales post against the 5 beats. Do not rewrite it yet:
[post]
```

[Read the skill instructions](SKILL.md) · [Back to the catalogue](../../README.md)
