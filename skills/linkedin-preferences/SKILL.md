---
name: linkedin-preferences
description: Keep the author's own writing preferences (straight quotes, tone, layout, words to avoid) in the shared profile, only after the author validates each rule. Spots a preference when the author states one ("I prefer", "always", "never") or corrects the form of a text a skill produced, proposes the exact rule with its scope and an example, and writes it after the author validates, refuses or refines it; refused rules are not proposed again. Can also list, correct or remove saved preferences. Runs on direct request or when another linkedin-* skill offers "remember a preference". Not for measured results (linkedin-performance-review) nor facts about the author (linkedin-onboarding).
metadata:
  version: "0.1.0-preview.34"
  author: BarakaSocial
---

# LinkedIn Preferences

One job: what the author has said they prefer stays known from one post to the next, and nothing is kept without the author's validation. Respond in the user's language.

A preference is a rule of form or manner the author chooses, with no measured proof, applied at once (straight quotes for dialogue lines, no emoji in lists, never sign with the newsletter link). Two neighbours stay elsewhere: what the author's results show lives in the private playbooks (linkedin-performance-review); facts about the author live in the profile sections (linkedin-onboarding).

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. Never block the requested work or replace files without the user's approval.

## Workflow lock (do this first, every time)

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Start the flow**: `python3 <skill-dir>/scripts/flow.py start <mode>` (`<skill-dir>` is this file's folder; the flow id defaults to this skill's folder name, so the caller's flow is kept). Modes:
   - `direct`: the author invokes this skill ("remember that...", "note my preferences from this conversation", "show / correct / remove my preferences").
   - `routed`: another skill picked its `remember` next step and passes the spotted preference, its example and its own name. Same steps, ending with `handback`: the caller applies the validated rules and asks its remaining next steps.
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included; when routed, also the caller's author messages that show the preference). The `decision` step belongs to the author and is a consent step: it needs a quote of their words given after the question (`--answer`). When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."`) and **show the line it prints, copied verbatim** (do not reformat its trail) at the top of your reply: the step and the trail of the flow. The script refuses a step whose earlier steps are neither done nor skipped.
4. **Nothing to keep stops the flow**: no candidate preference means say so and `flow.py stop --reason` (when routed, hand back first).
5. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Loops** (only those declared in flow.json): at `decision`, "refine" runs `flow.py back collect --answer "<their words>"`: the rule is rewritten with their words and shown again. At `next`, the choice `more` goes back to `collect`.

**Display rule.** Whatever the author must read (the proposal table, the list of saved preferences) goes in the final message of the turn, after the last tool call, ending with "Regardez, puis dites go ou donnez votre choix". The native question card (`clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question repeated in the final message) opens the next turn, unless the author already answered. One question block per rule.

## Personalization

Read [shared personalization](references/personalization.md) and [the shared profile schema](references/profile-schema.md), section "Author preferences". The profile is `~/.config/barakasocial/editorial-profile.json` or the path the user chose. Read the private writing playbook (`~/.config/barakasocial/writing-playbook.md` by default) read-only, to spot conflicts; never edit it here.

## 1. Read

Read `preferences`, `preferences_refused`, `voice` and `avoid`. A missing profile is normal: it will be created at the write step with `schema_version: 1`. A malformed profile or one naming another author: say so, overwrite nothing, ask whether to continue.

## 2. Collect

Turn each candidate into one short rule another skill can apply as is, in the author's language. Sources, only these:

- **The author says it**: "je préfère", "toujours", "jamais", "arrête de", "ne mets plus", or the request itself ("retiens que...").
- **The author corrects the form** of a text a skill produced (punctuation, wording, layout, tone) in a way that can hold for other posts. A correction of a fact or of this post's content is not a preference.
- **Direct mode without a precise rule**: collect the form corrections of the conversation.

For each candidate give: the action (add, correct or remove an existing rule), the exact rule, its scope (`posts`, `comments`, `images`, `profile` or `all`), an example before → after taken from the conversation, and its source (the message or the post). These are the only signals: never infer a preference silently from anything else. One clear signal is enough.

To show the saved preferences, display them as a table (rule, scope, example, since) and ask which one to correct, remove or add.

## 3. Check

For each candidate, say when it:

- duplicates a rule already in `preferences`, `voice` or `avoid` (do not propose it again as is);
- conflicts with another preference, `voice`, `avoid` or a **Confirmed** line of the playbook (quote the line and its rates; the author keeps the last word);
- is in `preferences_refused` (propose it again only when the author asks for it).

## 4. Propose

One table in the final message, one row per rule:

| Action | Rule as it will be written | Scope | Example before → after | Duplicate or conflict |
| --- | --- | --- | --- | --- |

## 5. Decision

In the next turn (or now when nothing must be read first), one question per rule in the same card: **validate**, **refuse** or **refine** (free text). Never one "validate all" button. Refine loops to `collect` with the author's words. Record the answer with `--answer`.

## 6. Write

Write exactly what the author decided, word for word: add the validated rule to `preferences` as `{rule, scope, example, source, since}`, correct it in place, or remove it; append refused rules to `preferences_refused` as `{rule, since}`. Preserve every other field, unknown properties and the order; no duplicates. Read the file back, then give its path and what changed. If writing fails, say nothing was saved and give the rule to copy. Never put a profile in a ZIP or a repository.

## Boundaries

This skill writes only the author's profile, only after the decision step. It never edits a post, a playbook, a skill file or the BarakaSocial account. Applying a new preference to an existing post is the `apply` next step, done by linkedin-post-writer with its own save question. A preference never authorizes an invented fact, never changes BarakaSocial's scoring, and is never presented as a measured result.

## Next step

Follow [the shared process](references/process.md). Routed: hand back what was written, refused or left, no question here; the caller applies the validated rules and asks its remaining next steps. Direct: the choices declared in `scripts/flow.json`, offered with `flow.py offer`:

- **Apply to the current post** (`apply`, only when a post is being worked on): load linkedin-post-writer in its `refine` mode with the post, its postId and the validated rules; the post changes only after its own save question.
- **Another preference** (`more`): back to `collect`.
- **Stop here** (`stop`).
