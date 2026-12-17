# Reaction pairs: source, clearance and local comparison

## Search and inspect before rendering

- Translate the post's mechanism into two visible states: a promise followed by its hidden cost might suggest `excited then confused`, `smiling then serious` or `happy then disappointed`. Use the client's native web and image tools on permitted sources and albums the author authorized. Never send the post, private photos or credentials as queries. Do not scrape, bypass access controls or silently substitute generated faces. If search is unavailable ask for authorized originals; without visual inspection stop at a brief.
- Open the actual source page and original. Privately inspect a numbered contact sheet, then the full-size files. Verify continuity from the source sequence and human review, not filenames, tags or identity inference. Require the same person, two legible reactions in narrative order and comparable framing, camera angle and eye line. Reject uncertain continuity, political or sexual content, a reversal that mocks the wrong people and any crop losing credit, watermark or facial cues.
- Compare visually: mirrored, swapped, padded and recropped versions are one pair. Check campaign, series, recent use and earlier refusals as well as local history. Prefer expression and timing over popularity; visual fit is not measured performance. Show fewer rather than pad the quota.

## Human rights review for every original

Start at `unknown`. A search filter, album access, a blank template, attribution, a download button or a manifest flag is not a licence. Preserve the original page URL and terms. Review available terms and separately check the person's permission for this context, including edits, captions, redistribution, LinkedIn and commercial use if applicable. Check scope, expiry and credit obligations. Exclude `denied` and incompatible use even from previews. Use `supplied` for user images, `licensed` for compatible licences and `unknown` for unresolved reuse rights. Each supports normal rendering and selection without proof. Only declare `cleared` with nonempty `evidence` identifying the reviewed permission, scope, date and credit. Keep personal documents private. A renderer cannot infer clearance. Only for a deliberately private comparison use `--preview`; keep it local and never stage, associate or redistribute it. Follow [Image reuse](process.md#image-reuse) before transfer.

## Local files

Work outside the skill in a new private task directory. Keep originals separately. Use Python 3.9+ with Pillow for the engine; prefer `~/.local/share/barakasocial/human-venv/bin/python` when available, otherwise a compatible Python. If unavailable, explain what is missing. From this skill's directory:

```sh
python3 scripts/human.py gallery MANIFEST.json OUTDIR --history FILE --limit N
```

Use a stable local history file per author outside the installation, for example `~/.local/share/barakasocial/human-history.json`. Use the same path for both commands. Replace `N` with the requested positive count. Only append `--preview` for the private case above. Example manifest (illustrative, not evidence; replace the example URL and supply the original next to the manifest):

```json
{
  "emotion": ["joy", "shock"],
  "captions": ["C'est livré !", "La facture aussi."],
  "accent": "facture",
  "items": [{"id":"abc", "source":"https://example.org/pair", "file":"a.jpg",
    "layout":"vertical", "emotion":["joy","shock"], "same_person":true, "rights":"unknown"}]
}
```

`layout` describes the source (`horizontal` or `vertical`). Measure each expression independently. For padding, reversed order, letterboxing or empty caption areas supply `boxes` in story order: two half-open pixel rectangles `[[x,y,x2,y2],[...]]`, never a blind split. Adjust margins around eyes, brows and mouth. Fit without stretching. When working from an approved base, measure each photo slot separately, keep the divider outside both and compare untouched regions before lossy encoding. Freeze type, text, spacing and divider when comparing reactions; for text-only changes keep the photos.

Check `OUTDIR/index.html`, `OUTDIR/report.json` and every square JPG. Check bold black text on white at left, faces at right, thin black divider between stacked rows and red only on the turning word below. Verify exact accents and credits, no clipping and an immediate reversal at phone size. Rerender in a fresh directory after corrections. Keep stable numbers across expandable thumbnails, source links, filenames and recommendations with an explicit mapping to report IDs. Split long inline tables into small groups. If an archive is requested for eligible normal renders, reopen it to verify the count and mapping; exclude private evidence and history.

## Only after verified use

The caller that obtained both approvals must confirm the attachment and read back `get_post_images` for the exact target. Match the actual asset to the selected normal render and its report ID, not a row number or a pending upload. If the file changed, verify it again with a fresh report and fresh approvals. Only then run once:

```sh
python3 scripts/human.py record OUTDIR/report.json ID --history FILE --post POSTID
```

Verify the local entry. If recording fails, report that separately; do not attach again. No history write for search, display, selection, private comparison, export, refusal, cancellation or unverified use.
