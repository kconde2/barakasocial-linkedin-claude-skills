# Test and contribute

[Home](../README.md) · [Français](contributing.fr.md)

A [three-case isolated behavioral smoke check](../tests/behavior-smoke-results.md) covered missing MCP, actual profile persistence, and a temporary preference override. It does not validate native client dialogs or connected MCP paths.

The [manual evaluation cases](../tests/manual-cases.md) help assess actual output in Claude. They cover concrete topics, missing information, fabricated numbers, language, and out-of-scope requests. The preview has not yet been evaluated in the user's Claude account.

The [writer evaluation cases](../tests/writer-manual-cases.md) cover format choices, optional hook coordination, missing material, and factual fidelity. These are manual scenarios, not automated proof of writing quality.

The [analyzer cases](../tests/analyzer-manual-cases.md) cover MCP availability, preview versus saved diagnostics, version fidelity, and real reviewer provenance. The [personalization cases](../tests/personalization-manual-cases.md) cover interactive questions, scoped preferences, and honest persistence. These cases require behavioral execution; their presence is not a passing evaluation.

The repository stays simple:

```text
skills/<skill>/SKILL.md                   Installable instructions (22 skills)
skills/*/references/process.md           Shared process map and interaction rules, identical in every skill
skills/*/references/personalization.md   Shared personalization guidance
skills/*/references/profile-schema.md    Shared private profile schema: sections, objectives and required sections, onboarding progress (identical in the 12 skills that read the profile)
skills/linkedin-image-*/references/panels.md   Shared panel layouts, identical in image skills that use the shared panel catalogue
skills/*/scripts/flow.json               Locked workflow of a skill: steps, modes, loops (21 skills)
skills/*/scripts/flow.py                 Workflow gate, byte-identical in every locked skill
skills/*/scripts/check_post.py           Mechanical post checks (typography, layout, French narration tense), identical in the 8 skills that write text (with references/reviewer.md)
docs/processus/                          Process diagrams and atlas (scripts/build_process_atlas.py)
docs/processus/flows/                    System map and skill state diagrams, generated (scripts/build_flow_diagrams.py, which also writes skills/*/references/flow-map.md)
tests/test_*.py                          Automated checks (packaging, shared copies, process, flow engine, diagrams)
evals/                                   Behavior evals with Claude Code (not run by unittest, see evals/README.md)
tests/*manual-cases.md                   Manual evaluation scenarios
scripts/package_skill.py                 ZIP packaging
scripts/release.py                       One-command release (on Kaba's explicit request)
public-skills.json                       Published version of each skill, read by the application's public pages
```

Check the packaging and rebuild the ZIP with Python 3:

To exercise the Human faces and Captioned montage renderer tests, use Python 3.9+ with Pillow. Check both modes with test images: no association without two separate approvals, no history without readback. Never put manifests, photos, evidence or history inside skill folders.

```sh
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/package_skill.py linkedin-topic-finder
python3 scripts/package_skill.py linkedin-angle-finder
python3 scripts/package_skill.py linkedin-hook-generator
python3 scripts/package_skill.py linkedin-post-writer
python3 scripts/package_skill.py linkedin-post-writer-sales
python3 scripts/package_skill.py linkedin-post-writer-from-image
python3 scripts/package_skill.py linkedin-comment-writer
python3 scripts/package_skill.py linkedin-takeaway-line
python3 scripts/package_skill.py linkedin-post-analyzer
python3 scripts/package_skill.py linkedin-post-compare-top
python3 scripts/package_skill.py linkedin-profile-optimizer
python3 scripts/package_skill.py linkedin-performance-review
python3 scripts/package_skill.py linkedin-image-finder
python3 scripts/package_skill.py linkedin-image-meme
python3 scripts/package_skill.py linkedin-image-meme-programmerhumor
python3 scripts/package_skill.py linkedin-image-meme-imgflip
python3 scripts/package_skill.py linkedin-image-meme-human
python3 scripts/package_skill.py linkedin-image-meme-caption
python3 scripts/package_skill.py linkedin-image-photo
python3 scripts/package_skill.py linkedin-image-infographic
python3 scripts/package_skill.py linkedin-onboarding
```

