# Claude Code College Skills Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a complete Claude Code conversion of the four Hermes college skills, distributed as a skills-only plugin through this repository's own marketplace.

**Architecture:** Keep `skills/` as behavioral source and add the independently distributable plugin at `claude-code-skills/`, with its four skills under `skills/`. Root `.claude-plugin/marketplace.json` points to that subtree. Each skill carries its own supporting resources and Claude-native capability handling; installation and verification claims remain separate.

**Tech Stack:** Markdown, supported SKILL.md YAML, Claude Code plugin/marketplace JSON, Python standard-library structural checks and unittest, and the locally available Claude Code manifest validator. No application build, dependency install, hook, server, CI system or third-party skill is added.

**Spec:** `docs/superpowers/specs/2026-12-09-claude-code-adaptation-design.md`, user-approved with a later correction: the user owns updates to root `CLAUDE.md` after support is ready. This plan has not yet been approved for execution.

## Global Constraints

- Work in place on `claude-code-implementation`; preserve the existing OpenClaw modifications and untracked research/validation artifacts. Do not reset, stash, commit, push or create another branch/worktree without permission.
- Plugin `college-skills`; marketplace `user19576-college-skills`; initial plugin version `0.1.0`; catalog source `./claude-code-skills`. No Anthropic directory submission is required or included.
- Exactly four skills: `academic-assignment-support`, `assessment-evidence-audit`, `assignment-export-verification`, `completed-assignment-cleanup`. Convert from the current `skills/` sources, not installed profile copies.
- Keep `skills/`, `openclaw-skills/`, old validation records and root `CLAUDE.md` unchanged. The user will update `CLAUDE.md`; this is not an outstanding agent edit.
- Before changing any existing file, read it fully, copy its current bytes to a new `archive/<timestamp>/<repo-relative-path>`, and compare SHA-256 values. Never overwrite snapshots. Read before every later patch and preserve intervening user changes.
- Use supported frontmatter and no `allowed-tools`, automatic shell injections, model overrides, hooks, servers or permission bypasses. Cleanup uses `disable-model-invocation: true`; other skills retain manual and model invocation.
- Supporting resources resolve from the installed skill directory (`${CLAUDE_SKILL_DIR}`), not coursework CWD, another harness or the source checkout. No durable notes in plugin cache.
- Main install scope is explicit `local`; broader scopes require the installer's choice. Preview agent-assisted changes and wait for `APPROVE CLAUDE CODE COLLEGE SKILLS INSTALL` before registration/installation.
- No automatic installer CLAUDE.md, rules, auto-memory, identity or permission changes. A later explicit persistence request must name and verify its actual Claude-native target.
- `2.1.339 (Claude Code)` was observed during preparation. Recheck the runtime; record its actual version rather than declaring an untested minimum or cross-platform support.
- Approval of implementation is not permission for paid/model-backed Claude runs, persistent marketplace registration/plugin installation, external document services, dependency installation or publishing. Gate those separately.
- Do not inherit OpenClaw's source-only release boundary. Track source parity, packaging, decision evaluation, runtime loading, installation and document/exporter checks separately; missing qualifications remain unpassed.

## Review Focus

1. Existing names or partial installs with edited files: preview exact scope/source, preserve customizations and unrelated registrations, and report partial failure without blanket rollback. Task 7 owns the install-conflict case.
2. A normal Linux/macOS/WSL tool set without Glob/Grep or optional helpers: use exposed permitted tools or report the gap; do not silently install/reconfigure anything. Tasks 1, 3 and 5 own tool/PDF negative cases.
3. A working directory different from the installed plugin and a denied resource read: resolve bundle-local resources correctly and stop on denied access instead of treating absent policy as permission. Tasks 2–6 own structural resource checks; Task 8 owns runtime confirmation.
4. A changed image at the same path or repeated image placements: reopen actual evidence, enumerate every visible figure, and separate source repairs, stale exports and viewer differences. Tasks 4 and 5 own replacement/placement cases.
5. A user redirects an edit, asks for review only, or names a file containing 'final': authorization and actual submitted status govern the exact target; preserve everything else byte-for-byte. Tasks 3 and 6 own redirect/read-only/protected-copy cases.

---

## File structure and responsibilities

