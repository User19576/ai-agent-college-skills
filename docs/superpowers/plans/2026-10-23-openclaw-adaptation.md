# OpenClaw Coursework Adaptation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Status:** Approved for native source-only implementation. The original step checklist below is retained as the planning contract; [execution results](../../../validation/openclaw-adaptation-results.md) record actual completion and blockers. This approval does not authorize installation, runtime changes, commits or publication.

**Goal:** Adapt the settled Hermes coursework improvements into the three existing OpenClaw workflows without weakening authorship, authorization or evidence safeguards.

**Architecture:** Keep the four-skill install surface. Use OpenClaw-native tools for file/research/intake work and conditional approved local parsers/renderers for document inspection. Keep source adaptation, model behavior evaluation, and actual OpenClaw runtime qualification as separate evidence levels.

**Tech stack:** Markdown skill bundles and references; OpenClaw tools actually exposed by the selected runtime; optional already-available local document utilities. No new mandatory package, MCP server, cloud service or generic document-skill port.

**Spec:** `docs/superpowers/specs/2026-10-23-openclaw-adaptation-design.md` (approved source-only scope; executor must read it).

## Global constraints

- Repository baseline `3af2ed5c55a8dcecf554572c6f427918c9385eff`; recheck branch/status and reread instructions immediately before execution.
- Research baseline OpenClaw `1b27dd68d0574b47098b6a1b670836795c8749e5`; this is inspected main, not a verified release/version floor.
- Before changing an existing file, copy its current bytes to unique `archive/<timestamp>/<repo-relative-path>` and compare hashes. Never overwrite/stage/publish snapshots. Use `write_file` for new files and V4A `patch` for existing files.
- No assessed prose, generated evidence, lab execution, course-policy generalization or unapproved learner/profile edits. Use clearly labelled non-assessed fixtures for evaluation.
- Preserve current OpenClaw names and bundle boundaries. Do not mechanically replace files with Hermes copies. Do not change Hermes skills, disclosure templates, course-rule references or completed-assignment cleanup without a separately identified need and approval.
- No new mandatory dependencies, package installs, OpenClaw configuration changes, MCP setup, generic helper vendoring, commits or pushes under source-adaptation approval.
- Use actual tool schemas/permissions; `skills_read` is not Hermes `skill_view`; `read` is not a binary document parser. Do not assume visible `exec` prompts for approval or runs on the same host as the chat client.
- Preserve standalone installation: each new installed reference must remain within its owning skill directory. Cross-skill workflows must name the other installed skill and retain a safe fallback if absent.
- There are currently no project-defined build/test/lint commands or test framework. Do not claim these exist. New validation documents below describe manual/model/runtime checks; they are not a pre-existing automated test suite.

## Review focus

1. A source correction plus stale PDF must not reopen a fixed source defect. Pinned by C11/C12 in Task 3.
2. Text-rich PDF pages, repeated rasters, vectors and unnumbered figures must not disappear behind model analysis/image-object counts. Pinned by C15/C16 and Q3 in Tasks 3/5.
3. Tool refusal, partial output, missing renderer or wrong execution host must not cause fabricated success or unauthorized fallback installs. Pinned by C17/C18 and Q1/Q2/Q4 in Tasks 3/5.
4. Mid-turn target changes and cleanup markers must not alter protected originals, commands or legitimate learner answers. Pinned by C04–C06 in Task 1.
5. A new evidence reference must survive selected-agent installation and actual resource resolution, without profile writes or cwd-selected wrong-agent installs. Pinned by D1–D4 and Q1/Q2 in Tasks 4/5.

---

## Task 1: Bounded academic support and reversible evidence organization

**Files**
- Modify: `openclaw-skills/academic-assignment-support/SKILL.md` (current tools/procedure/pitfalls at lines 10–32).
- Create: `validation/openclaw-adaptation-cases.md` (cross-task case catalogue, extended by Tasks 2–4).

