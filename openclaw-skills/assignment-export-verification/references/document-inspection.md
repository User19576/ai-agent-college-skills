# Conditional document inspection (OpenClaw)

Use for exact source/export inspection, not sync-only questions. These methods require available, permitted tools on the actual execution host. They are inspection aids, not proof of a completed run, a new dependency requirement or permission to edit assessed work.

## Establish capabilities and safe outputs

1. Read current brief/instructions and identify the exact source, export, authorized target and intended exporter. Record which pages, figures and corrections need checking. Use `ls`/`read` continuation as returned; `read` does not parse binary DOCX/PDF.
2. Discover visible tool schemas, model image support, execution host, allowed roots and shell before using `exec`. A converter installed on the chat client may not exist on the sandbox/node. Windows may use Windows PowerShell rather than PowerShell 7/Bash. Do not change hosts/policy to evade a refusal.
3. Use already available approved tools. Check imports/binary availability without installing packages or downloading an unreviewed helper. No automatic cloud OCR, package fetching or new service transmission. If unavailable, report the exact blocked checks. Respect protected originals and use a unique approved scratch/output location for extracts/renders, not the submitted artifact.
4. `skills_read` takes `name` only; resolve support files from the returned skill location/base directory and its host/resource guidance. Do not hard-code another runtime's home or use a source-checkout path as installed provenance.

## PDF analysis and coverage

Source baseline: OpenClaw [`1b27dd68d0574b47098b6a1b670836795c8749e5`](https://github.com/openclaw/openclaw/commit/1b27dd68d0574b47098b6a1b670836795c8749e5), not a tested release. Check the actual runtime's contract.

- Native Anthropic/Google mode sends PDF bytes and rejects `pages`/`password`; it does not return independent page-render artifacts. The fallback page cap is not native page slicing. See [native/fallback implementation](https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/agents/tools/pdf-tool.ts#L433-L553).
- Extraction fallback can be partial. At the inspected revision, defaults include 20 selected pages, a 200-character low-text threshold and a 4,000,000-pixel aggregate image budget. The [PDF extractor](https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/extensions/document-extract/document-extractor.runtime.ts#L94-L181) renders only low-text pages, initially at 96 DPI or reduced to fit the budget. Text-rich pages containing screenshots/diagrams can remain visually unseen; failures/text-only model routing can drop images. Read actual coverage/truncation metadata and warnings.
- `document-extract` is internal PDF infrastructure, not a callable general DOCX converter/exporter. A useful `pdf` answer does not certify every page, diagram or layout. Independently render relevant exact saved pages with an available approved rasterizer and inspect using `view_image`; generate separate higher-resolution crops when small fields are unreadable. Do not invent a `view_image` crop argument.

## Content comparison and image inventory

- For programmatic Markdown/PDF comparison, use an available Markdown parser with raw HTML enabled, extract text through an HTML parser, decode entities and normalize whitespace. If available, compare PDF text from PyMuPDF `page.get_text(sort=True)`. Record parser/version and exclusions. Inspect mismatches in code sequence, tables, headers/footers and extraction order before calling an export stale. Never remove substantive text to force equality; equal text does not prove image presence or layout.
- Resolve both Markdown image links and raw HTML `<img src="...">` paths relative to the source document, including spaces/escapes according to their syntax. Preserve literal filenames/identifiers; do not blindly normalize or repeatedly decode paths. Respect allowed roots and do not fetch an external asset without permission. Switching image syntax alone need not change the inventory. A broken source link does not prove an older PDF lacks that image.
- Record every expected figure, label/order and source asset, including unnumbered images between groups. Verify each in the exact export rather than inferring from filenames or numbered groups.
- If PyMuPDF is available, `page.get_image_info(xrefs=True)` exposes raster placements and `bbox` dimensions. Reconcile each placement with rendered pages; repeated placements are not one visible figure, and masks/inline images/vector content need separate interpretation. Unique objects/raster counts are not figure counts. Measure physical displayed sizes from document coordinates with an actual calculation, considering page rotation/transforms; screenshot pixel sizes alone do not establish centimetres. Preserve aspect ratio for any authorized dimension change.
- A fresh timestamp/metadata change is not a fresh layout. When prior renders exist, compare extracted text and pixel hashes at identical rendering settings. Inspect the exact current file and identify the route used.

## DOCX parsing, preservation and rendering

- Use an approved available parser (for example python-docx) and namespace-aware OOXML inspection for required text, tables, headers/footers, media, relationships and physical dimensions. Plain paragraph text can omit OMML equations, drawing groups, text boxes and tracked content. Inspect those and actual renders before calling a section empty or inventing replacement content.
- Never send binary DOCX to text `edit`/`apply_patch`. For a bounded authorized edit, reread the latest exact target, save a unique verified backup and preserve unrelated ZIP members/content/formatting where the method allows. Compare intended text/structure and media/formatting against that immediate backup, not an older draft. Unsupported objects are a blocker, not permission to rebuild the report.
- A package health check of ZIP/parts/relationships/media is not full OPC/XSD validation and not a Word rendering check. python-docx does not render pages. Real paginated checking needs an available permitted Word/LibreOffice route, relevant fonts, followed by exact-output PDF/page inspection. Identify that route; another office renderer does not prove Word fidelity. If unavailable, leave visual/compatibility checks unverified.
- A renderer/helper can exit 0 while reporting no render. Check semantic output such as `rendered:true`, expected files/page count and actual readable pages. `rendered:false`, missing output or unreadable pages must not pass. No helper scripts are bundled or assumed installed by this reference.

## Viewer discrepancies and authorized pagination repair

- If a viewer screenshot differs from a previously checked export, inspect the attachment and independently rerender the affected page from the exact saved PDF; compare with original evidence before changing the document or reversing the verdict. Native raster softness/unequal image widths alone do not prove clipping/corruption. If the independent render/source do not reproduce the issue, a viewer/preview artifact is likely, not a diagnosed viewer bug.
- Review-only permission produces findings, not repairs. For an authorized repair, inspect adjacent pages and the intended export route. For VS Code Markdown PDF, confirm the installed stylesheet actually defines `.page { page-break-after: always; }` before using `<div class="page"></div>` before the affected section. Re-export through that route and retain a break only when observed heading/introduction/code/evidence grouping improves without new splits or clipping.
- For figure cleanup, use existing labels with nonbreaking figure grouping that the actual exporter honors; fit the whole block on a page. Authorized equal-width `<img>` sizing should not force a distorting height. Check raw HTML asset resolution and actual output dimensions; do not assume inline styles survive exporter sanitization.
- A separately authorized direct Chromium export must be named and checked as Chromium output; it cannot certify an editor extension's output. If the intended exporter is unavailable, report that limit rather than silently substitute a route.

## Completion record

State exact source/export and renderer route, correction states, inspected pages/figures, physical-size checks and unresolved limits. Recheck the exact output after any authorized repair. Keep document review, filesystem/share execution, OpenClaw integration and submission receipts distinct. Source/API inspection, decision scenarios and a valid package do not prove actual document/runtime success.
