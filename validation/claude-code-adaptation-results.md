# Claude Code adaptation evidence

**Latest documentation status:** see the [2026-12-17 corrections](#documentation-corrections-2026-12-17). The [2026-12-16 current-status addendum](#current-status-addendum-2026-12-16) retains the source/packaging checkpoint. Earlier statements that the user's review was unavailable, repository identifiers differed or the root `CLAUDE.md` update was pending are historical, not current documentation status.

## Current qualification boundary

The complete four-skill source conversion and local packaging exist. Structural checks and strict plugin/catalog validation passed with Claude Code `2.1.339` on 2026-12-10 UTC. This is not a full-support release claim, persistent installation, target-runtime workflow test or document/exporter qualification. The user has not accepted an alternative source-only release boundary.

Fresh-context baseline/candidate model evaluation: **not run**. All runtime gates R01–R07: **not run** (separate permission required). No paid Claude session, marketplace registration, plugin install, document helper install, real coursework test, commit or push was executed. Independent final source/code review found no Critical or Important defects and identified two minor structural-checker regression gaps. Both gaps were subsequently fixed under explicit user authorization, with failing-then-passing regression tests recorded below. The user's separate Claude Code review remains unavailable, not completed by these fixes.

## Real commands and observations

- `claude --version`: `2.1.339 (Claude Code)`.
- `python -m unittest discover -s validation -p 'test_claude_code_bundle.py' -v`: initially failed because the checker did not exist, then passed all original 14 tests. A 15th regression exposed literal Markdown syntax in code spans being mistaken for resource links; the checker was fixed and all 15 passed. A 16th regression exposed executable component injection through catalog entries; the checker was fixed and all 16 passed. The independent reviewer and parent each reran the final 16-test suite successfully. These structural tests are not behavioral model trials.
- `python validation/check_claude_code_bundle.py --scope all`: failed for absent artifacts before construction, then passed after all four skills and resources existed. Each skill scope separately failed while absent and passed after conversion.
- `claude plugin validate --strict ./claude-code-skills`: passed after packaging and after each conversion.
- `claude plugin validate --strict .`: passed for the marketplace and its relative plugin.
- CLI help for plugin install/list/update/uninstall and marketplace add/list/update/remove was inspected without executing state-changing operations.
- After the user authorized the two checker fixes, the expanded suite ran 23 tests: new negative cases first failed against the old checker, then all 23 passed with the fixes. The full-bundle structural check, both strict validators and whitespace checks passed again. This later verification did not run Claude model sessions or install anything.

The validator prints non-verdict advisory text recommending a one-step marketplace install, plus a separate plugin-directory icon warning that explicitly does not change its validation verdict. Both strict validator commands exited successfully. These outputs do not establish runtime safety, a policy review or Anthropic directory approval. We retain explicit two-step scope and an unpublished-source gate instead of blindly following the recommendation; an official-directory listing icon is not required for this own-marketplace source artifact.

These are observed deterministic structural/schema checks, not behavioral RED/GREEN or evidence that the new skill caused a decision improvement. Fictional C01–C16 are assessor inputs/contracts only, not executed model trials; no pass rate is invented. Complete source fingerprints remain in the approved design. Local full tool outputs and execution-start protected-byte inventory are retained in ignored execution/archive records, not published private session exports.

## Static source parity review

The conversions preserve the original procedural numbering and retained standing-rule/pitfall lists. Target links below locate actual converted files; this table is source review, not model scoring.

| Hermes source contract | Claude target | Static adaptation/limit |
| --- | --- | --- |
| Academic procedure 1, constraints and reported exceptions | [Academic procedures](../claude-code-skills/skills/academic-assignment-support/SKILL.md#procedure), item 1 | Applicable instructions/current brief, diagrams, scoped exception reconciliation and uncertain tutor corrections retained; explicit memory target discovery replaces Hermes profile path. |
| Academic procedure 2, assessment permissions | Same, item 2 and Standing Rules | Learner prose/reflective content remains learner-owned; reusable repository not an assignment. |
| Academic procedure 3, bounded revisions/evidence | Same, item 3 | First-draft scope, mock placeholders, passage-specific follow-up, pending/resolved evidence, literal identity/configuration and remote authentication limits retained. |
| Academic procedure 4, research | Same, item 4 | Primary-source URLs/claim ledger replaces unavailable citation skill; WebFetch summary is not verbatim evidence. |
| Academic procedure 5, requested support artifacts | Same, item 5 | Durable notes and deferred DOCX, prior procedure not prior prose, learner-answer prompts, byte-restorable insertion, resolved image links retained. |
| Academic procedure 6, disclosure | Same, item 6 and template | Actual assistance only; no disclosure/report write in review-only scope, no invented learner approval/submission. |
| Academic procedure 7, exact-scope edits | Same, item 7 | Reread redirected target; preserve commands/comments/prose/originals; chronology/scan/layout changes bounded; export route qualification and DOCX round-trip limits explicit. |
| Academic standing rules/pitfalls | Same, Standing Rules and Pitfalls | All original technical/evidence pitfalls retained; no assessed narrative or expanded directory scope. |
| Quoted course policy and original-learner context | [Standing rules](../claude-code-skills/skills/academic-assignment-support/references/standing-ai-use-rules.md) | Quotation preserved verbatim; original-learner clarification not generalized; surrounding harness wording adapted only. |
| Honest AI-use template | [Disclosure template](../claude-code-skills/skills/academic-assignment-support/templates/AI-DISCLAIMER.md) | Actual tool/material/assistance/edit/artifact/verification slots retained. |
| Evidence audit procedures 1–5 | [Audit](../claude-code-skills/skills/assessment-evidence-audit/SKILL.md#procedure) | Current brief/report inventory, physical dimensions, shown/missing/conflicts/not-checkable ledger, actionable gaps and exact current evidence retained. Native reads/crops/conditional parsers replace Hermes tools. |
| Directory/file/recursive/share semantics | [Filesystem/share reference](../claude-code-skills/skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md) | Complete interpretation text retained; no lab commands executed or child/mount verification invented. |
| Export verifier procedures 1–5 | [Export verifier](../claude-code-skills/skills/assignment-export-verification/SKILL.md#procedure) | Sync-only scope; source-fixed/export-stale; raw HTML/Markdown paths; all figure placements; dimensions; viewer/renderer comparison; authorized repair; intended-exporter recheck retained. |
| Conditional native document methods | [Document reference](../claude-code-skills/skills/assignment-export-verification/references/document-inspection.md) | PDF ranges/coverage/crops, optional PyMuPDF, DOCX rich-content versus package/renderer checks and exporter-specific limits self-contained. No dependency or generic document skill assumed. |
| Cleanup procedures 1–5 and pitfalls | [Cleanup](../claude-code-skills/skills/completed-assignment-cleanup/SKILL.md#procedure) | Learner-confirmed completion, essentials, protected originals, collision-free unchanged-byte moves, index/context/disclosure scope, hash/readability recheck and no receipt claim; explicit user invocation. |

Static case walkthroughs C01–C16 check instruction coverage only: reusable-tool scope, narrow course exceptions, read-only redirects, durable short notes/deferred DOCX, byte-restorable prompts, scan collisions/index/hashes, directory/share limits, stale export/sync scope, figures/HTML/repeat placements, partial PDF/missing helper, rich DOCX/rendering limits, viewer discrepancies, exact memory destination, protected cleanup, bounded partial-install rollback, and denied/installed-resource/tool limits all have target guidance. This is not a count of successful agent decisions or executed document checks.

## Scope and publication rulings

- Work remains uncommitted in the requested branch. A separate worktree was not created because the approved plan explicitly chose this checkout and required preservation of existing work.
- Ignored ledger/evidence is retained, not deleted, because there are no authorized commits to preserve it elsewhere. Hash-verified snapshots protect every existing-file edit.
- Behavioral evaluation and target-runtime calls remain behind their separate permission gate. We do not substitute a structural absent-file failure for a behavioral baseline failure.
- Repository instructions name `User19576/hermes-agent-college-skills`; observed origin is `User19576/ai-agent-college-skills`. No redirect or publication was inferred and neither identifier was silently normalized. Remote install commands remain future examples pending exact source/revision verification.
- A copied LICENSE initially lacked its terminal newline because the text reader omits that terminator. The byte-equality test caught it; exact license bytes were restored before the package gate passed.
- Literal Markdown example syntax is excluded from navigable-resource checks; real resource links remain checked for existence and skill-local containment. Regression test observed RED then GREEN.

## Independent review and resolved minors

The read-only reviewer inspected all 23 inventory files, the four Hermes skills and their three source support files, plan/spec and execution ledger. It independently ran the 16-test suite, structural checker, both strict validators, whitespace/link checks and execution-start hash comparison. No repository write, installation or model-backed Claude session was performed by the review. The parent reread the relevant checker/manifests and reran the ordinary validation commands; it did not claim a separate mutation-probe execution after unattended arbitrary Python was blocked.

The original review identified two minor checker gaps, initially deferred and later explicitly authorized for repair:

1. **Dependency declarations — fixed.** A shared forbidden-component list now rejects the presence of `dependencies` in both plugin manifests and catalog entries, including empty/null declarations. Negative tests for both locations failed before the fix and passed afterward. The shipped manifests themselves remain unchanged and contain no dependencies.
2. **Sibling namespaces and installed-resource declarations — fixed.** The checker now rejects wrong or missing namespaces on explicit inline bundled-skill identifiers, unknown identifiers under `college-skills:`, and missing `${CLAUDE_SKILL_DIR}` declarations in the instruction body of each resource-bearing skill. Negative tests cover all four known skill identifiers, unqualified command/name forms, unknown bundled names and all three resource-bearing skills; valid namespaced references and unrelated colon tokens remain accepted. These narrow source-convention checks do not interpret arbitrary natural language, prove semantic instructions are obeyed, or exercise installed-resource resolution. Actual runtime resolution remains separately untested.

The original execution stopped with these items deferred; the user later requested these fixes while their own Claude Code review was unavailable. The follow-up changed the checker, its synthetic tests and status records only, not the skills, manifests, install procedure or root CLAUDE.md. The expanded fixture suite has 23 passing tests. No second independent review or runtime session was performed. All seven categories the reviewer declined to exercise retain their original unverified gates: model decisions/improvement; plugin/invocation/resource/tool runtime; actual edit/move preservation; PDF/DOCX/render/export/viewer behavior; persistent lifecycle/scopes/shared-state behavior; authentication/remote publication; and coursework/submission outcomes. Source review is not evidence that these ran.

## Remaining gates

See [runtime checklist](claude-code-runtime-checklist.md) for individual R01–R07 subchecks and [case contracts](claude-code-adaptation-cases.md) for C01–C16. Permission and real outputs are needed before model-backed loading, sibling/resource access, exact PDF/DOCX/exporter behavior or persistent install/update/rollback can pass. Root CLAUDE.md remains user-owned; implementation does not edit it.

## Current-status addendum: 2026-12-16

This addendum supersedes older pending-review and source-identifier statements without rewriting those checkpoints. Current status is **source implementation and local packaging checked; target-runtime qualification and publication unverified**. This describes the evidence available, not an accepted source-only full-support release boundary.

### User-supplied Claude Code review

The user supplied a review attributed to Claude Code using **Sonnet 5.5**. The report found no source blockers and considered the named tools, frontmatter, manifests and installation command forms valid. It explicitly reported no file writes and no rerun of `claude plugin validate` by the reviewer or its agent. The model identity and review execution are user-supplied provenance, not independently verified session metadata. This is a source review, not a plugin-loading, installation, behavioral-decision or document-workflow test.

Disposition of the supplied findings:

- **Repository slug resolved in active files:** the user approved `User19576/ai-agent-college-skills`, matching the observed origin. Active installation URLs, plugin `homepage`/`repository`, repository guidance and the synthetic test fixture now use that identifier. Historical records and the user-owned root `CLAUDE.md` retain earlier wording where applicable. No redirect, remote catalog availability or publication was inferred.
- **Trigger descriptions expanded:** the three auto-invoked skills now mention assignment briefs/coursework drafts/AI-use rules, screenshot/report/practical evidence audits, and PDF/DOCX stale-text/image/layout/source discrepancies respectively. Only their description fields changed; procedure bodies and `metadata.source-version` were preserved. More explicit trigger wording is not evidence that automatic invocation improved; that remains untested. Cleanup remains explicitly user-invoked.
- **Not defects:** source-version values reflect each Hermes source rather than the plugin release version; optional reading of a supplied `HERMES.md` is intentional. In-session installation examples and a directory-listing icon remain optional polish, not own-marketplace packaging requirements.
- **Earlier independent-review checker gaps resolved:** dependency declarations are rejected in manifest/catalog entries, explicit sibling namespaces/identifiers are checked, and resource-bearing skill instructions must declare `${CLAUDE_SKILL_DIR}`. These are narrow structural checks, not proof of semantic compliance or runtime resource resolution.

### Local verification, separate from the supplied review

On 2026-12-16 UTC, Hermes reran the following against the working-tree bundle with Claude Code `2.1.339`:

```sh
python -m unittest discover -s validation -p test_claude_code_bundle.py -v
python validation/check_claude_code_bundle.py --scope all
claude plugin validate --strict ./claude-code-skills
claude plugin validate --strict .
git diff --check
```

Observed results: **23 tests passed**, full structural contract passed, both strict validators exited successfully, and tracked whitespace checks passed. The validator's separate directory-icon warning and one-step-install advice did not change its validation verdict. Full outputs are retained in ignored archive evidence; these deterministic commands did not start a Claude model session, register a marketplace or install a plugin. Documentation-link and protected-file checks accompany the status update; they do not qualify runtime behavior.

### What remains unverified

- Fresh-context decision evaluation and R01–R03: temporary plugin loading, all four invocations, sibling/resource access from another CWD, trigger selection, denied-tool/read behavior, assessment/edit boundaries and actual preservation behavior.
- R04–R06: representative PDF/image/DOCX coverage and rich content, real office rendering, exact intended exporters, physical figure measurements, stale exports and viewer discrepancies.
- R07: cleanup fixture bytes/collisions/protected originals, plus separately approved persistent registration/install/update/removal, exact installed support-file bytes and preservation of unrelated/shared state.
- Exact remote publication of this catalog/plugin revision. Active URL consistency does not establish a successful remote installation. Commit/push/merge remain separately authorized operations; pre-existing OpenClaw changes must not be included accidentally.

The highest-value proposed next step is a separately approved temporary-plugin smoke test on disposable fixtures, not real coursework. Root `CLAUDE.md` remains the user's follow-up through their chosen Claude Code initialization workflow; this documentation update does not edit it or run that workflow. No runtime gate is marked passed by this addendum.

## Documentation corrections: 2026-12-17

The user reported completing the root `CLAUDE.md` update and compressing root Markdown with Caveman Compress in Claude Code. A read-only comparison of the seven public root docs against matching pre-compression archive and compressor backups found the fenced blocks, inline-code payloads, URLs and headings intact. The updated contributor guidance now describes the three skill trees and real checker commands. Root `CLAUDE.md` initialization is complete, not pending; future edits still require scoped authorization and preservation.

Two wording issues existed in the post-initialization file before compression. The live backup rule was already corrected to **any existing project file** when this follow-up began; it was retained, including the exception for genuinely new files. The remaining installation summary was corrected: Hermes installs directly from GitHub without cloning; OpenClaw obtains the reviewed checkout after approval and installs local directories; Claude Code uses the scoped plugin/marketplace route, with temporary plugin loading kept distinct. Active root status notes now record the completed user update rather than requesting initialization again. Historical checkpoints above remain preserved.

The ignore-file inspection found `/SUGGESTIONS.md` had been replaced by `/.superpowers/`, exposing the private review file in untracked status. Protection for `/SUGGESTIONS.md` was restored without removing the user's new rule or reading that private file. Observed Python bytecode/cache artifacts are now ignored through `__pycache__/`, `*.pyc` and `*.pyo`. The repo-local `/.claude/settings.local.json` is also excluded, matching the documented private local-settings destination. Shared `.claude/settings.json`, source skills, plugin/marketplace manifests and validation code remain eligible for versioning. These changes do not delete files or remove tracked files from the index; ignore rules are not retroactive untracking.

This documentation/ignore follow-up does not qualify plugin loading, automatic skill selection, installed-resource access, preservation behavior, document/exporter operation or persistent installation. R01–R07, real decision evaluation and exact remote publication remain unverified and require their own approval/evidence. No model session, installation, initialization, commit or push is implied by these corrections.
