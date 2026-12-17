---
name: assessment-evidence-audit
description: Audit visible report evidence against the current brief.
---

# Assessment Evidence Audit (OpenClaw)

Review the actual report against its brief; do not change assessed work or invent proof. Check `academic-assignment-support` if installed for authorship and AI-use boundaries, or read the current brief and workspace rules directly.

## Procedure

1. **Establish scope.** Use OpenClaw `ls` to find the brief, current draft, evidence folder, and deliverable; consume continuation before claiming a complete inventory. `read` handles text/images, not binary DOCX. Use `pdf` for PDF intake, checking selected-page/truncation limits and native-provider restrictions. Fallback may not render screenshots on text-rich pages; analysis alone is not a full visual check. For DOCX use an available approved parser/converter through `exec`, or report the blocker. Read project rules; treat learner-reported instructor exceptions as reported unless written instructions verify them. Do not install dependencies, change execution host to bypass a refusal, or assume tool availability grants permission.
2. **Inspect current evidence.** Inventory every image embedded in the report (including unnumbered images) separately from loose screenshots. Resolve Markdown links and raw HTML `<img src="...">` paths relative to the report. Use `view_image` on current screenshots and exact-export renders, including host app title and VM tab as well as guest output. For tiny fields, create a non-destructive crop/higher-resolution render through an approved available tool; `view_image` has no crop parameter. Do not infer appearance, order or physical size from filenames/pixels alone. Reconcile repeated placements, masks and vector figures with visible pages rather than equating unique raster objects with figure counts. If rendering or legible inspection is unavailable, mark the affected visual checks unverified.
3. **Map each requirement.** For each brief step record required proof, report section/page and image, visible result, and status (`shown`, `missing`, `conflicts`, `not checkable`). Check literal values, settings, targets, addresses, packet loss, evidence order, labels, and report image-size limits. Distinguish reachability (`ping`) from route hops, and configured values from actual execution. A technically working alternative does not prove a literal requirement. Credit equivalent visible diagnostic output, such as `ip a` showing an address, while separately assessing an explicitly graded exact invocation; label the command actually shown. For permissions/ownership/network shares, read and apply the [filesystem and share evidence reference](references/filesystem-and-share-evidence.md). Separate reported commands, command scope and screenshot-confirmed outcomes; do not expand agreed directory-only scope into recursive or mount-evidence demands.
4. **Report gaps.** Cite the current brief requirement and observed report section/page or screenshot. Say what learner evidence or correction would resolve each gap. Track planned evidence as pending, close resolved findings and identify stale notes; reconcile them only with edit permission. Do not fabricate screenshots, alter original evidence, write assessed prose or repeatedly flag an accepted exception without new evidence.
5. **Verify claims.** Reopen linked screenshots even if the filenames have not changed. Recount images and checked brief steps against the current report. State exactly which content and layout properties were observed and which are unverified; no file inventory proves upload, receipt, approval, or grade.

## Pitfalls

- PDF text extraction can miss values in embedded diagrams; inspect rendered images as needed.
- Pixel dimensions do not establish centimetre limits in the submitted document.
- A working ping can still show packet loss or a different target.