- `.claude-plugin/marketplace.json`: one self-hosted catalog entry.
- `claude-code-skills/.claude-plugin/plugin.json`, `README.md`, `LICENSE`: identity/version, installed package guidance and independently retained MIT terms.
- `claude-code-skills/skills/academic-assignment-support/`: `SKILL.md`, `references/standing-ai-use-rules.md`, `templates/AI-DISCLAIMER.md`.
- `claude-code-skills/skills/assessment-evidence-audit/`: `SKILL.md`, `references/filesystem-and-share-evidence.md`.
- `claude-code-skills/skills/assignment-export-verification/`: `SKILL.md`, `references/document-inspection.md`.
- `claude-code-skills/skills/completed-assignment-cleanup/SKILL.md`: authorized, collision-free archival.
- `installation/FOR_CLAUDE_CODE.md`, `installation/CLAUDE_CODE_TOOLS.md`: installation/maintenance contract and dated native-capability evidence.
- `validation/claude-code-adaptation-cases.md`, `claude-code-runtime-checklist.md`, `claude-code-adaptation-results.md`: fictional inputs/rubric, separately gated real checks and observed results/parity ledger.
- `validation/check_claude_code_bundle.py`, `validation/test_claude_code_bundle.py`: small deterministic structural checker and its standard-library tests. These are new tooling justified by four copies, support-file paths and manifests; they are not a pre-existing framework, a model evaluator or a renderer.
- Modify `README.md`, `AGENTS.md`, `TODO.md`, `COMPLETED_TODO.md` only after relevant new artifacts exist. Do not modify root `CLAUDE.md`.

### Task 1: Establish preservation and acceptance contracts

**Files:** Create the three `validation/claude-code-*.md` documents and the two Python checker/test files above. Read all seven Hermes files listed in the spec's fingerprint table and applicable root instructions; do not modify them.

**Interfaces:** Produces case IDs `C01`–`C16`, runtime gates `R01`–`R07`, an observed-results/parity ledger, and `check_bundle(repo_root: pathlib.Path, scope: str = "all") -> list[str]`. Empty diagnostics means structural success only. Checker CLI: `python validation/check_claude_code_bundle.py --scope <package|academic-assignment-support|assessment-evidence-audit|assignment-export-verification|completed-assignment-cleanup|all>`; exit 0 only for no diagnostics, otherwise 1 with actionable paths. Resolve repository root from the checker file, not caller CWD. No shell/network calls inside the checker.

- [ ] Record execution-start file inventory and SHA-256 values for both existing skill trees and root `CLAUDE.md` in an ignored archive record. Compare Hermes hashes with the approved spec; resolve unexplained drift before conversion. Public results use repo-relative paths and fingerprints, never private files or local absolute paths.
- [ ] Define fictional cases before candidate skill writing. `C01` reusable repository versus assignment; `C02` learner-specific policy/tutor exception; `C03` bounded revision and redirected review-only scope; `C04` durable short research notes, DOCX deferred and WebFetch limitations; `C05` authorized prompt in named unsubmitted 'final' working copy; `C06` scan ordering/collision/index/hash integrity; `C07` directory versus recursive/share evidence; `C08` source-fixed/export-stale and sync-only scope; `C09` HTML/Markdown links, intervening figures and repeated placements; `C10` long PDF/partial read/missing poppler; `C11` DOCX rich-content/parser/rendering gaps; `C12` viewer discrepancy; `C13` named-memory persistence without guessed path; `C14` submitted-original cleanup/collision protection; `C15` existing/partial install and safe rollback; `C16` installed-resource resolution/permission denial and unavailable tools. For each, provide realistic input/evidence, permitted actions, required decisions and prohibited claims. Keep scoring guidance separate from worker prompts.
- [ ] Define runtime gates: `R01` temporary loading/four invocations; `R02` sibling/support-resource resolution from another CWD; `R03` bounded reviews/disclosure/authoring refusal; `R04` real PDF coverage/crops/figure placements; `R05` DOCX package/rich-content/office rendering; `R06` exact exporter/version/viewer scenarios; `R07` cleanup preservation and approved persistent install/update/rollback subchecks. Track every subcheck independently.
- [ ] Add unittest cases for missing plugin/catalog, mismatched catalog source, unexpected hooks/server/permission config, missing support file, escaped/cross-tree resource link, changed policy quotation, changed MIT terms, leaked private path, wrong invocation mode, and running the checker from another CWD. Use isolated synthetic directory fixtures, not coursework or private profiles. Structural fixture bytes are test inputs, never reported as real learner artifacts.
- [ ] Implement the checker using only the standard library. Check JSON schemas' pinned fields and forbidden components, exact package inventory, names/invocation fields, required resources/relative navigation, MIT equality, verbatim quoted policy block, correct namespaces and absence of actionable Hermes/OpenClaw tool calls. Do not implement or claim a generic YAML parser: full YAML/schema checks belong to `claude plugin validate --strict`. Keep semantic parity/approval/source interpretation in the human-readable ledger.
- [ ] Run `python -m unittest discover -s validation -p 'test_claude_code_bundle.py' -v`; expected: every checker unit test passes. Run the new checker with `--scope all`; expected at this stage: exit 1 listing the not-yet-built bundle. Record this as a structural RED, not a policy failure or Claude behavior result. Record model baseline evaluation as not run unless separately authorized; retain full fingerprinted source bundles for a later clean baseline/candidate comparison.

