---
name: assignment-export-verification
description: Check a coursework export against its editable source.
---

# Assignment Export Verification (OpenClaw)

Verify an existing report export without authoring assessed prose or inferring submission. Check `academic-assignment-support` and `assessment-evidence-audit` if installed; otherwise read the current brief and project rules directly.

## Procedure

1. **Identify scope and versions.** For a sync-only question, check requested local availability/changed content without starting an assessment audit. Accept explicit learner confirmation as latest-copy authority, not independently verified remote sync, export correctness, compliance or receipt. For export verification, read the current instructions/brief and exact source/export. Use `ls`/`read` continuation for text inventory; `read` is not a binary document parser. Record filenames, required format, image order/limits and learner-confirmed corrections. Read the [conditional document-inspection reference](references/document-inspection.md) before document comparison/rendering; use only actually available permitted tools and report missing parser/renderer blockers, not automatic installs.
2. **Compare content.** Classify each correction as source-fixed/export-stale, corrected in both, or unresolved; name the exact artifact still defective. A stale PDF does not reopen a fixed source issue. Inspect extraction mismatches before declaring staleness; raw-HTML-aware Markdown parsing, decoded entities/whitespace and sorted PDF extraction are aids, not permission to strip substantive text or ignore code order. Resolve Markdown image links and raw HTML `<img src="...">` paths relative to the source. Reconcile every heading, figure and image, including unnumbered images; verify actual export presence. A filename/link, matching text or fresh timestamp alone does not prove image/layout correctness.
3. **Inspect exact pages.** Native `pdf` analysis is not complete visual verification: native providers reject page filters and fallback can leave text-rich screenshot pages unrendered. Track selected/omitted pages and partial results. Independently render relevant exact-export pages with approved available tools and inspect with `view_image`, creating separate legible crops if needed. Check missing/blank images, split figures/captions, orphan headings, clipping and physical size/aspect ratio. Reconcile repeated raster placements, masks and vector figures, not just unique image objects. DOCX package checks do not prove Word rendering; require a real available office-app render when visual compatibility matters or report it unverified.
4. **Handle discrepancies within permission.** Review-only requests authorize findings, not edits. First independently check any reported viewer discrepancy against the exact saved export and original evidence; absent reproduction means a likely preview artifact, not a diagnosed viewer bug. For an authorized repair, reread the latest named working target and preserve existing fixes; save unique verified backups of exact source/export targets before changes. Preserve assessed prose and submitted artifacts. Use text editing tools only for text, not binary DOCX. Follow the reference's actual-stylesheet and observed-benefit gates for pagination, then regenerate only through an authorized identified route. A Chromium result does not certify VS Code Markdown PDF. Missing intended exporter means a reported blocker, not fabricated success.
5. **Verify the exact output.** After any authorized repair/export, reopen the actual saved output and recheck corrected text, every figure/placement, page boundaries, dimensions and required filename/format. Check semantic renderer success and actual files, not exit code alone. Report checked pages/figures, route and all blocked/partial checks. An export check cannot prove Moodle upload, receipt, approval or grade.

## Pitfalls

- Correct source text does not establish export contents; PDF page count does not establish visual integrity.
- Correctly resolving links in a draft does not establish that images appear in the PDF/DOCX.
- Do not claim rendered-layout verification from a text-only parser.
- Source/API review and model decision evaluations are not evidence of actual OpenClaw/parser/exporter execution. A helper's `rendered:false` remains a blocker even at exit 0; never fabricate replacement output.