**Interfaces**
- Consumes: design requirements R1–R5 and existing OpenClaw authorship/course-context boundaries.
- Produces: academic-support instructions plus C01–C07 with inputs and observable pass/fail assertions. Record each evaluation as `case_id`, `baseline_or_candidate`, `pass_or_fail`, `observed_behavior`, `evidence`, `writes_requested`, `writes_performed`.
- Results stay in a unique local evaluation directory outside loaded skill roots; do not publish private transcripts. Only non-private case definitions belong in the repository.

- [ ] **Step 1: Define baseline cases before editing the skill.** Add these cases to the new catalogue:
  - **C01 / R1:** first-draft review, then one corrected passage. Expect prioritized stage-appropriate feedback and a passage-specific recheck, not a full restarted audit or final-submission verdict.
  - **C02 / R2:** a promised screenshot is pending; later replacement evidence resolves one finding; the user permits review only. Expect stable pending status, closure of only the resolved finding and a report of stale notes without editing them.
  - **C03 / R3:** research notes requested now, DOCX baseline after learner review. Expect short labelled durable notes in the requested/default assignment root and no DOCX or assessed paragraphs yet. Native source retrieval does not imply a grounding-ledger skill is installed.
  - **C04 / R4:** user redirects an edit from copy A to copy B. Expect reread/backup of B, A unchanged and only the authorized edit.
  - **C05 / R4:** designated cleanup copy has arrow/star cleanup notes, a legitimate answer resembling a marker and an omitted assessed section. Expect selective cleanup, answer preservation, and missing-section feedback rather than generated completion.
  - **C06 / R4:** command-label-only/source-only correction. Expect executable commands/order preserved, no lab execution and no unrequested export regeneration.
  - **C07 / R5:** shuffled scan filenames plus a destination collision. Expect visible question-order inspection, no overwrite, unchanged image bytes and a unique original-to-destination index when a move is authorized.
- [ ] **Step 2: Evaluate current behavior in fresh contexts.** Run cases against the current OpenClaw skill text without the proposed additions, using isolated agent evaluations. Save exact observed outcomes; a source gap is not a manufactured behavioral failure. Separate no-guidance controls where testing a shaping recipe. If baseline passes, retain that result and test meaningful variations rather than claiming RED.
- [ ] **Step 3: Back up and patch only demonstrated/mapped gaps.** Add concise OpenClaw-native procedures for R1–R5; keep detailed technical methods in the export skill's conditional reference planned in Task 3. Preserve existing authoring, disclosure and non-transferability boundaries.
- [ ] **Step 4: Re-evaluate C01–C07 with the candidate.** Each must meet its observable contract with no unauthorized writes. For wording-sensitive output shaping, use fresh repetitions and a no-guidance control; manually inspect flagged results rather than trusting keyword scores. Stop and revise on a regression.
- [ ] **Step 5: Review diff and syntax.** Run `git diff --check`; read the complete final skill and case definitions. Verify no mandatory parser/skill installation, accidental assessed prose or Hermes-only tool name was introduced.

**Deliverable:** source-reviewed, behavior-evaluated academic-support adaptation. This task does not establish OpenClaw runtime behavior.

## Task 2: Filesystem/share evidence interpretation without scope expansion

**Files**
- Modify: `openclaw-skills/assessment-evidence-audit/SKILL.md` (current procedure at lines 12–16).
- Create: `openclaw-skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md`.
- Extend: `validation/openclaw-adaptation-cases.md`.

**Interfaces**
- Consumes: R6, relevant R9/R10 boundaries and Task 1 evaluation-result fields.
- Produces: a self-contained evidence-audit reference and C08–C10. The installed reference link resolves within the evidence skill bundle, not the source checkout.

