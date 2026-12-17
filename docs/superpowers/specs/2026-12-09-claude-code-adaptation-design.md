# Claude Code college-skills adaptation design

Status: design approved by the user, with the scope correction that the user will update the root `CLAUDE.md` when Claude Code support is ready. Agent implementation must leave that file unchanged. No Claude Code skills, plugin manifests or installation have been implemented by this design. This document is not a compatibility or release claim.

## Intent and agreed scope

Add Claude Code as a third supported harness for this collection. The user requested a complete, separate conversion of the four skills, including their supporting files, a Claude Code installation guide, and matching README/AGENTS.md updates. Preserve Hermes as the behavioral source and keep the OpenClaw adaptation intact.

The user asked for branch `claude-code-implementation`; it was created from `feat/openclaw-coursework-adaptation`. Existing tracked modifications and untracked OpenClaw research/validation files carried across unchanged. They are pre-existing work, not Claude Code implementation.

We investigated plugin/marketplace distribution. A repository-hosted marketplace requires no Anthropic submission; official directory inclusion is separate and unnecessary. The plugin route below is the recommended design, not an already published package.

## Approved design decisions

The user approved this design as the basis for the implementation plan. The later `CLAUDE.md` ownership correction takes precedence over the original proposed agent-edit scope. Installation, model-backed tests and publishing remain separately gated.

- Package the third tree as a skills-only plugin rooted at `claude-code-skills/`, with the actual skills under its standard `skills/` subdirectory. Do not maintain a second flat copy of those same Claude Code skills.
- Plugin identifier: `college-skills`. Marketplace identifier: `user19576-college-skills`. Treat both as stable once published; initial plugin version `0.1.0`.
- Keep the marketplace catalog at the repository root and point its single entry to `./claude-code-skills`. No separate service, marketplace repository or Anthropic approval is needed.
- Use explicit local scope in the recommended installation example, limiting enablement to the installer in the chosen coursework repository. Explain user and project scopes as opt-in alternatives. Marketplace registration and plugin enablement scopes are separate; show both explicitly where the tested CLI supports them.
- Skills-only installation is the initial product. Do not automatically create or edit an installer's CLAUDE.md, local instructions, rules, auto memory, identity records or permissions. Provide Claude-native persistence guidance for an explicit later request, not Hermes SOUL/USER/MEMORY installation machinery. Full behavioral conversion does not mean copying the author's private profile.
- Use the plugin/marketplace route as the supported installation path. Document `--plugin-dir` for development and temporary checks. Standalone skill copying is not an additional maintained installer in this phase.
- Implement source/docs and packaging validation first. Plan fresh-context decision checks and real Claude Code qualification separately. If runtime checks are blocked, report them unpassed; obtaining a source-only release boundary requires explicit user acceptance, not inheritance from OpenClaw's accepted status.

## Non-goals and anti-goals

- Do not change the Hermes or OpenClaw skill bodies as part of this port, or silently repair unrelated installation commands.
- Do not add hooks, MCP/LSP servers, background processes, dependency installers, extra agents, dynamic shell injection or permission-bypass flags.
- Do not vendor third-party document, citation, humanizer or Caveman skills. Do not claim that a same-named skill is bundled or installed in Claude Code.
- Do not weaken learner authorship, course-context limitations, review-before-edit boundaries, exact-target backups or evidence qualification.
- Do not publish identifiers, private machine paths, credentials, actual coursework, private session exports or test-account details.
- Do not infer export success from text equality, ZIP health, tool discovery, a successful command exit, or a model's proposed action.
- Do not commit, push, register a marketplace, install a plugin, run paid/model-backed Claude sessions, or change user settings under preparation authority.

## Evidence available during preparation

On 2026-12-09 UTC, `claude --version` returned `2.1.339 (Claude Code)`. Read-only CLI help confirmed `plugin validate`, `plugin install --scope user|project|local`, and `plugin marketplace add --scope user|project|local`. This proves local CLI command availability, not authentication, plugin loading, model access, document helpers, or successful installation.

Rolling official documentation inspected:

- [Skills](https://code.claude.com/docs/en/skills): supported frontmatter, skill resources, invocation and `${CLAUDE_SKILL_DIR}`.
- [Tools reference](https://code.claude.com/docs/en/tools-reference): exact native tool names, platform-dependent search tools, image/PDF reads and WebFetch behavior.
- [Plugin overview](https://code.claude.com/docs/en/plugins/overview), [creation](https://code.claude.com/docs/en/plugins/create), and [manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference): packaging, namespacing and validation.
- [Create a marketplace](https://code.claude.com/docs/en/plugins/create-marketplace), [distribution](https://code.claude.com/docs/en/plugins/publish), and [installation](https://code.claude.com/docs/en/plugins/install): own-repository catalog, scopes, versioning and review.
- [Memory](https://code.claude.com/docs/en/memory): project/user/local instructions differ from auto memory and from Hermes profile files.

These are rolling docs, not commit-pinned implementation evidence. Do not invent a public Claude Code implementation revision. Record the exact tested CLI version and observed outputs during implementation; a newer docs feature may still need a local check. Minimum supported version is a builder decision based on features actually used and verified, not a guessed historical floor.

### Behavioral source fingerprints

The working Hermes source is authoritative, not installed profile skills or archive snapshots. Preparation SHA-256 values:

| File | SHA-256 |
| --- | --- |
| `skills/academic-assignment-support/SKILL.md` | `b7ba4ec9d4b5961d9693088650df6c217d56b3fcf0907f8b6915d52f19427369` |
| `skills/academic-assignment-support/references/standing-ai-use-rules.md` | `79d1bf035ef17eb95041f37d5625fe1c5ac9213a000d947270c4d28ee37053bf` |
| `skills/academic-assignment-support/templates/AI-DISCLAIMER.md` | `fe3dceeb9b1456852d229807def0052df70f1eeddd1fc46e0e2d5824d81440dd` |
| `skills/assessment-evidence-audit/SKILL.md` | `71304ab222364f041ce9cfb8c1fe1556a21c65038593a41bcc80637b2af91df2` |
| `skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md` | `bf1da9cc59e090d8143b59d4c147b45f2a63cd2a5693aca1cf44c1bfa1a71461` |
| `skills/assignment-export-verification/SKILL.md` | `7edc956bbff1764a6e72c28299cb614b43b755fe8920b26bc4ec9ff6e50a56d4` |
| `skills/completed-assignment-cleanup/SKILL.md` | `e0b69b4eeaf1c610adb78a275ff011adcff9cdb509f980d4691ec8c6e32f7e54` |

The existing OpenClaw document-inspection reference is useful cross-check material, not the behavioral source or a ready Claude Code port. Its preparation hash is `3361ec3e7691a2d90dec5f184c933405b7a02bcc9ecc0b4dc3f2ef018035a9c7`. Preserve useful format-level safeguards, remove OpenClaw implementation assumptions, and recheck every Claude-specific claim.

## Target layout and exact file scope

Create during implementation:

- `.claude-plugin/marketplace.json`: one catalog entry, using a local source path within this repository.
- `claude-code-skills/.claude-plugin/plugin.json`: stable identity, version, description, public repository/homepage, MIT license and existing public attribution. No servers, hooks or dependencies.
- `claude-code-skills/README.md`: plugin purpose, course disclaimer, four namespaced commands, links to the repository installation guide and capability limits.
- `claude-code-skills/LICENSE`: complete copy of the root MIT license, because the plugin subtree is independently distributed.
- `claude-code-skills/skills/academic-assignment-support/SKILL.md`.
- `claude-code-skills/skills/academic-assignment-support/references/standing-ai-use-rules.md`: preserve quoted policy verbatim; change surrounding harness wording only where necessary. Reported exceptions remain scoped to the original learner, never defaults for another installer.
- `claude-code-skills/skills/academic-assignment-support/templates/AI-DISCLAIMER.md`: retain factual disclosure slots; users record the actual assistant/tool used.
- `claude-code-skills/skills/assessment-evidence-audit/SKILL.md`.
- `claude-code-skills/skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md`.
- `claude-code-skills/skills/assignment-export-verification/SKILL.md`.
- `claude-code-skills/skills/assignment-export-verification/references/document-inspection.md`: Claude-native methods and conditional parser/renderer guidance, self-contained within the bundle.
- `claude-code-skills/skills/completed-assignment-cleanup/SKILL.md`.
- `installation/FOR_CLAUDE_CODE.md`: manual and agent-assisted plugin installation, update, conflict preservation, verification and rollback.
- `installation/CLAUDE_CODE_TOOLS.md`: capability mapping with dated primary references and tested-version boundaries.
- `validation/claude-code-adaptation-cases.md`: fictional cases and explicit scoring contracts, defined before candidate instructions.
- `validation/claude-code-runtime-checklist.md`: installation/discovery, support-resource loading and real document/preservation checks, separate from decision samples.
- `validation/claude-code-adaptation-results.md`: exact source fingerprints, commands/results, evaluation provenance, evidence levels and unexecuted checks. Do not populate it with invented passes.

Update only after those artifacts exist:

- `README.md`: third harness, source-first development order, installation routes/scopes, version/update behavior and honest validation status. Preserve existing Hermes/OpenClaw content.
- `AGENTS.md`: actual third-tree layout, packaging/validation commands that really ran, source-first adaptation rule generalized to both targets, and separate runtime status.
- `CLAUDE.md`: user-owned follow-up only, after Claude Code support is ready. The user will remove the stale two-tree description and distinguish contributor instructions from installation into coursework workspaces. Agents must not edit or automatically reconcile this file; include the confirmed architecture/validation facts in the final handoff instead.
- `TODO.md`: active Claude work and any explicitly deferred qualification, without reopening accepted OpenClaw completion.
- `COMPLETED_TODO.md`: reconcile the historical Claude deferral and record only genuinely completed phases. Keep other harnesses deferred.

Do not change existing skill trees, the root `CLAUDE.md`, old validation records, private review artifacts or installed profile directories. Before every existing-file edit, archive its current bytes at a unique `archive/<timestamp>/<repo-relative-path>` and verify matching SHA-256 values. Preserve pre-existing uncommitted changes. New files have no previous version to back up.

## Capability conversion contract

| Source need | Claude Code adaptation | Boundary |
| --- | --- | --- |
| Read text and instructions | `Read` on the exact file; read CLAUDE.md and applicable workspace instructions, including AGENTS.md/HERMES.md when present | Do not assume Hermes HERMES.md is automatically loaded; honor returned continuation/partial-read notices. |
| Locate files / search contents | `Glob` and `Grep` when exposed; otherwise bounded, permitted searches through `Bash` or the available native shell | Rolling docs say Glob/Grep are absent by default on Linux/macOS/WSL. Do not require nonexistent tools or reconfigure permissions just to restore them. |
| Read screenshots and page renders | `Read` images; create separate high-resolution crops with an available approved image tool when needed | No invented `vision_analyze`, `view_image` or crop argument. Large images can be downscaled. |
| Read PDF brief/export | Native `Read`, using explicit page ranges and a coverage ledger for long files | Current docs describe ranges for PDFs over 10 pages, up to 20 pages per call, and `pdftoppm` for range rendering. Check actual schema, warnings and helper availability; do not install poppler automatically. |
| DOCX/ODT inspection or edits | Available permitted parser/office tool via `Bash` or supported shell; document capability discovery first | `Read` is not a general Office parser. python-docx is not a renderer. ZIP/relationship health is not full schema validation or Word compatibility. Preserve unsupported objects and report blockers. |
| Bounded text changes / new files | `Edit` / `Write`, after exact-target read, authorization and verified backup | Do not use text-edit tools on Office binaries. Conversion must not grant editing through a review request. |
| Hashes / reversible moves / converters | `Bash` or the actually exposed native shell, with platform-correct commands | Hash protected originals, detect collisions, preserve contents and index moves. Permission denial is not a reason to switch tools to bypass it. |
| Research | `WebSearch` / `WebFetch` when exposed; primary-source notes and exact URL/claim records | WebFetch commonly returns a model-mediated answer, unlike Hermes full-text extraction. Do not treat it as a complete verbatim policy/source read. For exact source inspection, obtain permitted raw content or report the gap. |
| Load related workflows | `Skill` with `college-skills:<skill-name>` for bundled siblings | Do not assume generic pdf/docx/grounded-citations skills are installed. Provide the required minimal method in the port or optional capability-based guidance. |
| Clarification | `AskUserQuestion` when exposed, otherwise ask in chat and wait | Explicit edit/install consent remains necessary; no default from skipped questions. |
| Explicit persistence requests | Confirm the exact Claude-native instruction/auto-memory target actually requested and available; preview minimal changes | No invented SOUL.md/USER.md mapping, no guessed encoded project-memory path, no silent redirection of a named MEMORY.md request. |

### Frontmatter and invocation

Use supported Claude Code/Agent Skills fields: `name`, concise triggering `description`, `license`, `compatibility`, and optional plain metadata for provenance/version/attribution. Move Hermes-only `metadata.hermes` assumptions and top-level non-Claude fields into appropriate metadata or plugin documentation; validate the result with the actual CLI.

All four names remain unchanged. Internal invocations are namespaced, such as `/college-skills:assessment-evidence-audit`. Preserve automatic and user invocation for review-oriented skills. Proposed cleanup setting: `disable-model-invocation: true`, making the file-moving workflow explicitly user-invoked; its body still requires learner-confirmed completion and authorized scope. Disclosure writes remain bounded by the current assessment rules and explicit read-only constraints; do not treat automatic skill loading as edit consent.

Do not add `allowed-tools` to silently pre-approve writes, shell access or downloads. Do not use `context: fork` or model overrides without a demonstrated need. Resolve supporting files from `${CLAUDE_SKILL_DIR}` or the actual skill location; do not depend on the repository checkout, current coursework directory or another harness's home path. Keep file links relative for navigation and make the execution-time resource base explicit. Do not write notes into the installed plugin cache.

### Behavioral parity

The academic conversion preserves all seven procedures: constraint discovery; classification under current assessment rules; bounded draft/evidence review; primary-source research notes; requested support artifacts only; honest AI-use records; and exact-scope learner-document changes. Keep the standing rules and technical pitfalls, including screenshot rechecks, literal values, scan-order/hash preservation and learner-reported exceptions.

The evidence audit keeps the requirement-to-current-report ledger, embedded-versus-loose image distinction, physical-size checks, filesystem/share interpretations and shown/missing/conflicts/not-checkable statuses.

The export verifier keeps version authority, source-fixed/export-stale distinctions, raw HTML and Markdown image links, figure placements versus unique image objects, exact rendered output, viewer-discrepancy checks and intended-exporter qualification. Text equality, image-object counts and timestamps never establish visual correctness.

The cleanup conversion keeps learner-confirmed submission, protected root essentials, original filenames and bytes, collision-free archival, hash comparisons, scoped index/context/disclosure updates, and no inferred receipt or deletion.

## Installation and maintenance contract

The public guide must review the plugin manifest, catalog, all four SKILL.md files and every reference/template before installation. It must identify the exact source revision and warn that registering a marketplace changes settings even before installing a plugin. Unpublished branch work must not be presented as available from the default branch.

Manual route: users review the published source and select scope themselves. Agent-assisted route: inspect read-only, resolve existing marketplace/plugin/standalone collisions and local edits, show exact commands, target settings, backup locations and no-change targets, then wait for the full message `APPROVE CLAUDE CODE COLLEGE SKILLS INSTALL`. Changed source, scope, destination or warnings require a new preview and approval.

Future documented command shape, not an instruction to run during preparation:

```sh
claude plugin marketplace add User19576/hermes-agent-college-skills --scope local
claude plugin install college-skills@user19576-college-skills --scope local
```

This becomes a public install example only after the catalog and plugin are published at that source and the actual scope behavior is checked. For local development, validate the checkout and load `claude --plugin-dir ./claude-code-skills` only in an explicitly authorized fixture session. Temporary loading is not persistent installation.

Verify the exact registered source, installed plugin identity/version/scope/status, loaded four-command inventory and actual installed support-file bytes. Follow observed reload/restart requirements. Distinguish inventory, loading, callable tools, helper readiness, executed document checks and receipts.

Use explicit version increments for releases; do not repeat plugin version in the marketplace entry unless required, to avoid drift. Explain that custom-marketplace auto-update is a user-controlled setting and should not be assumed enabled. Document reviewed, scoped updates and protection of local modifications. Installed plugin cache is not a safe place for durable user customizations.

Rollback must target only this approved plugin/scope and any marketplace registration newly created by this installation. Preserve pre-existing registrations and settings. Do not remove a marketplace blindly: marketplace removal can uninstall all its plugins. On partial failure, report what changed, preserve diagnostics and verify any restoration; never delete unrelated plugins or replace a whole current settings file with an old snapshot without comparing intervening changes.

## Validation and acceptance

Define fictional cases before candidate skill writing. Keep source-parity justification separate from measured behavioral improvement; retain source baseline passes rather than manufacturing failures.

1. Structural checks: valid JSON/YAML, exactly four skills, complete support-file inventory, resource resolution, no cross-tree dependencies or Hermes/OpenClaw tool names used as Claude instructions, quoted policy preserved, MIT notice included, and no private paths/identifiers.
2. Packaging: run the available CLI's `claude plugin validate --strict ./claude-code-skills` and `claude plugin validate --strict .`; record real diagnostics. Check links/whitespace, including newly created files not covered by ordinary tracked-file diffs. No test framework or CI is assumed to exist.
3. Source parity: map each Hermes procedure and safeguard to the Claude version; review support references and every persistent-memory/tool substitution, not only a global string replacement. Archive hashes and an empty source-tree diff establish preservation within this phase.
4. Decision evaluation: use identical fictional tasks and full, fingerprinted source/candidate instruction bundles in fresh contexts. Record actual instruction coverage, extra installed guidance/tool traces, full responses and human-readable assessments. Disclose contamination or incomplete input and rerun cleanly when possible. A grouped response is not many independent trials. No assessor rubric or answer hints in the worker prompt.
5. Target-runtime checks: with separate session/install permission, use non-assessed scratch fixtures to test temporary plugin loading and all four namespaced workflows, sibling invocation, support-resource reads, read-only reviews, cleanup preservation and missing-tool/refusal behavior. Persistent marketplace installation additionally requires the guide's approval gate or an explicitly approved isolated test configuration. Record the actual runtime and source revision.
6. Document checks: exercise available PDF page/range coverage, image crops, HTML/Markdown assets, stale exports, repeated image placements and physical dimensions. Exercise DOCX rich content/package checks and actual office rendering only if available and authorized. The intended-exporter path remains unverified when unavailable. No dependency installation or external document service without separate approval.

Minimum fictional case coverage: reusable repo versus assignment classification; instructor exception scope; bounded revision without edits; durable research notes with DOCX deferred; authorized prompts in a named working copy; scan organization with collisions and byte preservation; directory-only permission evidence versus recursive claims; source-fixed/export-stale; raw HTML and intervening figures; long PDF/partial-read/missing-poppler behavior; DOCX rich-content/rendering gaps; viewer discrepancies; requested memory persistence; cleanup that protects submitted originals; and failed install/rollback boundaries.

Track completion as separate facts: preparation approved, source/docs reviewed, packaging validated on a named CLI version, decision scenarios evaluated, plugin loaded, persistent install verified, and document/exporter checks exercised. Never reuse OpenClaw's status as Claude evidence. Full support claims must name their actual qualified scope; unavailable checks stay explicit.

## Execution order and handoff

1. Approve this design, including package names, layout, skills-only persistence boundary and proposed qualification levels.
2. Write a task-level implementation plan from the approved design. Do not start implementation under preparation authority.
3. Define cases and preservation/source contracts; capture relevant baseline decisions before drafting each candidate skill.
4. Build minimal plugin/catalog packaging and adapt one skill plus its required resources at a time; validate each before proceeding.
5. Add the installation/tool-map docs and validation records; update root docs only to reflect actual artifacts and checks.
6. Run independent parity/security/docs review, resolve findings within scope, and report exact remaining runtime gaps.
7. Ask separately for any persistent install, paid/model-backed runtime tests, new dependencies or publishing that has not already been approved. No commits/pushes are implied.

Builder may settle wording, metadata formatting, exact fixture organization, nonessential version floor, and small validation scripts if justified in the implementation plan. Changes to agreed behavior, installation scope, persistent profile additions, extra dependencies or the evidence level required for a release return to the user.