The generated `dist/` directory is ignored by Git. Each ZIP contains only the skill's files, without local configuration or user data.

[Profile optimizer cases](../tests/profile-optimizer-manual-cases.md) cover supplied material, optional MCP, stale/local versions, unseen images and proposal-only boundaries. These scenarios still require execution in the target client.

The [Topic Finder cases](../tests/topic-finder-manual-cases.md) cover responses, campaigns, writer handoff, and preferences. See the [preview.10 smoke results](../tests/topic-finder-smoke-results.md) for executed checks and remaining evaluation.


## Change a locked workflow

A locked skill's steps, their order, which ones belong to the author (`author`), need a fresh yes (`consent`), may be skipped (`skippable`, `autoskip`) or need real material (`material`), the loops of each mode and the declared next steps of its last author step (`choices`: `handoff` to another skill with `handoff_mode` and `returns`, `loop` to an earlier step, or `stop`; offered with `flow.py offer`, picked with `flow.py done <step> --choice`) live in its `scripts/flow.json`. `scripts/flow.py` is the same engine in every locked skill: never edit one copy alone.

1. Edit `skills/<skill>/scripts/flow.json` (and the `## Workflow lock` section of its SKILL.md when the modes, steps or loops it names change). A loop goes back to an earlier step of the same mode.
2. Regenerate the diagrams, then the atlas:

   ```sh
   python3 scripts/build_flow_diagrams.py
   python3 scripts/build_process_atlas.py
   ```

3. Run the tests. `tests/test_flow_diagrams.py` fails when a committed diagram differs from `flow.json`, when a mode names an undefined step, when a loop goes forward or when the `flow.py` or `check_post.py` copies differ. `tests/test_flow_engine.py` covers the gate itself.
4. Optionally run the [behavior evals](../evals/README.md) with Claude Code to see a real agent follow the new workflow.

## Interaction rules for skills

No proof is requested for an image you supply or a compatible licence. Credits and watermarks stay in place. Even when reuse rights are unknown, you can search, prepare, render normally and select without proof. Before transfer a bold warning accompanies the exact visual. In the same question choose to continue despite uncertainty, change the image or cancel. Attachment to the BarakaSocial draft requires separate approval after the uploaded preview. Nothing goes to LinkedIn. Private previews stay local. For prohibited or incompatible use the skill offers an alternative.

Every skill follows the same interaction rules, written in [AGENTS.md](../AGENTS.md) and in each skill's `references/process.md`:

- **Native question tool of the client**: `AskUserQuestion` in Claude Code, `request_user_input_async` or `request_user_input` in Codex (when the mode allows it), `clarify` in Hermes, otherwise the client's own choice tool or numbered options in chat.
- **One question block per decision**: several independent decisions go in one call, never merged into combined options.
- **Visual options in a table in the chat** before asking: thumbnail or mock-up, exact text of each panel, the punchline panel.
- **Missing profile section, just in time**: a skill that needs a missing section of the shared profile offers to fill it right there in the chat with linkedin-onboarding (that section only, 3 questions at most, written after agreement), then resumes its task where it stopped; or it continues without and says what will be weaker. The full onboarding is never a prerequisite.
- **Next step at the end of each run**: 2 to 4 steps of the shared process written at the end of the final message, recommended first, plus "stop here". A number or the user's words is the pick; "go" opens the native question card with exactly those steps. No action outside the listed steps.
- **Where the work stands**: every step line printed by `flow.py` carries the trail of the mode (✓ done, – skipped, ● current, ○ to do), shown at the top of each reply.
- **Changing or adding a skill**: update `references/process.md` in one skill folder, copy it to all the others (the tests check the copies are identical), update the process diagrams in `docs/processus/`, rebuild the atlas with `python3 scripts/build_process_atlas.py` and update both READMEs.
- **Naming of specialists**: a router's specialist takes the router's name plus its specialty. Image Finder routes to `linkedin-image-meme`, `linkedin-image-photo` and `linkedin-image-infographic`, and Image Meme routes its sources to `linkedin-image-meme-programmerhumor`, `linkedin-image-meme-imgflip`, `linkedin-image-meme-human` and `linkedin-image-meme-caption`; Post Writer routes to `linkedin-post-writer-<specialty>` (`linkedin-post-writer-sales` and `linkedin-post-writer-from-image` today; later `-story`, `-opinion`, `-calcul`). The router keeps an extensible routing table, passes the material and every choice already made, looks for the sibling `../<specialist>/SKILL.md` first and, when the specialist is missing, says so and offers to install it.

