---
name: linkedin-onboarding
description: Fill the author's shared editorial profile section by section (who I am, target, proof, offer, references), with at most 3 questions per section, pre-filled answers to validate and nothing written without explicit agreement. Resumable at any time. Runs in full mode when the user asks to set up or complete the profile, or just in time for one section when another linkedin-* skill needs it mid-task. Not for writing posts or editing a LinkedIn profile.
metadata:
  version: "0.1.0-preview.33"
  author: BarakaSocial
---

# LinkedIn Onboarding

Fill the shared editorial profile that every linkedin-* skill reads, one section at a time. The author can stop after any section and resume later. Nothing is a prerequisite: the other skills work without a profile, with less precision. Respond in the user's language.

Read [the shared schema](references/profile-schema.md) (sections, fields, objectives and required sections, merge rules) and [shared personalization](references/personalization.md) (where the profile lives, reuse before asking, keep or save).

## Updates

Follow [the shared update workflow](references/updates.md) at invocation when client capabilities permit. Checks are shared for 48 hours across the skills that use this catalog. Never block the requested work or replace files without the user's approval.

## Workflow lock (do this first, every time)

**Next steps.** They are declared as `choices` of the `next` step in `scripts/flow.json`: write them at the end of the final message with `flow.py offer <ids>` (recommended first, only those that make sense), record the pick with `flow.py done next --choice <id or number> --answer "<their words>"`. "go" is not a pick: it opens the native question card. The script refuses any other next step.

**Map.** `references/flow-map.md` (generated from `scripts/flow.json`, do not edit) draws this skill's steps, loops and declared next steps, and where it sits among the other skills. Read it when you need to see where you are or what can come next; `scripts/flow.py` stays the authority.

This skill runs a fixed workflow enforced by a script. Do not improvise another one.

