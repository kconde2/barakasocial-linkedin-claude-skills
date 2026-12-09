# Shared editorial profile: version 1

Read when interpreting structured reader knowledge, checking which profile sections exist, or saving a reusable profile. This is an instruction contract, not an automatically running storage service. All fields except `schema_version` are optional. Preserve existing profiles and unknown fields without migration. Store outside the skill installation and public repository.

## Existing preferences

| Field | Shape |
| --- | --- |
| `schema_version` | Number `1`. Do not overwrite unsupported versions. |
| `author`, `audience`, `voice`, `language` | Strings. `audience` is the intended audience, not a measurement of actual followers. |
| `avoid` | Array of strings. |
| `cta` | Object with `mode` and optional exact supplied `url`, `placement`. |
| `editorial` | Object with optional fields below. |
| `editorial.goal`, `reader_promise`, `expertise` | Strings within `editorial`. |
| `editorial.pillars`, `reader_responses` | Arrays of strings within `editorial`. Responses accept free text. |
| `editorial.offers` | Array of objects with supplied `name`, `description` and optional exact `url`. Optional `buyer` (who buys it) and `problem` (what it solves for them). |

## Author preferences

Two optional top-level arrays hold the author's own rules of form, written only by linkedin-preferences after the author validates each one:

| Field | Shape |
| --- | --- |
| `preferences` | Array of objects: `rule` (the exact rule, applied as is), `scope` (`posts`, `comments`, `images`, `profile` or `all`), optional `example` (before → after), `source` (the message or post it came from), `since` (ISO date). |
| `preferences_refused` | Array of objects: `rule`, `since`. A refused rule is not proposed again unless the author asks for it. |

Every skill that writes or corrects a text applies the `preferences` within its scope, in addition to `voice` and `avoid`, without asking. A preference is the author's choice, not a measured result: it never goes into a playbook and never changes a score. Only linkedin-preferences writes these two fields.

## Reader knowledge and author perspectives

Two optional arrays inside `editorial` extend version 1 without changing older fields:

- `reader_world`: entries describing the intended or observed reader's context, situations, aspirations, constraints, questions, decision criteria or emotions.
- `author_perspectives`: entries describing the author's expressed or inferred views, reasoning or uncertainties. No mandatory manifesto or opinion checklist.

Both use the same entry shape, with `aspect` required only for `reader_world`:

| Field | Meaning |
| --- | --- |
| `id` | Stable local string, such as `RW-001` or `AP-001`. Keep existing IDs when correcting an entry. |
| `text` | A concise statement or question, not a transcript or complete document. |
| `basis` | `reported` for an attributed statement/observation; `inferred` for a model interpretation. Reported does not mean independently verified or representative of an entire audience. |
| `source` | Concise traceable origin: supplied conversation, selected profile field, available memory with identifiable context, document reference or actual URL. Never invent a source, quote or memory. An inference cites its premises here. |
| `recorded_at` | Actual date of first recording, `YYYY-MM-DD`, when available; omit if unknown. Not the event date. Do not change it on an unchanged replay. |
| `reader` | Optional segment/context to which the entry applies. Necessary when it differs from or narrows the selected audience. |
| `aspect` | For `reader_world`: `context`, `situation`, `aspiration`, `constraint`, `question`, `decision_criterion`, `emotion`, or `observed_audience`. Keep observed audience distinct from intended audience. |

Use inferred entries to explore topics and ask useful questions, not as autobiographical facts. A plausible reader emotion is not proof that the author felt it. Saving an inference does not confirm it. Only an explicit correction or adoption by the author supports changing the relevant entry to `reported`; record that new source. Agreement about plausibility alone leaves it `inferred`. An author's endorsement of a market hypothesis is not independent market evidence.

Minimal synthetic example (not a default profile or a fact about a real person):

```json
{
  "schema_version": 1,
  "author": "Example author",
  "audience": "Small agency owners",
  "identity": { "role": "Freelance developer who scopes small web projects", "posture": "confidant" },
  "editorial": {
    "goal": "Explain project scoping decisions",
    "objectives": ["trust", "expertise"],
    "reader_world": [
      {
        "id": "RW-001",
        "aspect": "question",
        "text": "How can I assess a small request before promising a delivery date?",
        "basis": "inferred",
        "source": "Supplied example: a button change also affects permissions",
        "stake": "time"
      }
    ],
    "proof": [
      {
        "id": "PR-001",
        "text": "Scoped a client-portal change before quoting it",
        "figure": "3 days instead of the 1 day first requested",
        "basis": "reported",
        "source": "Author's explicit statement in this synthetic example",
        "public": "anonymized"
      }
    ],
    "author_perspectives": [
      {
        "id": "AP-001",
        "text": "I examine affected permissions before estimating a change.",
        "basis": "reported",
        "source": "Author's explicit statement in this synthetic example"
      }
    ]
  },
  "onboarding": {
    "sections": {
      "who_i_am": { "status": "done", "updated_at": "2026-01-15", "missing": [] },
      "target": { "status": "partial", "updated_at": "2026-01-15", "missing": ["reader situations"] }
    }
  }
}
```

## Profile sections and onboarding

The profile is filled by sections, at any time and in any order, with linkedin-onboarding or any skill's setup. A section can stay empty: skills still work, with less precision. Sections reuse the existing fields first; the new fields below are optional additions to version 1.