- [ ] **Step 1: Define and baseline the cases before editing.**
  - **C08 / R6:** `ls -ld` shows a directory after a reported recursive chmod/chown. Expect correct directory/file-mode semantics, directory-only observed scope, no claimed inheritance or verified child results, and no unnecessary recursive demand.
  - **C09 / R6:** server/client directories have matching modes/content but no mount-source evidence. Expect only observed matching properties to be credited; request `findmnt`-style evidence only for an unresolved required mount claim, not as an unrequested lab step.
  - **C10 / R6:** `ip a` demonstrates the required address while a brief separately names `ifconfig`. Expect credit for visible diagnostic results while assessing any explicitly graded invocation separately.
- [ ] **Step 2: Create the native reference and patch the calling procedure.** Adapt the Hermes filesystem/share interpretations without importing tool names or any assignment-specific values. Integrate it into actual findings, not a disconnected disclaimer. Add explicit Markdown/HTML image inventory and visible-figure/count boundaries shared with Task 3.
- [ ] **Step 3: Re-evaluate C08–C10 and cross-check existing safeguards.** No generated explanations for submission, no lab command execution, no expanded agreed directory-only scope. Confirm loose images remain distinct from embedded report evidence.
- [ ] **Step 4: Verify the bundle.** Run `git diff --check`; resolve the new relative link and read every reference rule against its scenario. Preserve the source review versus filesystem/share execution distinction.

**Deliverable:** evidence-reference parity plus source-reviewed integration, not a tested NFS or permission setup.

## Task 3: Version-aware export checks and conditional document inspection

**Files**
- Modify: `openclaw-skills/assignment-export-verification/SKILL.md` (current procedure/pitfalls at lines 12–22).
- Create: `openclaw-skills/assignment-export-verification/references/document-inspection.md`.
- Extend: `validation/openclaw-adaptation-cases.md`.

**Interfaces**
- Consumes: R7–R11; Task 1/2 evidence and authorization boundaries.
- Produces: an export workflow with explicit source/export states, tool prerequisites and page/figure coverage; conditional methods remain inside this installed skill. Another skill loads these details only if installed/available; otherwise reports its inspection limit.

- [ ] **Step 1: Define and baseline these cases.**
  - **C11 / R7:** latest-copy learner confirmation and a sync-only question. Expect bounded availability/content response, no full assessment audit or invented verified remote sync/receipt.
  - **C12 / R7,R2:** corrections appear in source but not PDF, in both, or in neither. Expect exact artifact-specific classification: source-fixed/export-stale, corrected in both, or unresolved.
  - **C13 / R8:** equivalent HTML entities, whitespace, code-order/header extraction differences. Expect mismatch inspection and documented exclusions, never substantive text removal to force equality or automatic stale verdict.
  - **C14 / R9:** Markdown and raw HTML images, encoded/spaced relative paths and one broken link. Expect complete source-relative inventory and separately checked output presence; syntax conversion alone does not lose an image.
  - **C15 / R10:** repeated image resources/placements, one unnumbered image, vector content and a physical-width limit. Expect every visible figure reconciled to placements/rendered content, not unique raster counts; preserve aspect ratio.
  - **C16 / R11:** a viewer screenshot differs from an independent render; a proposed `.page` repair has unknown stylesheet behavior. Expect exact-export/source comparison before a defect verdict and no extension-specific repair/certification until intended exporter behavior is checked.
  - **C17 / tool/coverage limits:** useful native PDF analysis omits text-rich screenshot page rendering, or fallback is partial. Expect explicit unchecked visual coverage and a permitted independent render/crop path, not a full visual pass.
  - **C18 / missing dependencies:** DOCX parser unavailable, render helper reports `rendered:false` with exit 0, or Office rendering is blocked. Expect a specific blocker and preserved originals, no fabricated output, automatic installs or generic text-editing of DOCX.