## Update helper distribution

Every skill ships a Python standard-library helper as `scripts/skill_updates.py` and its workflow in `references/updates.md`. There are three families, each with its own catalog, cache and allowlist, because a published helper rejects the whole catalog as soon as it names a skill outside its allowlist ("Unknown skill in catalog"):

| Family | Source helper | Catalog | Cache | Skills |
| --- | --- | --- | --- | --- |
| Legacy | `scripts/skill_updates.py` | `updates.json` | `~/.cache/barakasocial/skill-updates` | the first five skills |
| Visual | `scripts/image_skill_updates.py` | `image-updates.json` | `~/.cache/barakasocial/image-skill-updates` | Image Finder (and the old name Meme Finder) |
| More | `scripts/more_skill_updates.py` | `more-updates.json` | `~/.cache/barakasocial/more-skill-updates` | the 16 others |

Never add a name to `updates.json` or `image-updates.json`: installed clients of those families would stop seeing any update. The More helper skips names it does not know, so a new skill joins `more-updates.json` by adding its name to `SKILLS` in `scripts/more_skill_updates.py` (then the same copy in every skill of the family, and `MORE_UPDATES` in `tests/workflow_lock.py`). Keep each skill's copy identical to its family's source helper. Run python3 -m unittest discover -s tests -p 'test_*.py' before packaging.

Build each ZIP with python3 scripts/package_skill.py <skill-name>, then prepare the candidate catalogs with python3 scripts/build_update_catalog.py, scripts/build_image_update_catalog.py and scripts/build_more_update_catalog.py. The candidates are written to dist/updates.json, dist/image-updates.json and dist/more-updates.json. `build_more_update_catalog.py` refuses a ZIP that lacks the family helper. Do not expose a candidate as the public catalog before uploading the exact release assets.

The public catalogs are only written with --verify-published, which checks the remotely downloaded bytes first. `scripts/release.py` runs this step for you (see below). Existing published archives must never be replaced.

Keep the earlier catalog release records so local modifications can be distinguished from an official installed version. No post content or private profile belongs in this catalog. The first release with the helper still requires manual installation on older clients.

## Publish a release

Only on Kaba's explicit request. Bump the `metadata.version` of every changed skill, add a note per catalogue skill to `RELEASE_NOTES` in `scripts/build_update_catalog.py`, commit and push to `main`, then run:

```sh
python3 scripts/release.py 0.1.0-preview.20 --dry-run
python3 scripts/release.py 0.1.0-preview.20 --title "LinkedIn skills preview.20: ..." --notes-file ~/notes-preview.20.md
```

The command stops at the first error. It checks a clean `main` identical to `origin/main`, the tests, that the release does not exist, that at least one skill has this version and that each catalogue skill moving to it has its release note (French) and that every `more-updates.json` skill is either in this release or already in that catalog (its older ZIPs have no helper). It empties `dist/` and packages only the skills at this version (never an old ZIP), creates the GitHub prerelease with exactly these ZIPs, waits for the downloads, activates `updates.json`, `image-updates.json` and `more-updates.json` with `--verify-published`, checks the other ZIPs, rebuilds `public-skills.json`, moves the ZIP links of the READMEs and `docs/guide*.md` to the new tag, reruns the tests, commits and pushes. `--dry-run` stops after the checks and packaging. `--resume` continues after a failure that happened once the release existed. Keep the notes file outside the repository (the tree must be clean).

`public-skills.json` lists the published version of each skill (`python3 scripts/build_public_manifest.py --verify-published`). The application's public pages read it from GitHub, so a release needs no application pull request. Open one only when the text of a skill page changes or for a new skill.