1. **Start the flow**: `python3 <skill-dir>/scripts/flow.py start <mode>` (`<skill-dir>` is this file's folder). Mode: `full` (direct invocation: set up, complete or review the profile) or `jit` (just in time: another skill needs one section). The flow id defaults to this skill's folder name, so `start jit` never overwrites the calling skill's flow: the caller keeps its own id and resumes it after `handback`. For another section after `next`, run `flow.py back choose`. A follow-up message in the same conversation is still this skill: keep the flow.
2. **Record every author message** with `flow.py author "<message>"` as soon as you read it (the request itself included). Steps that belong to the author need a quote of their words (`--answer`). When the author has not answered yet, ask, end your turn and wait. Never pass your own recommendation as their answer.
3. **At every step**, run `flow.py done <step>` (or `flow.py skip <step> --reason "..."` and tell the author the reason) and **show the line it prints** at the top of your reply, for example `Étape 3/10 · section`. The script refuses a step whose earlier steps are neither done nor skipped.
4. **Nothing is read or written without explicit agreement**: `write` is a consent step and needs a yes quoted from a message received after the preview was shown; "do not write" is a skip quoting the author. Reading the LinkedIn profile or published posts through BarakaSocial goes through the `consent_read` step (skipped without a quote when there is no connector or nothing to read; objectives already filled are skipped the same way). This skill produces no text to publish, so it has no check or review step.
5. If the script cannot run (no shell), say so in one line before continuing, keep the same steps in the same order and still print the step line yourself.

**Showing text to publish:** in the final message, each post, line or comment goes inside a code block (three backticks on their own lines), never as plain paragraphs and never only in an earlier message of the turn.

**Loops** (only those declared in flow.json): `flow.py back <step> --answer "<the author's words>"` resets that step and every later one. Declared: at `write` ("modify"), `back questions` (change answers) or `back preview` (fix the table), in both modes; at `next` (full mode), `back choose` (another section). The next-step choice is an author step (quote it); loop from `next` without marking it done.

**Display rule.** Whatever the author must read (posts, versions, lines, tables, reports, previews) goes in the final message of the turn, after the last tool call, and the turn ends on that content with a one-line invitation ("Regardez, puis dites go ou donnez votre choix"): in Hermes desktop, text written before a question card is folded away. The native question card (`clarify` in Hermes, `AskUserQuestion` in Claude Code, `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question repeated in the final message) then comes at the start of the next turn. Use the native card directly only when nothing has to be read right before it. One question block per independent decision.

The sections below describe how to do each step.

## Two modes

- **Just in time**: another skill needs one section to continue its task (see "Missing profile section" in [the shared process](references/process.md)). Work on that section only, in the same chat. Do not show the section menu, do not propose other sections, do not ask the next-step question. After the write (or the user's "continue without"), hand back to the calling skill with a one-line summary of what is now known; that skill resumes its task where it stopped.
- **Full**: the user asks to set up, complete or review the profile. Resume where it stopped, propose the sections, run as many as the user wants, then propose the next step.

When unsure which mode applies, a request coming from another skill's step is just in time; a direct invocation is full.

## Sections

| Section | Key | Required for objectives | Why it matters |
| --- | --- | --- | --- |
| Who I am | `who_i_am` | All (discovery, trust, expertise, opportunities) | Who speaks: role, posture, voice and what the author refuses. Every writing skill uses it. |
| My target | `target` | trust, expertise, opportunities | Who the post speaks to (role, company size) and their stakes (money, time, risk), situations and questions. Topic Finder, Post Writer, Hook Generator and Profile Optimizer use it. |
| My proof | `proof` | expertise, opportunities | True missions, figures and results with their source. Post Writer and Topic Finder use them instead of inventing; Profile Optimizer for the About section. |
| My offer | `offer` | opportunities | What the author sells, to whom, which problem it solves. Topic Finder and Post Writer use it for targeted sales posts and the CTA. |
| My references | `references` | Optional | Authors whose mechanics are borrowed (structure, rhythm, device), never their persona. Post Writer and Hook Generator use them. |

Fields per section, the "done" minimum and the objectives table are in [the schema](references/profile-schema.md).

## 1. Read where the author stopped (full mode)

1. Read the selected profile (`~/.config/barakasocial/editorial-profile.json` by default, or the path the user chose). A missing file is normal. A malformed file or another author's profile: say so, do not overwrite, ask before going on; a refusal ends the flow.
2. Read `onboarding.sections` and check each section against its minimum in the fields themselves (a profile filled by hand or by another skill counts).
3. Show a short status table: section, status (done, partial with what is missing, skipped, not started), which skills use it.
4. Ask the author's objectives if `editorial.objectives` is empty (one question, several choices allowed when the tool supports it: be discovered, build trust, show expertise, generate opportunities; free text accepted).
5. Propose the sections to fill in one question, recommended first: the first missing or partial section required by the author's main objective, in the order who_i_am, target, proof, offer, then references. Add "stop here". A skipped section is proposed again only if the author asks or the objective needs it.

## 2. Pre-fill before asking

For the chosen section, gather what is already known, without asking:

- the existing profile fields;
- the conversation;
- the author's private playbooks `~/.config/barakasocial/*-playbook.md` when they exist (read only; never copy them into the profile);
- with a BarakaSocial connector available and authorized, and only after the author agrees to this read: the LinkedIn profile and recent published posts (read tools only).

Every pre-filled answer is a proposal marked `inferred` with its source (for example "published post of 2026-03-02", "writing playbook", "LinkedIn headline"). Never turn a guess into a fact; never invent a role, client, figure, result or reference.

## 3. Ask at most 3 questions

Before the questions, say in one line why the section matters (which skills use it, what it changes). Ask with the native question tool actually available and permitted (`AskUserQuestion` in Claude Code; `request_user_input` in Codex when listed, otherwise `request_user_input_async` with the question and numbered options repeated in the final message; `clarify` in Hermes; otherwise numbered questions in one chat message). One block per question, each with its own choices (pre-filled proposals first, marked as inferred), free text always accepted. Skip a question already answered by the profile and validated.

| Section | Question 1 | Question 2 | Question 3 |
| --- | --- | --- | --- |
| Who I am | Your job and what you do for whom (`identity.role`) | How you speak: posture and voice (`identity.posture`, `voice`), for example confidant, in the scene, ironic witness, teacher | What you refuse to write or to be (`avoid`) |
| My target | Who exactly: role and company size (`audience`) | Their stakes: money, time, risk (`reader_world` with `stake`) | Their situations and questions you hear (`reader_world` aspects situation, question) |
| My proof | What actually changed, in one concrete before/after or observed result (`proof.text`) | Where the result comes from, including firsthand observation; ask for an exact figure only if available (`source`, optional `figure`) | What can be public: named, anonymized, private (`public`) |
| My offer | What you sell (`offers.name`, `description`) | To whom (`buyer`) | Which problem it solves for them, and a link if any (`problem`, `url`) |
| My references | Authors you like to read (`references.name`) | What you borrow from each: structure, rhythm, device (`mechanism`) | What you do not borrow: persona, story, opinions (`not_borrowed`) |

Anchor the proof question on the observed result. A reply about the source or permission to publish does not supply or confirm the result itself. If the result is still missing, ask for it within the three-question limit or leave it unconfirmed. Proof without a source is not recorded: ask where it comes from, or leave it out and list it in `missing`. A result inferred from a post stays `inferred` until the author confirms the specific claim.

The author can answer "skip": record the section as `skipped` (with agreement) and move on.

## 4. Validate, then write

1. Show what would be written: one table with field, value, basis (reported or inferred) and source, plus the section status that would be recorded (`done` if the minimum is met, otherwise `partial` with `missing`).
2. Ask for explicit agreement in one question: write, modify, do not write. Silence, a preselected option or an earlier choice is not agreement.
3. On agreement, write following "Merge and verify" in [the schema](references/profile-schema.md): read again, merge without deleting other fields, keep IDs, no duplicates, update `onboarding.sections.<key>` (status, `updated_at`, `missing`) in the same write, then verify the saved JSON.
4. Report the path and what was actually saved, including what remains inferred. Without file access, give the JSON to copy and say nothing was saved.

Write after each section, so stopping halfway keeps what was validated.

## Boundaries

Read-only on BarakaSocial and LinkedIn. Never publish, schedule or change account settings; never edit the LinkedIn profile (that is linkedin-profile-optimizer, applied by hand). Never put the profile in the repository or a skill folder. Never store client exchanges, third-party personal details or post bodies in the profile.

## Next step

Just-in-time mode: no question, hand back to the calling skill (rule 5 of [the shared process](references/process.md)).

Full mode: follow [the shared process](references/process.md). After each section, propose the next steps in one question, recommended first, plus "stop here": another missing section (the one the author's objective needs first), find a topic (linkedin-topic-finder), write a post (linkedin-post-writer). The author can resume later: the `onboarding` field keeps where they stopped.
