# Document inspection in Claude Code

Conditional methods for the exact document under review. These are inspection instructions, not proof that a document workflow has run. No parser, office application, generic PDF/DOCX skill or exporter is bundled. Discover tools/dependencies already available, respect permissions, and ask before any install, external service, edit or regeneration. Use synthetic/scratch copies for intermediate inspection artifacts and preserve originals.

## Native reads and coverage

- Use `Read` for text, images and PDFs. Honor returned truncation/partial-read notices; record what was actually inspected, not just the requested range. For a brief, inspect embedded diagrams/screenshots as well as extracted text.
- Rolling [Read documentation](https://code.claude.com/docs/en/tools-reference#read-tool-behavior), checked during adaptation, describes PDFs longer than 10 pages read with `pages` ranges of at most 20 pages per call. Range rendering needs `pdftoppm`; an absent helper is a blocker for that method, not permission to install it. Verify the actual exposed tool schema and errors; these limits are documentation evidence, not a local PDF execution result.
- Establish page count with an available reliable reader, maintain a page-range coverage ledger, and inspect every relevant page. A successful short range cannot establish whole-document coverage. On a missing renderer, use another already available permitted method only if it answers the same question; otherwise report uninspected pages/layout explicitly. Never evade a denied read through another tool.
- `Read` can downscale/recompress large images. For small text, use an available permitted image utility through `Bash` or the available native shell to create a separate crop from the original-resolution image, then `Read` that crop. Name the source/region; retain the unaltered original. No invented crop argument or external image service.
- For DOCX, ODT or other Office binaries, `Read` is not a full parser or renderer. Tool refusal or a visible file path does not mean the document contents were inspected.

## Exact artifact and content comparison

Identify exact editable source, export and learner-confirmed corrections. Hash/version information helps identify bytes; neither timestamp nor changed metadata establishes a fresh render. Compare corrected passages before changing any source. Classify source-fixed/export-stale, corrected in both, or unresolved.

For permitted programmatic Markdown/PDF comparison, use an actually available Markdown parser with raw HTML enabled, then an HTML parser to decode entities/extract text and normalize whitespace. Resolve both Markdown image links and raw HTML `<img src="...">` paths relative to source. Do not compare only regex-stripped Markdown. If suitable parsers are absent, do a bounded manual check or report the gap rather than silently installing them.

When PyMuPDF is available, `page.get_text(sort=True)` is an inspection aid. Headers, footers, code-order and extraction artifacts can cause legitimate differences; inspect them and document exclusions. Never remove substantive text to force equality. Equality alone proves neither image presence nor visual layout. A file hash or page count alone answers neither question.

## PDF figures, placement and physical dimensions

If PyMuPDF is already available, its page/image APIs can help locate placements and render pages. For example, through a permitted shell interpreter, after identifying the exact input and output scope:

```python
import fitz
with fitz.open(exact_pdf_path) as document:
    page = document[page_index]
    for placement in page.get_image_info(xrefs=True):
        x0, y0, x1, y1 = placement['bbox']
        width_cm = (x1 - x0) * 2.54 / 72
        height_cm = (y1 - y0) * 2.54 / 72
        print(placement.get('xref'), placement['bbox'], width_cm, height_cm)
```

This describes raster placements, not a complete visible-figure count. Reconcile repeated placements, masks, vectors and clipping against the actual rendered page. Map every expected figure, including images between numbered groups, to a placement or rendered content. Pixel dimensions of a source screenshot do not establish displayed centimetres. For rotated/transformed/complex content, inspect the actual bounding/visible region rather than infer an unqualified size from one object record.

Render the exact saved PDF with an available renderer and inspect affected pages using `Read`. Check every expected image for blank/missing output, order, captions, clipping, page boundaries and proportional displayed dimensions. Retain the renderer/settings and exact artifact identity. Do not use raster object count as the number of screenshots visible to the reader.

If comparing old/new page renders, use identical rendering settings and pixel hashes alongside text. A visually unchanged document can have different metadata. A viewer-only complaint calls for reading the learner attachment, independently rerendering that exact export and comparing original evidence before editing. Source softness is not itself an export bug; describe an unconfirmed viewer artifact as likely, not diagnosed.

## DOCX package, rich content and office rendering

Inspect the exact saved DOCX read-only using a parser/package utility already available. Distinguish:

1. ZIP readability and member integrity.
2. XML/package relationships and actual embedded-media targets.
3. Extracted paragraph/table/rich-content coverage.
4. Displayed image dimensions/relationships in the document.
5. Actual office-app open/render behavior.
6. Intended submission/export route and its own output.

A ZIP or relationship check is not full OOXML schema validation, and package validity is not a Word render. Paragraph-only extraction can omit tables, text boxes, headers/footers, drawings, floating shapes, equations, comments and other objects. Inventory the applicable parts and relationships; reconcile their visible content with a real renderer when compatibility/layout matters. Do not claim unsupported content was inspected.

Before an explicitly authorized DOCX change, preserve the exact working target and test whether the chosen editor/parser round-trip retains relevant objects. python-docx is useful for supported content, but not a renderer or a lossless editor for every document. Keep the original unchanged if safe preservation cannot be established. Check saved replacement media against the intended source asset and inspect the resulting document again. Do not invent a bundled package-validator command. If an actual Office-compatible renderer is unavailable, state that opening/rendering remains unverified and request the learner's real office-app check.

For ODT, use a compatible office editor for in-document changes; when unavailable, keep ODT untouched and only create a separately requested, clearly labeled non-submittable support artifact.

## Intended exporters and repair boundaries

An inspection request permits findings, not source edits or regeneration. For authorized repair, reread and back up the exact target, reuse fixes already present, preserve learner prose and apply only scoped changes. Never overwrite submitted artifacts or protected backups.

For VS Code Markdown PDF pagination, inspect adjacent pages and the installed stylesheet before using exporter-specific page-break markup. Verify `.page { page-break-after: always; }` actually exists before relying on `<div class="page"></div>`. The extension's sanitization can remove inline style blocks; use verified supported attributes/settings, not an assumed stylesheet. Preserve image aspect ratio, existing labels and evidence order. Add a break only when observed grouping improves.

Re-export through the intended route when authorized and available; inspect that exact new artifact for text, images, physical dimensions and new splits/clipping. A direct Chromium export is a different export path and does not certify the VS Code extension. If the intended exporter cannot run, report that route unverified even if another renderer produced a plausible PDF.

## Completion record

Name exact source/export, methods and coverage, observed text/image/layout results, protected targets, and unavailable helpers/viewers/exporters. Distinguish documentation-derived method, executed parser/render operation and successful learner-document check. Do not claim installation, upload, grading or submission from local output.
