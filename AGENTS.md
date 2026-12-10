# Repository rules

## Skill language and behavior

- Write SKILL.md instructions and descriptions in English. Respond to users in their requested language. Examples may demonstrate another language when explicitly useful.
- Preserve the validated workflow when translating. Do not add product behavior during a language-only change.
- Keep French and English user documentation aligned. Use straight apostrophes in French, no em dashes and no comma before et, ou, ni, mais, donc, or or car.
- The catalogue Install link points to each skill's installation section, not directly to a ZIP. Keep ZIP downloads on the skill's page. Explain required companion skills.
- Never publish, schedule or attach media to LinkedIn through these skills. A skill may offer to save the post and its image as a BarakaSocial draft (no date) only with the user's explicit agreement, as described in each skill's `references/process.md`. Respect each skill's boundaries and the user's scope.

## Interaction rules (every skill)

- Naming: a router's specialist takes the router's name plus its specialty. Image Finder routes to `linkedin-image-meme` and `linkedin-image-infographic`; Post Writer routes to `linkedin-post-writer-<specialty>` (`linkedin-post-writer-sales` today; future `-story`, `-opinion`, `-calcul`). The router keeps an extensible routing table, passes the material and every choice already made, looks for the sibling `../<specialist>/SKILL.md` first and, when the specialist is missing, says so and offers to install it.
- Every skill knows the shared process in `references/process.md` (identical copy in each skill folder; edit one, copy to all, the tests check they match). At the end of each run, a skill writes 2 to 4 next steps from that process at the end of its final message (numbered, recommended first, plus "stop here", then "Regardez, puis dites go ou donnez votre choix"); a number or the user's words is the pick, while "go" means "show me the choices" and opens the native question card in the next turn with exactly those steps. It never starts a next step without the user's choice, and never offers or performs an action outside its listed next steps (route it to the skill that owns it).
- Every step line printed by `scripts/flow.py` carries the trail of the whole mode (✓ done, – skipped, ● current, ○ to do): the agent shows it at the top of its reply so the user always knows where the work stands.
- Declare a skill's next steps as `choices` on its last author step in `flow.json` (`label`, plus `handoff` and `handoff_mode` to another skill, `returns` when that skill hands back, `loop` to an earlier step, or `stop`). The agent then offers them with `flow.py offer <ids>` (recommended first) and records the pick with `flow.py done <step> --choice <id or number> --answer "<user's words>"`; the script refuses an undeclared choice and a bare "go". Every locked skill with a `next` step declares them (stop last); a choice may also `restart` a mode for a new run, and a `loop` choice is offered only in the modes that declare that loop. Linkedin-comment-writer ends on its save or like step and has no `next` step.
- Ask with the native question tool of the current client: `AskUserQuestion` in Claude Code, `request_user_input_async` or `request_user_input` in Codex (when the mode allows it), `clarify` in Hermes, otherwise the client's own choice tool. Without one, ask one short chat message with numbered options. Never assume a tool from the product name.
- Several independent decisions (for example image type, meme source, number of proposals) go in one call with one question block per decision, each with its own options. Never merge decisions into combined options. A dependent decision gets its own block marked with its condition ("if Meme").
- Visual options (memes, generated images, infographics) are shown as a table in the chat before asking, one row per option with its own thumbnail or mock-up, the exact text of each panel and the panel that carries the punchline. A separate browser page is only a fallback for clients that cannot show images.
- The recommended option comes first with its reason in one line. Silence, a preselected option or an asynchronous tool returning is never the user's choice.
- A skill that needs a missing section of the shared profile (`references/profile-schema.md`) offers to fill that section only, in the same chat, with linkedin-onboarding in its just-in-time mode (3 questions at most, pre-filled answers marked inferred, written after explicit agreement), then resumes its task where it stopped; or it continues without and says what will be weaker. The full onboarding is never a prerequisite. Edit `profile-schema.md` once and copy it to every skill that ships it.
- Model the system as a two-level statechart (UML state machine, Mermaid `stateDiagram-v2`): `scripts/build_flow_diagrams.py` draws it from each `flow.json` and the `process.md` tables into `docs/processus/flows/` and each locked skill's `references/flow-map.md`. Never edit those by hand; rerun the script after changing a `flow.json` or `process.md` (the tests fail on drift).
- When adding or changing a skill, update `references/process.md` (its row in the next-steps table), the process diagrams in `docs/processus/` (then rebuild the atlas with `scripts/build_process_atlas.py`) and both READMEs.

## Editorial team names

- Every skill has a team name: "First name · Role" (README, public page). A sub-specialist uses "First name · Parent role - Specialty".
- The first name evokes the role, by its sound or its meaning (Suzie · Sujets, Rémi · Rédacteur, Iris · Visuels).
- One name per skill, no two names alike, women and men balanced.
- Role words agree with the first name (Rédactrice, Relectrice).
- A new skill gets its name in the same commit that adds it: in both repository READMEs (team table), at the top of its own READMEs, and in the public page PR.
- The technical name (slug) never changes once published.

## Distribution

- Keep AGENTS.md and repository README pages outside installed ZIPs.
- Package complete skill folders with required references and scripts. Verify reproducible archives and run the tests before publication.
- Existing published archives are immutable. Assign a new version to changed skills and keep matching source tags, ZIP URLs and documentation.
- Preserve catalog release history and verify downloaded published bytes before activating a catalogue entry.
- Legacy skills use updates.json. Visual skills use image-updates.json because legacy clients reject unknown skill names. Preserve separate caches and helper allowlists.
- The 13 other skills use more-updates.json with their own helper copy (`scripts/skill_updates.py` from `scripts/more_skill_updates.py`) and their own cache. Never add a skill name to updates.json or image-updates.json: installed helpers reject the whole catalogue on an unknown name. A new skill joins more-updates.json.
- Keep helper copies identical within each family. Do not imply image viewing or editing is available in every client. Record actual test limitations.
- In this repository, commit and push validated changes directly to `main` once tests pass; no pull request is needed. Never add Co-Authored-By.
- Publishing a release and activating the update catalogues still require an explicit request for each batch. Then run `python3 scripts/release.py <version> --title ... --notes-file ...` (try `--dry-run` first): it checks, packages only the skills at that version, creates the release with exactly those ZIPs, activates both catalogues and `public-skills.json` from verified downloads, moves the README and guide ZIP links, tests, commits and pushes. Never upload `dist/*.zip` by hand.
- `public-skills.json` lists the published version of each skill and is read by the application's public pages. A release needs no application change. Changes to the application (`barakasocial-v0`, public skills page) are only needed when a skill page's text changes or for a new skill; they always go through a pull request, never pushed to its `main`. Do not merge an application PR unless requested.

## Checks

Run `python3 -m unittest discover -s tests -p 'test_*.py'`, package changed skills with scripts/package_skill.py and build the relevant candidate catalogue. Update public catalogue only after published asset verification. Never package user posts, credentials or private profiles.