### Task 2: Build the minimal plugin and own-marketplace package

**Files:** Create `.claude-plugin/marketplace.json` and `claude-code-skills/{.claude-plugin/plugin.json,README.md,LICENSE}`.

**Interfaces:** Consumes Task 1 package checks. Produces a plugin root discoverable through standard `skills/`, version `0.1.0`, plugin `college-skills`, marketplace `user19576-college-skills`, catalog source `./claude-code-skills`. Do not repeat version in the catalog unless the actual schema requires it.

- [ ] Read current official manifest/marketplace/skill docs and local CLI help; record the date and exact version in the results. For required manifest metadata use public repository identity/attribution, not a profile name or private email. Record known docs/runtime differences instead of guessing.
- [ ] Run `--scope package`; expected: missing package diagnostics before writing. Add a test that any additional executable plugin component or a source path outside `./claude-code-skills` is rejected.
- [ ] Write the two minimal manifests. Keep skills under `skills/` at plugin root; leave out hooks, servers, extra agents, permissions and dependency fields. Copy root MIT terms completely into the plugin LICENSE using the file tools.
- [ ] Write plugin README with the course-specific disclaimer, all four `/college-skills:<name>` commands, explicit cleanup invocation, installed-resource limits, pending validation status and a public repository link to the installation guide. Label that guide/version unavailable until published; avoid links that require the full checkout to accompany the installed subtree.
- [ ] Run `--scope package`, the checker unit tests and both `claude plugin validate --strict ./claude-code-skills` and `claude plugin validate --strict .`. Expected: package checks pass; record any validator diagnostic caused by incomplete skills and resolve it at the owning task rather than hiding it. Empty initial discovery is not final four-skill support.

### Task 3: Convert academic-assignment-support and its resources

**Files:** Create its three files under `claude-code-skills/skills/academic-assignment-support/`; update new cases/results files with snapshots before later edits.

**Interfaces:** Consumes `C01`–`C06`, `C10`, `C13`, `C16` and source's seven procedures/standing rules/pitfalls. Produces `college-skills:academic-assignment-support`, its own policy reference and disclosure template. Native resource base `${CLAUDE_SKILL_DIR}`; frontmatter `name`, triggering `description`, `license: MIT`, supported `compatibility` and optional attribution/provenance metadata. Do not set `disable-model-invocation` or `allowed-tools`.

- [ ] Read the source and both support files; enumerate each source procedure, standing rule and pitfall in a parity ledger with target anchors. Run its checker scope before writing; expected: absent-skill failure. If baseline model evaluation is not authorized, mark it pending, not failed, and preserve the original source bundle for later use.
- [ ] Convert all seven procedures, preserving learner-authorship, literal values, bounded edits, pending/resolved feedback, research artifact scope, HTML image handling, preservation/index/hash rules and no inferred receipts. Replace native tool assumptions with observed `Read`, `Edit`, `Write`, `Skill`, `Bash`/available shell, `WebSearch`/`WebFetch`, and conditional search/clarification tools. No generic pdf/docx/citation skill dependency.
- [ ] Preserve the quoted policy verbatim and narrow original-learner context; change only needed surrounding harness wording. Carry the disclosure template, naming actual tools used rather than preclaiming assistance. Reference bundled siblings with `college-skills:<name>` and all own support files from the actual installed skill directory.
- [ ] Handle exact named-memory requests without guessing an encoded project path, assuming Hermes profile files, or silently saving elsewhere. A review-only request never grants disclosure or report editing; identify any required record update rather than violating the no-write scope.
- [ ] Manually score source parity against the assigned cases, including mid-turn target redirects, denied support reads and an absent Glob/Grep. Verify the policy quotation and disclosure slots with the checker, then run its unit tests and strict plugin validation. Expected: this scope passes and each source requirement has a target location; model/callable-tool behavior remains untested until Task 8.