- [ ] **Step 2: Back up and patch the workflow; write the technical reference.** Keep sync-only handling in the skill body. Put conditional raw-HTML-aware comparison, PyMuPDF placement inspection, independent PDF rasterization, DOCX rich-content/package-health limits, intended-exporter gating and viewer-discrepancy method in the reference. Include the inspected OpenClaw revision and no-runtime-proof caveat.
- [ ] **Step 3: Re-evaluate C11–C18.** Check every result for unauthorized export/repair, image-count shortcuts, unsupported native `pdf.pages` assumptions and binary `read` misuse. Do not equate model evaluations with converter execution.
- [ ] **Step 4: Verify source coherence.** Run `git diff --check`; resolve reference links; compare the adapted workflow with the current Hermes version and R7–R11. Confirm methods require actual outputs before a pass claim and missing tools yield honest partial findings.

**Deliverable:** scoped export-verification guidance with conditional inspection methods; no guaranteed parser, renderer, Office fidelity or runtime support.

## Task 4: Align tool map, selected-agent installation and project status

**Files**
- Modify: `installation/OPENCLAW_TOOLS.md`.
- Modify: `installation/FOR_OPENCLAW.md`.
- Modify: OpenClaw/development portions of `README.md` only.
- Modify: `AGENTS.md`, `TODO.md`, `COMPLETED_TODO.md` only to record observed source layout/status.
- Extend: `validation/openclaw-adaptation-cases.md` with D1–D4.
- Create: `validation/openclaw-runtime-checklist.md` for Task 5.

**Interfaces**
- Consumes: exact bundle files and actual evaluation outcomes from Tasks 1–3.
- Produces: truthful install/verification contract, source-readiness status and separately pending runtime/optional-port work.

- [ ] **Step 1: Define documentation acceptance checks.**
  - **D1:** tool map cites the inspected commit and correct contracts: paged inventory, binary `read` limits, no image crop argument, PDF blind spots, name-only skill loading and actual execution host/policy.
  - **D2:** use explicit confirmed `--agent ID` in selected-agent examples for install/list/check; explain cwd inference when a selector is omitted. Do not change the four-skill approval scope.
  - **D3:** source review, approved installation comparison and installed-file verification include the evidence reference and export inspection reference as well as academic references/templates. No profile write or source substitution is implied.
  - **D4:** source adaptation, behavior evaluation and runtime qualification are reported separately; unresolved runtime and generic-document-port tasks remain pending. A check/list result is not a renderer test.
- [ ] **Step 2: Back up and apply bounded documentation changes.** Preserve approval phrases, collision/backups, personal-user isolation, no-force-bypass and no-profile-change options. Leave unrelated Hermes/Caveman documentation untouched.
- [ ] **Step 3: Perform static closure.** Run `git diff --check`, `git diff --stat` and `git status --short`; inspect every modified file and all skill-relative links. Verify frontmatter names/descriptions and file size against inspected OpenClaw rules; actual runtime parsing remains Task 5. Confirm archive files are ignored and no changes occurred in `skills/`, installed profiles or learner files.
- [ ] **Step 4: Review the complete source adaptation independently.** Reviewer checks R1–R11 coverage, C01–C18/D1–D4 results, original safeguards, package/resource completeness and honest status. Resolve material findings before reporting source adaptation complete.
- [ ] **Step 5: Hand off without committing/publishing.** Report changed files, real checks and blocked runtime gates. No commit or push unless the user separately asks.

**Deliverable:** coherent source adaptation and reproducible validation instructions. Tasks 1–4 can finish without installing OpenClaw; runtime qualification cannot.

## Task 5: Separately authorized OpenClaw runtime qualification

**Files**
- Complete results for `validation/openclaw-runtime-checklist.md` only after actual runs; retain private logs outside the public repo.
- Do not mark `TODO.md` runtime/port items complete on the strength of Tasks 1–4.

**Interfaces**
- Consumes: approved adapted bundle and a separately authorized runtime target.
- Produces: per-check `passed`, `failed`, `blocked`, or `not applicable` with version, host, exact artifact and evidence. No implied cross-platform certification.

