# LinkedIn Topic Finder

> **Discovery**: Start with any material or no idea. A clear intent carries forward. If only you can clarify it, expect one question about your situation. The internal brief contains the subject and intent plus known facts and your stated position when available.

A story tells what happens directly. Dialogue, conflict and twists are optional.

**Suzie · Topics**, the topic finder of your [editorial team](../../README.md#your-editorial-team).

[← All skills](../../README.md) · [Français](README.fr.md)

Find concrete topics and angles for your readers from an intention, a theme, notes, or existing work. Prepare one post or complementary subjects for a campaign without inventing experiences.

**Requires:** your context or material, completed through a few useful questions if needed. No BarakaSocial account required.

[Install](#install) · [Update](#update) · [Use](#use) · [Copyable examples](#examples) · [Personalize](#personalize)

<a id="install"></a>
## Install this skill

**Distributed version: preview.14.** It includes themes → idea or post outcome → treatment → topics. Import the versioned ZIP below in Claude Desktop through Customize > Skills. Code mode is not required. Existing installations are not automatically updated.


In Claude Code or Codex, copy this request:

```text
Install linkedin-topic-finder in my personal skills for this client.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Folder: skills/linkedin-topic-finder
Use the repository version and copy SKILL.md with the entire references/ folder.
Read the instructions before installing. If this skill already exists,
compare its origin and contents before replacing it.
Preserve my personal preferences and MCP configuration.
```

**In Claude with ZIP import:** download the [preview.39 ZIP](https://github.com/kconde2/barakasocial-linkedin-claude-skills/releases/download/v0.1.0-preview.39/linkedin-topic-finder.zip) and upload the complete archive through skill management. It contains `SKILL.md` with three shared references and the update helper. [Installation options](../../docs/guide.md).

<a id="update"></a>
## Update this skill

If you installed the skill locally, copy this request into Claude Code or Codex:

```text
Update my existing linkedin-topic-finder from main.
Repository: https://github.com/kconde2/barakasocial-linkedin-claude-skills
Source folder: skills/linkedin-topic-finder
Check which copy is installed. If it has personal edits or comes from a different
source, show me the differences and ask before replacing it. If the files
already match, tell me. Otherwise update the existing skill folder with
SKILL.md and all of references/. Preserve my editorial profile, personal
preferences and MCP configuration. Tell me the installed version.
```

If your skill is synced from Claude.ai, update the original in Claude with the ZIP linked above. [How Claude syncs skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

<a id="use"></a>
## Use the skill

Run `/linkedin-topic-finder` by itself to start with a choice. Explore from scratch, bring a theme or notes, or choose an outcome for a post or campaign. The skill asks questions for the path you choose, then lets you adjust the criteria, sources, preferred wording and output. For tables, you can pick a layout or let the skill choose. You can also give a ready-to-run request:

```text
Use linkedin-topic-finder. I write for small-agency leaders.
A client approved a mockup, then requested 2 more screens. I offered a separate estimate; I do not know their response yet.
Suggest 3 topics that help readers recognize this situation or discuss the trade-off. Do not write the posts yet.
```

You receive a short table with stable IDs, topics/angles, why the reader would read now, and available material or gaps. A recurring situation or a lasting interest can give the reader a reason to stop. Goals and intended responses appear when they help you choose. The editorial question and supported contribution guide the selected brief without cluttering every row. The skill recommends an option without claiming it will perform. Ask for a different count or format if useful.

Whether you bring a topic or choose a proposed ID, the assistant reuses what you already said. If needed, it asks what you think, noticed, experienced, or want to explore. Selecting a topic does not endorse a proposed conclusion. No repeated interview when the material is sufficient, and no forced opinion, personal story, or sales pitch.

Choose a topic, then ask to write it. If `linkedin-post-writer` is available, it receives the same decisions without another discovery questionnaire. Otherwise, the assistant can draft from the brief when requested. Selecting a topic alone does not start writing.

The skill can also help define your readers' world and offer to retain it in your shared private profile. It reuses known context and distinguishes observations from hypotheses. [See shared context and saving](../../docs/guide.md#build-and-retain-shared-context).

## Start from your themes without a strategy form

Themes and audience are reusable context. Each post can have its own purpose. The skill can help articulate recurring ideas, but does not require central messages before topics. It reuses context and helps narrow an uncertain audience. Native question controls are used only when available, otherwise questions stay in chat.

```text
Use linkedin-topic-finder. My theme is [theme] and my readers are [audience].
Here is my idea: [idea or observation]. For this post I want [outcome].
Help me sharpen it and suggest a treatment supported by my material.
Do not require a global strategy or central messages.
```

```text
I have no idea. Within [theme], help me find topics for [audience]
to [outcome of this post]. Here is what I can contribute: [material].
Ask a question if an essential detail is missing.
```

To revisit a recurring idea, ask for a new example, objection or demonstration. The skill checks for a different contribution in accessible content without promising complete novelty or performance.

**Next step:** At the end of each run, the skill offers the possible next steps of the BarakaSocial process in one question (write the chosen topic with Post Writer, more topics), recommended first, and waits for your choice. This skill itself saves nothing.

<a id="examples"></a>
## Invite discussion or revisit a conviction

Using only the sources you allow, Suzie explains which situation gives readers the strongest reason to compare experiences or disagree. She identifies who faces the decision, what's at stake and what the evidence supports. A message you've confirmed can return if a new case tests it. A new headline alone doesn't count. Suzie flags overlap and gaps in the material she can check.

## Ready-to-copy requests

Replace placeholders with your information. These are chat requests, not terminal commands.

### I have no idea

```text
Use linkedin-topic-finder. I work in [field] and want to reach [people] for [purpose].
Help me find material in my past work, observations, questions, or resources. Ask only what is missing before suggesting topics. Do not invent my experience.
```

### Turn a theme into specific topics

```text
Use linkedin-topic-finder. Theme: [theme]. Reader: [reader].
What I can support: [notes or resources]. I want something worth saving and sending to a colleague.
Propose 3 specific angles. Flag any missing evidence.
```

### Find topics that genuinely divide opinion

```text
Use linkedin-topic-finder. Find 3 topics that genuinely divide opinion, new compared with our conversation and the supplied content. Keep my audience and intent.
For each, show the real disagreement between 2 defensible positions and what supports them. Do not attribute any experience or opinion to me unless I have confirmed it. Suggest the topics without drafting the posts.
```

After choosing topics:

```text
Show me the posts for [selected IDs]. Reuse my material and perspective. If my position on a disagreement is missing, ask before drafting.
```

### See drafts about those disagreements immediately

```text
Use linkedin-topic-finder. Find 3 new topics that genuinely divide freelancers and agency owners. Keep my intent.
Exclude topics already covered in this conversation or my supplied content. For each, show the concrete disagreement, then write an opinion draft for discussion.
Do not invent personal experiences or present these positions as mine.
```

### Prepare a sales campaign

```text
Use linkedin-topic-finder. Prepare topics for 3 sales posts about [offer] for [audience].
Here is what it actually provides: [contents and limits]. Available evidence: [material].
Propose complementary angles without invented testimonials or urgency. No writing or scheduling yet.
```

Each sales topic is then written with [Post Writer Sales](../linkedin-post-writer-sales/README.md), one post at a time, with a different human story and proof for each.

### Change the response, then write

```text
Keep my material and audience. For this post only, prioritize a useful discussion instead of saving.
Choose the best supported topic and write one post using linkedin-post-writer if available. Do not save this preference.
```

### Find topics in my account

```text
Use linkedin-topic-finder. Read my BarakaSocial posts through available MCP tools to find 3 new angles for [audience and goal].
Read the selected posts before proposing reuse. Explain missing access or metrics. Do not save or publish anything.
```

Account access is optional and depends on the connected tools. External research, if used, is attributed; examples and hypotheses stay distinct from verified facts. No automated audience messages, paid analysis, idea saving, or publication.

<a id="personalize"></a>
## Personalize

Reuse the same private author profile as the other skills. Configure only what helps: audience, goal, voice, expertise, optional pillars, offers, or desired reader responses. A campaign is temporary unless you explicitly ask to retain its settings.

```text
Personalize these skills for [author and audience]. My direction is [direction].
I want readers to [response]. Keep these choices in this conversation for now.
```

[Shared preferences](../../docs/guide.md#personalize-the-skills) · [Skill instructions](SKILL.md)