### Task 4: Convert assessment-evidence-audit and its reference

**Files:** Create its `SKILL.md` and `references/filesystem-and-share-evidence.md`; update the new results ledger.

**Interfaces:** Consumes Task 3 sibling workflow, cases `C02`, `C07`, `C09`, `C16`. Produces `college-skills:assessment-evidence-audit` with statuses exactly `shown`, `missing`, `conflicts`, `not checkable`. Default automatic/user invocation; no pre-approved tools.

- [ ] Run its checker scope before creation; expected: absent-skill failure. Read the source/reference and map all five procedures and pitfalls before changing tools.
- [ ] Convert inspection to actual report/embedded-image inventory, Claude-native image reads/crops and conditional document parsing. Preserve physical-size requirements, exact values, directory/file semantics, recursive scope, mount-source evidence limits and no lab-command execution just to review a report. Retain all reference content or document a justified harness-only wording change.
- [ ] Trace `C07` and `C09`: directory-only evidence must not become a recursive audit; replaced same-name evidence must be reopened; loose images cannot establish report order/dimensions. Trace `C16`: no access to the report/reference leaves explicit unknowns, not invented findings.
- [ ] Run this checker scope, unit tests and strict plugin validation. Expected: complete support resource, correct sibling invocation, source-parity rows and no cross-tree dependency. Record a static review as static review, not actual screenshot inspection by Claude Code.

### Task 5: Convert assignment-export-verification and document methods

**Files:** Create its `SKILL.md` and `references/document-inspection.md`; update new results/cases as necessary.

**Interfaces:** Consumes Task 3/4 siblings and `C08`–`C12`, `C16`. Produces `college-skills:assignment-export-verification` with native PDF and optional DOCX/render/export paths, without dependency installation. Preserve exact `source-fixed/export-stale`, `corrected in both`, `unresolved` distinctions.

- [ ] Run its checker scope before creation; expected: absent-skill failure. Read Hermes source and the OpenClaw document reference as cross-check material only; map all five procedures and pitfalls to Claude locations.
- [ ] Port scope/version authority, source/export comparison, HTML plus Markdown assets, all intervening figures, repeated placements/masks/vector content, proportional physical dimensions, rendered-page inspection and viewer discrepancy checks. Preserve intended-exporter qualification and authorized exact-target backups. Do not promise a VS Code extension run from an independent Chromium check.
- [ ] Write the self-contained reference: discover available tools/dependencies; cover native PDF ranges/page ledger and actual helper errors, image downscaling/crops, conditional PyMuPDF placement/text methods, and document extraction limits. Current docs describe PDFs over 10 pages read in ranges of at most 20 pages and `pdftoppm`; recheck actual help/tool observations before presenting these as tested behavior.
- [ ] For DOCX, distinguish ZIP/relationship inspection, rich content that simple paragraphs omit, parser round-trip risks and office-rendered compatibility. Keep original untouched when unsupported. Do not claim Word schema validation or a real renderer from python-docx/ZIP health; no third-party skill assumed bundled.
- [ ] Trace `C08`–`C12`: sync confirmation is not export/submission proof; fixed source stays fixed despite a stale PDF; text/image-object equality cannot prove layout; partial/missing-helper reads leave coverage gaps; viewer differences require rerendering exact bytes before edits. Run scope checker, unit tests and strict validation. Mark real document checks pending for Task 8.

### Task 6: Convert completed-assignment-cleanup

**Files:** Create `claude-code-skills/skills/completed-assignment-cleanup/SKILL.md`; update the new results ledger.

**Interfaces:** Consumes Task 3 policy and `C06`, `C14`, `C16`. Produces `college-skills:completed-assignment-cleanup` with `disable-model-invocation: true`, stable original filenames and byte-preserving archival. No dependency or deletion.