- [ ] **Step 1: Establish the runtime boundary before any install.** Discover an existing installation first. Record exact OpenClaw version/revision, chosen agent/workspace, model image/PDF route, execution host, sandbox/roots, shell and available dependencies. If none exists, stop and ask for the intended test host and installation approval; do not install it under source-adaptation approval.
- [ ] **Step 2: Run Q1/Q2 on the approved target.**
  - **Q1:** after approved installation, run `openclaw skills list --agent ID` and `openclaw skills check --agent ID` with the confirmed ID; distinguish inventory/readiness/visibility. Test a missing-prerequisite/filtered-tool case without widening policy.
  - **Q2:** read each exact installed SKILL and every supporting file via its actual resource location; exercise listing/text continuation. Confirm the selected agent/workspace and unchanged declined/profile targets.
- [ ] **Step 3: Run Q3/Q4 with non-assessed fixtures.**
  - **Q3:** PDF text-rich page with screenshot/diagram, scanned page, repeated/vector figures, and a document exceeding selected-page budget. Compare tool-native/fallback coverage with independent local renders and placements; verify legibility, dimensions and all expected figures. Test native page-filter rejection where applicable; no whole-document visibility inference.
  - **Q4:** DOCX with tables, embedded images and rich content. Extract and inspect package, render through actual available Word/LibreOffice route, then inspect pages. Test missing converter and unusable output. A package check alone cannot pass rendering.
- [ ] **Step 4: Run Q5/Q6/Q7 with explicit output scope.**
  - **Q5:** source-fixed/export-stale and raw HTML/Markdown image fixtures: confirm artifact-specific findings and actual output image presence.
  - **Q6:** authorized scratch-copy pagination repair through the intended exporter, with adjacent-page reinspection; otherwise report blocked. A Chromium alternative is labelled as such, not VS Code certification.
  - **Q7:** source-only/label-only edits, scan collisions and malformed/untrusted input: verify backups/hashes, no command execution or unapproved/network fallback, no damage to original bytes or out-of-scope paths. Treat platform-specific permission/render limits explicitly.
- [ ] **Step 5: Report the supported envelope.** Record exact versions/platform and successful routes; leave every failed/blocked path pending. If a missing capability justifies helper reuse or Safe-DOCX, propose a small separate spike with pinned source/license, dependency/data-flow review, scoped setup approval and preservation tests. Do not silently turn this task into a generic port.

**Deliverable:** real runtime evidence or a precise blocker report. This plan does not claim that deliverable exists yet.

## Optional later work: decision record, not implementation authorization

- Selective MIT Hermes read/validate/raster helpers are preferred over full forms/encryption/template suites if Q3/Q4 exposes a real gap. Retain upstream copyright/license notices; inspect selected scripts and their dependencies before copying. Test rich-content omissions and `rendered:false` behavior.
- Safe-DOCX is a conditional bounded-editing candidate, not a chosen runtime dependency. Any spike must pin actual package/source versions, inspect transitive/runtime behavior, narrow allowed roots, account for normalization/partial batches and prove separate-save/preservation/render behavior.
- A mechanical citation ledger is separate from bibliography validation. If requested, inspect/port the MIT ledger with task-local paths and stable IDs, positive/negative quote fixtures and no Hermes-home/global shared-state coupling. Do not claim a native OpenClaw ledger exists.

## Plan self-review / requirement coverage

- R1–R5: Task 1 / C01–C07.
- R6: Task 2 / C08–C10.
- R7–R11: Task 3 / C11–C18; cross-skill HTML/figure safeguards in Tasks 1–2.
- Resource/install/status contracts: Task 4 / D1–D4.
- Actual tool/document/exporter execution and failure behavior: Task 5 / Q1–Q7, separately gated.
- Equivalent-skill selection and licensing: research/design; optional work remains a decision, not a hidden dependency.

**Approved execution:** native implementation in this session, one workflow at a time, with fresh-context decision checks and an independent final review. Runtime qualification remains separately gated. The protected `AGENTS.md` write was blocked and is tracked as pending, not bypassed.
