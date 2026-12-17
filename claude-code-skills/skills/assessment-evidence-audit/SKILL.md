---
name: assessment-evidence-audit
description: "Use when a coursework evidence audit must compare screenshots, report figures, or practical results with an assignment brief."
license: MIT
compatibility: "Claude Code; document helpers are conditional, not bundled."
metadata:
  author: "User19576; adapted from Hermes Agent coursework skills"
  source-version: "0.1.0"
---

# Assessment Evidence Audit

Check whether the *actual report* supports each evidence requirement in its current brief. This is a review procedure, not permission to change the report or write assessed explanations. Use `Skill` with `college-skills:academic-assignment-support` for AI-use boundaries and learner authorship.

## Claude Code resources and limits

Read [filesystem/share interpretations](references/filesystem-and-share-evidence.md) from `${CLAUDE_SKILL_DIR}`, not the coursework CWD. If required material is denied or unavailable, stop and identify the gap rather than infer a favorable result or bypass permissions. Image downscaling and partial document reads require explicit coverage limits. Do not silently install parsers/renderers.

For detailed document-method guidance, `Skill` with `college-skills:assignment-export-verification` provides a bundled conditional reference; preserve the current review scope rather than automatically editing or regenerating exports. Writes require exact user authorization, current-target reads and preservation.

## When to Use

- Review screenshot or photograph evidence for an assessed practical, especially before export or submission.
- Do not use loose screenshots to certify a report's image order, headings, or displayed size. Ask for the report when those properties matter.

## Procedure

1. **Establish scope.** Read workspace instructions, current brief, any prep instructions, and learner-reported instructor exceptions with `Read`; use exposed `Glob`/`Grep` or bounded permitted shell searches through `Bash` or the available native shell to locate the current draft, evidence folder, and final deliverable. Treat the brief as default authority. Label an exception as learner-reported unless verified in written instructions. Identify required steps, values, formats, order, headings, and image-size limits. Never copy assignment-specific values into this skill.
2. **Inventory actual evidence.** Enumerate every image in the current report, including images between numbered sections, plus source files in the evidence folder. For PDF, use native `Read` with explicit ranges/coverage when required. For DOCX, discover an available permitted parser and office renderer; package inspection does not prove rendered compatibility. No PDF/DOCX helper skill is assumed installed; for Markdown, resolve every image link relative to the document and inspect its eventual export when layout matters. Use `Read` on relevant images; create separate high-resolution crops through an available permitted helper and read them for small fields. Never change original screenshots. Reopen linked images even if filenames match a past review: they can be replaced in place. Keep loose images distinct from embedded images.
3. **Map requirements to observations.** Make one row per brief step: required proof; report heading/image and page or section; visible result; status (`shown`, `missing`, `conflicts`, or `not checkable`). Check host application/VM identity as well as guest output, exact displayed settings, targets, addresses, packet-loss results, sequence, captions, and physical image dimensions when required. Distinguish a creation summary from current settings, reachability from route hops, and configured values from successful execution. A technically working alternative does not prove compliance with a literal brief value. Separate learner-reported execution, command scope, and screenshot-confirmed results; a listed command alone does not prove outcomes for every object. For Unix permissions and network shares, read the [filesystem and share evidence reference](references/filesystem-and-share-evidence.md) for object types, recursive scope, and mount evidence. Apply its interpretations to the actual evidence before reporting coursework findings; do not expand agreed directory-only scope into recursive evidence demands.
4. **Report actionable gaps.** Cite the brief requirement and the observed report section/page or screenshot. Say what correction or new learner evidence would resolve each gap; do not manufacture screenshots, alter original evidence, or write submission-ready prose. Do not reopen issues the learner already accepted unless new evidence or instructions change the assessment.
5. **Verify scope of claims.** Recheck each cited image and count against the current report. State explicitly which requirements were checked, which could not be checked, and whether an export was inspected. Do not claim submission, a receipt, grading, or instructor approval from local files.

## Pitfalls

- Text extraction from a brief can omit values shown only in embedded diagrams; inspect those images before finalizing the checklist.
- A filename, an old checklist, or a screenshot folder does not prove what the current report embeds.
- A working ping can still show lost packets or a different destination. A ping is not a route trace.
- Screenshot dimensions in pixels do not establish centimetre limits in a report; inspect displayed dimensions in the final document.

## Verification

Every applicable brief evidence item has a report location and observed status. Every factual finding is traceable to current evidence; uninspected format or layout checks remain explicitly unverified.