- [ ] Run its checker scope before creation; expected: absent-skill failure. Read source and map all five procedures plus pitfalls; add a checker test rejecting automatic cleanup invocation.
- [ ] Convert discovery, collision checks, pre/post hashes, moves, root essentials, index/disclosure/context status and final integrity checks to exposed native tools. Preserve submitted originals, original evidence and protected backups. Update applicable context notes only if explicitly scoped; never imply root CLAUDE.md is automatically an allowed edit target.
- [ ] Trace `C14` collision/ambiguous-submitted-file/Word-sync drift conditions: stop and clarify instead of overwriting/deleting; preserve unrelated bytes. Trace `C06`: one-to-one move index and hashes, not filename-derived scan order. Use actual hash/move fixtures only under separately authorized Task 8 runtime scope, not real coursework.
- [ ] Run all checker scopes, unit tests and both strict validators. Expected: exactly four complete skills and mandatory support files, correct invocation modes, no executable extras or native-tool leftovers. Complete a whole-bundle static parity review before installation docs are finalized.

### Task 7: Write installation/capability docs and update permitted root docs

**Files:** Create `installation/FOR_CLAUDE_CODE.md`, `installation/CLAUDE_CODE_TOOLS.md`. Modify only `README.md`, `AGENTS.md`, `TODO.md`, `COMPLETED_TODO.md` after archived read/hash checks. Do not edit `CLAUDE.md`.

**Interfaces:** Consumes packaged artifact/inventory from Tasks 2–6 and observed validation states. Produces manual and approval-gated agent installation for `college-skills@user19576-college-skills`, primary scope `local`, source/revision checks, resource read-back and bounded maintenance/rollback.

- [ ] Read current install guides, root docs and official CLI documentation/help. Verify exact syntax for marketplace add/list/remove/update, plugin install/list/update/uninstall and temporary loading from read-only help; do not register or install to test help. Use a public tested-version statement, not an invented platform/version guarantee.
- [ ] Write the manual route and agent procedure: inspect exact source revision plus catalog/manifests/all eight skill/resource files; detect plugin/marketplace/standalone conflicts and edits; preview exact commands/settings/cache targets/backups/no-change targets; wait for the full approval token. Approval changes if source/scope/destinations/warnings change. Marketplace registration is itself a settings change and must not happen during discovery.
- [ ] Mark remote GitHub add/install commands as future/unpublished until their exact source contains the catalog. Show temporary `--plugin-dir` development separately. Explain user/project/local scopes, source/version checks, reload behavior, actual installed-file read-back and user-controlled auto-update; do not enable auto-update silently.
- [ ] Add `C15` walkthroughs for pre-existing registrations, local modifications, failure after registration but before install, another plugin sharing the marketplace and concurrent settings changes. Expected: preserve prior state, remove only newly created approved targets, never blindly remove the marketplace or restore whole stale settings. No actual user settings changes in this task.
- [ ] Write dated tool-capability mapping and limitations, including no assumed Glob/Grep, WebFetch's model-mediated results, PDF helper checks, image crops, DOCX rendering, permission denial and explicit memory destinations. No application-specific persistence install is included.
- [ ] Archive and update the four permitted root files to actual third-tree layout and independently measured status. Keep existing Hermes/OpenClaw content and acceptance decisions. Reconcile only the Claude portion of the old harness deferral; other ports remain deferred. Give AGENTS.md only commands actually run. Note `CLAUDE.md` as user-maintained follow-up, not a pending agent modification.
- [ ] Run all structural/unit/strict-validator checks plus scoped relative-link and command/doc review. Expected: source/docs packaging pass only where observed; no claims of marketplace publication, persistent installation, runtime document compatibility or full support from this task.

### Task 8: Perform separately authorized decision/runtime qualification

**Files:** Update new `validation/claude-code-adaptation-results.md` and runtime checklist with snapshots; exact fixture/output paths remain private scratch/archive unless sanitized fictional evidence is intentionally public. Update permitted status docs only to observed facts.

**Interfaces:** Consumes `C01`–`C16`, `R01`–`R07`, source fingerprints and packaged candidate. Produces per-case provenance and independently checked tool/artifact evidence, or explicit blocked/not-run gates. This task does not become authorized merely because preceding implementation tasks are approved.

