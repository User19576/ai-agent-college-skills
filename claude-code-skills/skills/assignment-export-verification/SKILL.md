---
name: assignment-export-verification
description: "Use when reviewing a coursework PDF/DOCX export for stale text, missing images, layout problems, or differences from its editable source."
license: MIT
compatibility: "Claude Code; document helpers are conditional, not bundled."
metadata:
  author: "User19576; adapted from Hermes Agent coursework skills"
  source-version: "0.1.0"
---

# Assignment Export Verification

Check that a report export reflects the learner's current source and meets the current brief. This procedure verifies an existing artifact; it does not author assessed text or imply that Moodle received it. Use `Skill` with `college-skills:academic-assignment-support` for permissions and `college-skills:assessment-evidence-audit` for a full requirement-to-image mapping.

## Claude Code resources and capabilities

Read [document methods](references/document-inspection.md) from `${CLAUDE_SKILL_DIR}`, not the coursework CWD. Use native `Read` for text/images/PDFs; `Glob`/`Grep` if exposed or bounded permitted shell searches through `Bash` or the available native shell otherwise. Track actual partial/page-range coverage. Read separate crops when image downscaling hides small fields. DOCX parsers, office renderers, PyMuPDF and intended exporters are conditional helpers, not bundled capabilities or permission to install them.

Use `Edit`/`Write` only for authorized working targets; never for Office binary edits. Missing/denied required reads or helpers remain explicit gaps; do not bypass permissions. Ask in chat or through exposed `AskUserQuestion` when exact target or edit authority is unclear. Loading related skills does not expand scope.

## When to Use

- Learner has a Markdown, DOCX, or other editable report and wants its PDF/DOCX export checked before submission.
- Learner reports a new export may contain old text, broken images, split figures, or wrong dimensions.
- Do not overwrite a submitted artifact or protected original. If the requested source or export is unclear, identify it before touching files.

## Procedure

1. **Identify authority and versions.** For a sync-only question, check local availability and changed content without automatically starting a full assessment audit. Accept explicit learner confirmation of the latest copies as version authority, not independently verified remote sync, export correctness, assessment compliance, or a submission receipt. Answer within that scope unless more checks are requested. For export verification, read workspace instructions, brief, the learner's current editable source, and the *exact* export with `Read` and the bundled conditional [document-inspection reference](references/document-inspection.md). Record expected filename and format, required image order/limits, and the latest learner-confirmed corrections. Distinguish a learner-reported submission from an independently checked file; keep historical exports separate.
2. **Compare content.** Check key changed passages in source against export text; an export can preserve an older draft. Classify each reported correction as source-fixed/export-stale, corrected in both, or unresolved; identify which exact source or export still contains a defect. A stale PDF does not reopen a source defect already fixed. For programmatic Markdown/PDF comparison, parse Markdown with raw HTML enabled, extract text through an HTML parser, decode entities, and normalise whitespace. Compare against PyMuPDF `page.get_text(sort=True)`. Inspect mismatches before declaring an export stale: code order, headers, footers, and extraction artefacts can differ. Document exclusions; never strip substantive text to force equality. Text equality proves neither image presence nor layout. Enumerate headings, figure labels, embedded images, and their order in the export. Resolve both Markdown `![...](...)` links and raw HTML `<img src="...">` paths relative to the source; a syntax change need not change the image inventory. Verify that images actually appear in the exported document. Count all images, including those between numbered groups; do not infer count from filenames or figure labels alone. For a reported fresh export, render and inspect the exact file rather than trusting its timestamp alone. When prior page renders are available, compare their pixel hashes at the same rendering settings and compare extracted text; changed metadata can accompany an identical layout.
3. **Check rendered layout.** Inspect the exported pages for missing/blank images, broken links, split figures/captions, orphaned headings, clipped screenshots, and image size limits specified in the brief. For PDF raster images, use PyMuPDF `page.get_image_info(xrefs=True)` and each placement's `bbox` to locate images and inspect displayed dimensions, then visually inspect affected pages. Reconcile repeated placements, masks, and vector content with the report: unique image objects and raster counts are not visible-figure counts. Map every expected figure to a placement or rendered content, including figures between numbered groups. Preserve aspect ratio when assessing or, only if explicitly authorized, changing dimensions. If the learner reports a viewer-only discrepancy after a successful check, inspect their attachment and independently rerender the affected page from the exact saved export. Compare the result with the original evidence before changing the document or reversing the export verdict. Source raster softness and unequal native image widths do not by themselves prove an export fault. If the discrepancy is absent from the independent render and source, describe a viewer/preview artefact as likely, not a diagnosed viewer bug. For DOCX inspect the saved package and embedded media, then request a real office-app open/render check when compatibility matters. A valid package alone does not prove Word renders it correctly.
4. **Handle failures within scope.** Report precise page/section and source/export discrepancy; an inspection request permits a findings report, not an edit. For an explicitly authorised repair, reread the current source immediately before repair and reuse any fixes already present. Edit only the user-designated working copy and preserve learner-authored prose. Back up the exact authorised source/export targets before changing them, without overwriting an existing backup. For a VS Code Markdown PDF pagination repair, inspect adjacent pages and confirm the installed stylesheet defines `.page { page-break-after: always; }` before using `<div class="page"></div>` immediately before the affected section. Add a break only when observed grouping of heading, introduction, code, and evidence improves; re-export through the intended route and inspect the exact resulting PDF for new splits or clipping. Complete the requested repair and deliver the repaired, verified artifact or report the specific blocker and checks still unverified. Regenerate through the actual export path when available. If using a direct Chromium export, identify that export route and verify the resulting PDF itself; this does not certify the VS Code extension's output.
5. **Verify again.** Reread and inspect the newly generated *exact* export after any fix. Recheck corrected text, figure/image count and order, page boundaries, and required filename/format. If the exporter or viewer cannot run, say which checks remain unverified. Do not claim an upload, submission, or grade without independent evidence.

## Pitfalls

- Correct source text does not prove the exported PDF contains it.
- An image link that resolves locally can still fail in the export; image presence must be checked in the output.
- PDF page count, DOCX package validity, and source hashes answer different questions; none alone proves visual correctness.
- Text extraction and image-placement APIs are inspection aids, not evidence that this workflow has run on a learner's documents. Exercise the method on the exact real documents before claiming it tested; state unavailable dependencies or exporter access as unverified checks rather than substituting a fabricated result.
- Editing a final submission to repair layout is not a default step. Ask before any change, and leave submitted artifacts intact.

## Verification

Record the exact source and export checked. List observed content/layout results and any remaining gaps; claim success only for the artifact and export path actually inspected.