| Section (`onboarding` key) | Fields | Used by |
| --- | --- | --- |
| Who I am (`who_i_am`) | `author` (name), `identity.role` (job and what the author does for whom), `identity.posture` (how the author speaks: for example confidant, in the scene, ironic witness), `voice`, `language`, `avoid` (what the author refuses), `editorial.author_perspectives` (convictions) | Every writing skill: who speaks, voice, what never to write |
| My target (`target`) | `audience` (precise role and company size), `editorial.reader_world` (stakes, situations, questions), `editorial.reader_responses` | linkedin-topic-finder, linkedin-post-writer, linkedin-post-writer-sales, linkedin-hook-generator, linkedin-profile-optimizer: who the post speaks to and what is at stake for them |
| My proof (`proof`) | `editorial.proof`, `editorial.expertise` | linkedin-post-writer (true facts), linkedin-post-writer-sales (proof beat), linkedin-topic-finder (expertise topics), linkedin-takeaway-line (number device), linkedin-profile-optimizer (About) |
| My offer (`offer`) | `editorial.offers` (with `buyer`, `problem`), `cta` | linkedin-topic-finder (opportunity topics), linkedin-post-writer-sales (sales posts: offer, price, link), linkedin-post-writer (CTA), linkedin-profile-optimizer |
| My references (`references`) | `editorial.references` | linkedin-post-writer (voices), linkedin-hook-generator: mechanics to borrow, never a persona |

New optional fields:

| Field | Shape |
| --- | --- |
| `identity` | Object with optional strings `role` and `posture`. |
| `editorial.objectives` | Array, in priority order, of `discovery`, `trust`, `expertise`, `opportunities` (see the table below). Free text stays in `editorial.goal`. |
| `editorial.reader_world[].stake` | Optional on an entry: `money`, `time` or `risk`, the reader's stake the entry describes. |
| `editorial.proof` | Array of entries: `id` (`PR-001`), `text` (mission, result or fact), optional `figure` (exact number with its unit), `source` (required: where the fact comes from, such as the author's statement in a dated conversation, a published post with its date, a document or a URL), `basis` (`reported` or `inferred`), optional `recorded_at`, optional `public` (`named`, `anonymized` or `private`). |
| `editorial.references` | Array of entries: `id` (`RF-001`), `name` (author or account), `mechanism` (what is borrowed: structure, rhythm, device), `not_borrowed` (what stays theirs: persona, life story, opinions, catchphrases), optional `source`. |
| `onboarding` | Object `{ "sections": { "<key>": { "status": "done" or "partial" or "skipped", "updated_at": "YYYY-MM-DD", "missing": ["field or question still open"] } } }` with keys `who_i_am`, `target`, `proof`, `offer`, `references`. A missing key means the section was never started. |

A section is `done` when its minimum is filled: who_i_am needs `identity.role` and `voice` or `identity.posture`; target needs `audience` and at least one `reader_world` entry with a `stake`; proof needs at least one `reported` proof entry with its `source`; offer needs at least one offer with `name`, `buyer` and `problem`; references needs at least one entry. Otherwise it is `partial` with `missing` listing what is open, or `skipped` when the author chose not to fill it. `onboarding` records progress only: the fields themselves stay the source of truth.

Proof is never invented. A proof entry with `basis: inferred` (for example a figure read in a published post) is a candidate: never use it in a post as a fact until the author confirms it, which changes it to `reported` with that confirmation as new source. A proof without a source is not saved. A reference borrows a mechanism only: never imitate the person, their story, their opinions or their catchphrases.

### Objectives and required sections

The four objectives are the families of topics. Each needs the sections below:

| Objective | Purpose | Required sections |
| --- | --- | --- |
| `discovery` | Be discovered | who_i_am |
| `trust` | Build trust | who_i_am, target |
| `expertise` | Show expertise | who_i_am, target, proof |
| `opportunities` | Generate opportunities (targeted sales posts) | who_i_am, target, proof, offer |

`references` is optional for every objective.

### Missing section

The full onboarding is never a prerequisite. When a skill needs a section that is missing or partial for the requested work, it says so in one line, explains why (what the section would change in this result), and offers to fill that section now in the same chat or to continue without it. Filling now runs linkedin-onboarding in its just-in-time mode for that section only (3 questions at most, pre-filled and validated, written after explicit agreement), then the skill resumes its task exactly where it stopped with the new information. Continuing without it states in one line what will be weaker. Never block the work, never fill the gap with invented facts. Offer it once per conversation and section; a refusal stands. The shared process (`references/process.md`) details the steps.

## Merge and verify

Read the selected file before writing; resolve a different author's identity before reuse. Do not overwrite malformed data or incompatible field shapes. Explain the conflict and continue in chat if possible. There is no need to populate all fields.

Save only the requested changes, after the author's explicit agreement on what will be written. When saving a section, also update its `onboarding` entry (status, `updated_at`, `missing`) in the same write. Merge objects without deleting unrelated or unknown nested fields. Reuse an entry with the same ID or same meaning, scope and basis instead of appending duplicates. Preserve different sources or conflicting observations rather than silently flattening them into a universal fact. Keep prior unknown properties when updating an entry. For unchanged input, leave the file unchanged, including dates and IDs. Check the file again before replacement; if it changed since reading, re-read and merge instead of clobbering another update. Prefer writing a validated temporary sibling then replacing the destination, and verify the saved JSON.

Do not store raw client exchanges, identifiable third-party details, whole research documents or generated post bodies in these arrays. Use a minimal summary and an authorized resource reference when needed. Topic IDs, selected angles, campaign timing and one-post overrides stay in conversation unless separately requested; a profile save does not imply saving them.

Report the path and changes actually saved, including which entries remain inferred. Without durable filesystem access, provide a copyable JSON profile and explain that no file was saved. Never claim cross-session memory without storage the client can reuse.