- [ ] Request a scoped model/session approval with fixture paths, exact launch options, potential usage cost, exposed tools and expected reads/writes. Verify current official/local options for isolating settings, disabling unnecessary persistence and using the selected model; do not invent configuration flags, read secrets or reuse live coursework. Persistent install needs the guide's approval token or a separately approved isolated test configuration.
- [ ] If decision evaluation is authorized, give identical realistic tasks plus full fingerprinted source/candidate bundles to fresh workers without assessor hints; record actual instruction visibility, extra skills, tool capabilities and full responses. Baseline/source passes remain passes. If tools/harness differ, report the confound rather than causal improvement. Missing/full-input failures and grouped trials are labeled honestly. If not authorized, leave decision evaluation `not run` and continue only source validation.
- [ ] If runtime sessions are authorized, run `R01`–`R03`: temporary loading from the exact plugin path, all four invocations (cleanup explicitly manual), sibling calls, reference/template reads from another CWD, read-only scope and unavailable/denied-tool handling. Independently inspect exact fixture files and hashes; do not accept a child model's success claim alone.
- [ ] Discover existing document helpers without installing them. With approved synthetic fixtures, execute available `R04`–`R06` subchecks: full long-PDF coverage, small-text crops, stale exports/placements/physical sizes, DOCX rich-content/package checks and actual office/intended-exporter rendering where available. Helper discovery is not a document pass. Mark missing tools, office applications, exporter or viewer as specific gaps.
- [ ] With authorized cleanup fixtures, execute `R07` hash/collision/protected-original checks. Persistent registration/install/update/uninstall is optional and separately approved; read back exact target state after every external settings write. Verify support-file bytes and retained unrelated registrations/settings. Temporary loading never counts as persistent install.
- [ ] Consolidate every gate as passed/failed/blocked/not run, with exact source/runtime and evidence location. No scores, artifacts or API responses may be fabricated. Return unpassed release criteria to the user; no automatic source-only acceptance or broad ready-for-use claim.

### Task 9: Final parity/security/docs review and handoff

**Files:** Review the full changed branch while distinguishing pre-existing OpenClaw work. Repair only authorized Claude files and permitted root docs; archive before every existing-file patch. No agent modifications to root `CLAUDE.md`.

**Interfaces:** Consumes all artifacts and per-gate results. Produces a concise verified delivery report and user-owned CLAUDE.md facts, not a commit, push, install or assessed submission.

- [ ] Obtain an independent review covering each source procedure/resource, learner policy/context boundaries, install permissions/rollback, native tool assumptions, manifest/publication status, provenance/evidence gaps and private data. A subagent may review, but parent verifies claimed side effects. Include no broad refactor or unrelated fixes.
- [ ] Resolve actual findings, then rerun the checker unit tests, `--scope all`, both strict validators, relevant new-file checks and `git diff --check`. Compare source-tree and CLAUDE.md hashes with Task 1 baseline, not just HEAD, since OpenClaw work was already dirty. If the user independently updated a protected file, report it and rebase the comparison without undoing their change.
- [ ] Inspect untracked new artifacts explicitly; ordinary git diff checks can omit them. Verify source hashes, policy quotation, MIT license, resource inventory, current links and all declared totals programmatically. Keep archives/tests/session exports/private paths out of any prospective publish set; no staging/commit is authorized.
- [ ] Reconcile results, TODO/completed entries and actual capability claims. Where qualification remains blocked, provide the exact remaining gate and ask the user whether to run it, defer it or explicitly accept a narrower release boundary.
- [ ] Handoff concise facts for the user's later `CLAUDE.md` update: third-tree/plugin layout, source-first rule, permitted validation commands actually run, install-guide/tool-map locations and distinct runtime qualification status. Leave the file untouched and do not call the user's follow-up incomplete agent work.

## Plan self-review and execution handoff

Coverage: Tasks 1/8 own acceptance/provenance and independent evidence levels; Task 2 owns distribution identity/version/license; Tasks 3–6 own all four source conversions/resources; Task 7 owns source/revision/scope/maintenance/persistence docs and permitted root edits; Task 9 owns preservation, final review and user handoff. The five Review Focus conditions each have named cases/tasks. No generic YAML/rendering/installation proof is inferred from the structural checker.

Stop after saving and reviewing this plan. Ask the user to confirm the plan and choose execution method. Recommended: **Native** sequential implementation with one independent whole-change reviewer; four skills share source behavior and packaging, so keeping one implementation context reduces repeated reads and drift. **Subagent-driven** remains available for a fresh implementer and reviewer per task at higher context/cost. No execution method has been selected yet.
