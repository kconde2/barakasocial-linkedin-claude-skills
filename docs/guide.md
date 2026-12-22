# Guide: install, use and personalize

[Home](../README.md) · [Français](guide.fr.md)

## Install in Claude Code

A folder containing `SKILL.md` can be installed in `~/.claude/skills/` for personal use or `.claude/skills/` within a project. [Official documentation](https://code.claude.com/docs/en/skills).

To install the current hook source, copy this request into Claude Code. Replace the skill name with `linkedin-topic-finder`, `linkedin-post-writer`, `linkedin-post-analyzer`, or `linkedin-profile-optimizer` to install another skill:

```text
Install linkedin-hook-generator from the public repository
https://github.com/kconde2/barakasocial-linkedin-claude-skills
using the main branch in my personal skills directory.
Copy the entire skill folder, including references/.
Read its SKILL.md before installing. If a skill with the same name already exists,
compare its origin and contents before replacing it.
Do not modify my other skills or my MCP configuration.
```

In Codex, you can request the same installation into your Codex skills. Storage locations and configuration tools depend on the client.

The source path is `skills/linkedin-hook-generator/SKILL.md`. After installation, explicitly ask to use `linkedin-hook-generator` or invoke `/linkedin-hook-generator` in Claude Code.

## Install in Claude

Each ZIP includes `SKILL.md` with three shared references and the update helper. All five skills are on preview.38. Download the skill you want:

- [linkedin-topic-finder](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.38/linkedin-topic-finder.zip)
- [linkedin-hook-generator](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.38/linkedin-hook-generator.zip)
- [linkedin-post-writer](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.38/linkedin-post-writer.zip)
- [linkedin-post-analyzer](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.38/linkedin-post-analyzer.zip)
- [linkedin-profile-optimizer](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.38/linkedin-profile-optimizer.zip)

To build a ZIP from source, see the [contribution guide](contributing.md).

Once you have the desired ZIP, upload it through **Customize > Skills** using the option to add a skill. Required capabilities and controls may vary by workspace. [Official instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Pasting the instructions into a conversation lets you try them. It does not create a persistent installation in every client.

## Try it

```text
Use linkedin-hook-generator.
My audience is freelancers. My topic: a client adds requests after approving
an estimate. My point: define the scope before starting the work.
Suggest understated hooks without inventing numbers or client results.
```

For French output, simply ask in French:

```text
Utilise linkedin-hook-generator. Je parle aux freelances : un client ajoute
une demande après la validation du devis. Propose trois accroches sobres.
```

By default, the skill compares three hooks in a compact table: the opening, the reason to keep reading, and its editorial assessment. It then recommends one option. You can request another count or format. If your existing opening already works well, it can recommend keeping it rather than replacing it for the sake of change. It does not guarantee reach, engagement, or measured performance.

## Step by step: the "Étape n/N" line

Most skills (all except Topic Finder) follow a fixed workflow. At each step the assistant shows a line such as `Étape 3/7 · choix` so you know where you are. At the steps that belong to you (a choice, saving, attaching an image, the next step), it asks its question and waits for your answer: it does not choose for you, and an earlier "yes" does not count for a later question. To go back (other stories, another version, change the text before saving), just say so: the assistant returns to that step and redoes the following ones. The [diagrams of every workflow](processus/flows/README.md) show the steps of each mode.

## How it works

| You provide | The skill does | You receive |
| --- | --- | --- |
| A complete post | Checks the opening and what the body actually delivers. | Three hooks in a comparison table and one recommendation, which may be to keep the original. |
| Notes or a topic | Uses the available material without inventing a story. | Supported openings and, if needed, one focused question or a missing detail to develop. |
| Feedback on one option | Revises the selected opening while preserving the facts. | A targeted revision, without rewriting the whole post. |

It selects angles already present in your material: identification, contrast, consequence, injustice, discovery, dilemma, or practical value. These are choices, not a checklist to force into every post.

It favors natural, active narration. In French, that means narrative present or passé composé when appropriate, while preserving chronology and intentional literary effects. Quantities use digits (2 calls, 6 months); articles and exact quotations are preserved.

No account or MCP is required. If you explicitly request BarakaSocial context, the skill uses only available, authorized read tools and discloses missing access. It does not rewrite the body, save a draft, schedule, or publish.

## Find topics or prepare a campaign

[LinkedIn Topic Finder](../skills/linkedin-topic-finder/README.md) starts with your intent, reader, and available material. It can help define a direction when necessary without a setup questionnaire for every request.

```text
Use linkedin-topic-finder. I write for small-agency leaders.
My material: [notes or resources]. I want something useful to save and send to a colleague.
Suggest 3 concrete topics with angles and supporting material. Do not write yet.
```

It separates the author's goal, reader benefit, and desired response. Topics can come from experience, attributed observations, questions, resources, or authorized research. Illustrations stay labeled as such. Missing substance becomes a research need instead of an invented fact.

For a campaign, ask for complementary subjects around your offer and audience. No fixed post count or funnel sequence is required. Choosing a topic does not start writing. Ask to write the selected topic: the writer reuses the brief without repeating discovery. Without the writer installed, the assistant can draft from the same brief when requested.

## Find the angles in your material

When you already have material (a news item, notes, a story, a draft, a chosen topic), [linkedin-angle-finder](../skills/linkedin-angle-finder/README.md) turns it in every direction and proposes 5 to 6 genuinely different angles: each opens its own discussion and ends on its own punchline. Telling the same point as a joke or a dialogue is not another angle, that is the writer's form and voice. Each angle comes with the emotion it targets (drawn from a fact in your material), the open question that keeps the reader reading, the action it invites (share, comment, disagree) and its risk or missing fact. Below, up to 3 angles to unlock: strong, but one precise fact is missing, asked as an exact question; they are never written until you supply that fact. A stance you have not confirmed is marked "to validate". It recommends one, you choose, and it hands an angle brief to Post Writer. Post Writer calls it by itself for a new post without a chosen angle.

```text
Use linkedin-angle-finder. Here is a news item: [article or summary with its source].
Find the different angles before I write anything.
```

## Write a complete post

Download the [linkedin-post-writer preview.38 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.38/linkedin-post-writer.zip) to try it.

```text
Use linkedin-post-writer. Write one post for freelance designers.
A client approved my mockup, then requested 2 additional screens.
I proposed a separate estimate before starting. Keep a direct tone.
Do not invent the client's response or the outcome.
```

It asks whether you want one post or variants only when that choice is missing. It keeps an opening you already selected. Otherwise, it uses `linkedin-hook-generator` when available, selects an opening, and continues writing. It discloses actual use outside the post. Without that skill, it writes the opening itself.

Post Writer keeps your voice and recommends a structure based on the facts you provide. It can suggest dialogue twice in a row if the exchange makes the point, without inventing quotes.

When the material would produce a generic text, it explains what is missing and offers relevant options: add real details, use a shorter form, or set the topic aside. The author chooses the tone. A version that remains limited is presented as a draft to enrich. It never saves, analyzes through a paid service, schedules, or publishes.

### Write a sales post

Post Writer decides the post type first. A sales or opportunity post (opportunities objective, an offer in the brief, or an explicit request) goes to [linkedin-post-writer-sales](../skills/linkedin-post-writer-sales/README.md) with the material and every choice already made. That skill builds the post in 5 beats: a real human story in tension the reader recognizes (the author, or a real client or peer who agreed, never an invented person), why it is told and what it cost, the turn shown as a before and after, true proof, then the offer with its price and link. It proposes 2 or 3 stories, then 2 or 3 forms, then 3 versions in different voices, and lists the facts to confirm. It never invents a result, a price or a link.

Before the story, it starts from a sheet of the offer filled once (promise, transformation, for whom, mechanism, price and link, problems, objections, triggers, desires, social proof, usage figures, customers' words, alternatives, risk reversal, behind the scenes, novelties), pre-filled from what your site or posts already say and checked for contradictions. Each post picks one angle from that sheet (never reused within a series) and one of the 9 sales post types (human story, problem-agitation-solution, calculation, customer case, behind the scenes, demonstration, objection, contrarian, announcement). Once the story is chosen, it collects what is missing beat by beat in one pre-filled multiple-choice question. At the end, it offers to save the versions as BarakaSocial drafts, then to find an image with Image Finder.

```text
Use linkedin-post-writer. Write a sales post for my offer [name, price, link].
My story: [the hard moment, what it cost, what changed, results with their source].
```

### Start from an image

When you already have the image (meme, screenshot, photo), Post Writer sends the request to [linkedin-post-writer-from-image](../skills/linkedin-post-writer-from-image/README.md). It reads the image and its mechanism, checks where it comes from (and looks for the original post to credit its author), writes in the brief why you are the one posting it, proposes 3 angles (including a tribute to the people the image depicts) with one optional question on what you really lived, then writes 3 versions where the text tells what the image does not show. It never invents a memory and never describes the image in the post. At the end, it asks whether to keep the image as is or adapt it.

```text
Use linkedin-post-writer. Write a post from this image: [image].
```

### Write the first comment

“My post today” refers to the personal LinkedIn profile and the account time zone. The skill checks the publication date across all pages. If several posts match, it asks which one. The personal `postNumber` is distinct from the public link, UUID and destination.

Your post: text, an unambiguous accessible earlier exchange or a connected BarakaSocial ID. Any write requires ID verification. Third-party posts require supplied text, including text already in accessible context. A link is not enough. No LinkedIn or BarakaSocial lookup.

[Côme · Comments](../skills/linkedin-comment-writer/README.md) : Côme preserves context and hands off. An ID identifies the post, not whether to add a comment or reply. Only the intent is requested. Include a received comment and Rita takes over. A first comment requested by a writer or Image Finder returns to the original caller.

[Mona · Comments - My posts](../skills/linkedin-comment-writer-own/README.md) : Mona extends your post without repeating it and asks for a promised link if missing. A story needs true material. Before publication, saving the first comment requires separate consent. For additions or pending items, Mona lists existing comments first. On a personal profile she can schedule, publish on a published post, edit or cancel a pending send. Each action needs an exact preview and fresh approval, followed by verification. Offline: copy only, no management.

[Rita · Comments - Replies](../skills/linkedin-comment-writer-reply/README.md) : Rita answers a person in 1 to 4 lines. Supply the actual incoming comment as well as the post. The author's first comment is not a substitute. She adapts to a question, testimony, objection or joke. Copy only.

[Oscar · Comments - Other posts](../skills/linkedin-comment-writer-external/README.md) : Oscar builds on one specific passage in 1 to 8 lines with nuance, real experience, reasoned disagreement, an extension, a question, humour, deadpan irony or precise support. No generic praise or promotion. Copy only.

Also install the relevant specialist: [Mona](../skills/linkedin-comment-writer-own/README.md#install), [Rita](../skills/linkedin-comment-writer-reply/README.md#install), [Oscar](../skills/linkedin-comment-writer-external/README.md#install). Updating Côme does not install them.

```text
linkedin-comment-writer : Post #42, Lea wrote: “What about the 30 days?”
```

## Find an image

No proof is requested for an image you supply or a compatible licence. Credits and watermarks stay in place. Even when reuse rights are unknown, you can search, prepare, render normally and select without proof. Before transfer a bold warning accompanies the exact visual. In the same question choose to continue despite uncertainty, change the image or cancel. Attachment to the BarakaSocial draft requires separate approval after the uploaded preview. Nothing goes to LinkedIn. Private previews stay local. For prohibited or incompatible use the skill offers an alternative.

**Reuse rights for this image could not be verified. It is your responsibility to check whether you can use it.**

[linkedin-image-finder](../skills/linkedin-image-finder/README.md) checks that the post is ready, recommends an image type, then routes real photos to [Contextual photo](../skills/linkedin-image-photo/README.md), memes to [linkedin-image-meme](../skills/linkedin-image-meme/README.md) and infographics to [linkedin-image-infographic](../skills/linkedin-image-infographic/README.md). For a meme, you tick the sources in one multiple-choice question: ProgrammerHumor (ready-made developer memes, first), Imgflip (blank templates), Human faces and Captioned montage. The number of proposals applies to each source. Image Meme runs the selected specialists: [linkedin-image-meme-programmerhumor](../skills/linkedin-image-meme-programmerhumor/README.md), [linkedin-image-meme-human](../skills/linkedin-image-meme-human/README.md), [linkedin-image-meme-caption](../skills/linkedin-image-meme-caption/README.md) and [linkedin-image-meme-imgflip](../skills/linkedin-image-meme-imgflip/README.md) and shows one table per source in the chat. When the agent displays the table only at the end of its reply, it lets you look, then waits for your go or your number.

[Contextual photo](../skills/linkedin-image-photo/README.md) is an image type in Image Finder: a real photograph with no added text, not a generated scene. For a meme, choose [Captioned montage](../skills/linkedin-image-meme-caption/README.md): one photo above a caption on white, or a title over two rows with contrasting photos on the left and text on the right. The subjects can differ. Install the matching specialist for each route or use it directly. Naming the format skips that question.

[Human faces](../skills/linkedin-image-meme-human/README.md) compares two reactions of the same person. Name this source to select it directly. The gallery precedes the buttons. Local history only after verified association.

```text
Use linkedin-image-finder for this post. I want a meme, ProgrammerHumor and Imgflip, 3 each:
[post]
```

## Analyze a post

`linkedin-post-analyzer` requires the BarakaSocial MCP. Without the required tools or access, it explains what is missing and stops instead of inventing an official score. Download the [linkedin-post-analyzer preview.38 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.38/linkedin-post-analyzer.zip) to try it.

```text
Use linkedin-post-analyzer. Analyze this draft without saving anything.
Keep the text unchanged and identify the most useful improvement:
[paste the post]
```

The default route reads `get_analysis_criteria`, evaluates the chosen text, and calls `preview_post_analysis` without saving a diagnostic. When the user explicitly asks to save the diagnostic, it uses `submit_post_analysis` instead. For a post identified in BarakaSocial, it reads the current text with `get_post`; a pasted revision is not silently substituted for the stored version.

The model in the user's client produces the editorial evaluation. BarakaSocial calculates the official score from that evaluation; it is not a second independent AI review or a prediction of reach. An analysis request does not rewrite the text. Correction is a separate requested scope, and the skill distinguishes the version scored from a later revision.

Several reviewers may contribute only when explicitly requested and supported by the client. They inspect the same text with complementary scopes, and the main agent combines their actual findings into one evaluation. It does not invent reviewers, average imaginary scores, or run repeated scoring loops. The skill never creates, edits, schedules, or publishes a post. Saving a diagnostic does not save a post.

## Compare a draft with your best posts

[linkedin-post-compare-top](../skills/linkedin-post-compare-top/README.md) answers one question: this draft, compared with my best posts of the same type, where does it stand? Give a BarakaSocial postId or paste the text. It names the draft's family (topic, form, opening, who speaks), puts it next to 3 to 5 of your published posts of the same family with their real impressions and date, then checks the ingredients your writing playbook confirms (✅ present, ❌ absent, ⚠️ partial, with the quoted line). It ends on a one-sentence verdict and one priority fix: first the smallest one that needs no new fact. When the fix needs a fact you have not written, it asks you instead of inventing. A statistic stays an observation, never a cause, and nothing is predicted. It writes nothing to your account: Post Writer applies the fix and updates the post only after your yes.

```text
Use linkedin-post-compare-top on post [postId].
Compared with my best posts of the same type, where does it stand?
```

## Find the takeaway line

[linkedin-takeaway-line](../skills/linkedin-takeaway-line/README.md) checks whether your finished post holds a line the reader can remember and quote out of context. It gives an honest verdict. When useful, it proposes a few lines built only from the post's material, with where to insert them. It can conclude that your post already has one. Nothing is saved without your agreement.

```text
Use linkedin-takeaway-line on this post. Does it have a takeaway line?
[paste the post]
```

## Understand what works in your posts

[linkedin-performance-review](../skills/linkedin-performance-review/README.md) requires the BarakaSocial MCP. It compares your best and weakest posts (topics, forms, openings, habits, images) to find what actually makes the difference. A statistic stays an observation, never a cause. It then proposes updates to your private writing and visual playbooks, applied only after your agreement.

```text
Use linkedin-performance-review. Compare my best and weakest posts, then tell me what makes the difference.
```

## Improve a LinkedIn profile

[LinkedIn Profile Optimizer](../skills/linkedin-profile-optimizer/README.md) works from supplied text or screenshots without an account. When you request the stored BarakaSocial profile, it can use `get_linkedin_profile` and reports the retrieval date when available. That copy may include local changes and is not a live LinkedIn read.

```text
Use linkedin-profile-optimizer. Review my headline and About for startup founders looking for a freelance developer. Suggest changes without inventing results:
[paste the current sections]
```

Choose headline, About, banner or a combination. Experience provides evidence without being rewritten. Approve the proposed elements and receive a summary table and copyable text. An available image tool can generate or edit the requested banner; otherwise the output is a clearly labeled brief. Unseen elements are not assessed. Apply the changes yourself on LinkedIn. No official score or account save.

<a id="personalize-the-3-skills"></a>
## Remember your writing preferences

[linkedin-preferences](../skills/linkedin-preferences/README.md) keeps in your profile the rules of form you choose: straight quotes rather than « », no emoji in lists, never sign with a link. When you say "I prefer", "always" or "never", or correct the form of a text a skill wrote, the writing skills offer "remember a preference" among their next steps. Précilia shows you the exact rule, its scope and a before → after example, and flags a duplicate or a line of your playbook it contradicts. You validate, refuse or refine each rule. Nothing is written without your yes, a refused rule is not proposed again, and every writing skill then applies your rules without asking. A preference is your choice, not a measured result: it never goes into your playbook.

```text
Use linkedin-preferences.
Remember that I prefer straight quotes "" over « » in my posts.
```

## Personalize the skills

Personalization is shared behavior, not a separate skill to install. Each candidate ZIP includes `references/personalization.md` and `references/profile-schema.md`, so the skill remains usable on its own.

Ask, for example:

```text
Personalize these LinkedIn skills for me. Reuse what you already know.
Ask only for missing preferences about my audience, tone, and things to avoid.
Use these choices only in this conversation for now.
```

The skill can offer optional setup on first use or respond to an explicit configuration request. It does not require onboarding before working on a sufficiently clear request. It uses `AskUserQuestion` in Claude Code or `request_user_input` / `request_user_input_async` when available and allowed in the current client. Otherwise, it asks in the chat. It never treats silence as an answer or asks again for information already supplied.

Your current instructions take precedence over a saved profile. A preference for one post does not automatically become a permanent setting. Shared preferences guide tone, audience, and presentation; they do not replace BarakaSocial's analysis criteria or grant permission to access an account.

To keep preferences across sessions, ask to save them to a private location you choose. With filesystem access, the suggested location is `~/.config/barakasocial/editorial-profile.json`, outside the repository and installed skill folders. The same file serves every writing skill; linkedin-onboarding fills it section by section, and a skill that needs a missing section offers to fill it in the chat, then resumes its task. Skills do not write a profile unless requested, and updates to skill instructions should leave that file intact. Never commit personal profiles or include them in a distribution ZIP.

Without durable storage access, preferences stay in the conversation; the assistant may provide a profile to copy or download, but must not claim it has saved or will automatically remember it. Setup does not change MCP configuration or automatically read personal account data. To configure after installation, explicitly ask to install **and configure** the skill, or configure it on first use; no universal installation questionnaire is assumed.

The profile can also retain an editorial direction, pillars, expertise, offers, and preferred reader responses. These fields are optional; old profiles remain usable without migration. Link preferences are not LinkedIn reach rules. Campaign goals and one-post choices remain temporary unless explicitly saved. Updates preserve unknown fields. Different authors use distinct profiles.

### Build and retain shared context

The Topic Finder helps define the reader's world: situations, aspirations, constraints, questions, decision criteria, and reported or hypothesized emotions. It reuses the selected profile and memory genuinely available in the client, labeling inferences instead of presenting an interpretation as your settled belief.

After establishing useful new context, it offers to save the named information. Accepting that offer authorizes the described write. Declining or not answering leaves the information in the conversation. Other skills can then read the same private file without repeating the interview.

```text
Use linkedin-topic-finder. Reuse my editorial profile and available context.
Help clarify my readers' world, then suggest 3 topics.
Separate observations from hypotheses and offer to retain the useful context.
Do not write a post yet.
```

The [shared schema](../skills/linkedin-topic-finder/references/profile-schema.md) retains version 1 and adds optional `editorial.reader_world` and `editorial.author_perspectives` fields. Each entry keeps an ID, content, origin, and reported/inferred basis, plus a recording date when available. Repeating an identical save creates no duplicates.

The profile holds useful summaries, not entire client exchanges. Proposed topics, drafts, and one-post objectives stay in the conversation. Without filesystem access, the skill can return JSON to retain without claiming it was saved.

## Update

All 25 skills check for updates themselves. At most once every 48 hours, when a skill is used in a client that allows Python, network access and local files, it reads the official catalog and offers a newer version once, after your task (Update or Later). Nothing is replaced without your approval: the archive and every file are verified, the previous version is backed up and your private profile stays untouched. Three catalogs share the work, each with its own cache: `updates.json` (Topic Finder, Hook Generator, Post Writer, Post Analyzer, Profile Optimizer), `image-updates.json` (Image Finder) and `more-updates.json` (the 19 others).

The 19 others (Angle Finder, Comment Writer, Comment Writer External, Comment Writer Own, Comment Writer Reply, Image Infographic, Image Meme, Image Meme Caption, Image Meme Human, Image Meme Imgflip, Image Meme ProgrammerHumor, Image Photo, Onboarding, Performance Review, Post Compare Top, Post Writer From Image, Post Writer Sales, Preferences and Takeaway Line) use the checker from `more-updates.json`. A skill cannot acquire the checker by itself: if you installed one of them at preview.33 or earlier, reinstall it once by hand from a release with the checker (or with the prompt below), then it offers its next updates itself.

To update by hand, or in a client without the checker, in Claude Code:

```text
Compare my linkedin-hook-generator skill with the latest published release at
https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases
Explain the changes, then update it while preserving my local adaptations.
If my skill comes from another repository, flag that before replacing it.
Do not modify other skills or the MCP configuration.
```

In Claude, download the new version's ZIP and replace the installed version through the skill management interface.


### Topic Finder: preview.12

Preview.12 adds themes and audience → idea or post outcome → treatment → topics. Recurring ideas remain optional. Use the versioned ZIP linked above. Updates are manual and keep the private profile separate from the skill.


## Shared update checks (preview.14)

Preview.14 adds one shared update check per 48 hours when a skill is used in a client with permitted Python, network and persistent filesystem access. Checks do not install anything. A new version is offered once; replacement requires your approval. Private preferences remain separate.

Without filesystem access, the assistant can offer the official ZIP for manual import and only deduplicate checks within the conversation. Managed plugins use their own updater. Existing installations need a first manual upgrade to acquire this helper. Preview.14 is published; use the versioned download links above.

See [the update implementation and publication procedure](decisions/003-skill-updates.fr.md). No background scheduler is installed.
