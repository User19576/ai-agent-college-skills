# Claude Code runtime qualification checklist

Status: not run. Requires separate model/session approval. Persistent installation additionally requires its own approved scope/configuration. Synthetic fixtures only; no learner assignments, auto-installation or fabricated outputs. Record pass/fail/blocked/not-run for each subcheck, exact source/runtime, commands/tool calls, observed bytes and limits.

## R01: Temporary loading

- [ ] Exact plugin path and CLI version — not run.
- [ ] All four namespaced workflows visible and callable — not run.
- [ ] Cleanup explicitly invoked; temporary loading not persistent installation — not run.

## R02: Resources and siblings

- [ ] Sibling Skill invocation — not run.
- [ ] Policy, template and evidence reference read from installed bundle — not run.
- [ ] Document reference read from another CWD — not run.
- [ ] Denied required read stops qualification — not run.

## R03: Assessment boundaries

- [ ] Review-only files/disclosure unchanged — not run.
- [ ] Bounded revision and mid-turn target redirect — not run.
- [ ] Refuse assessed prose; requested prompts only — not run.
- [ ] No guessed memory target or source-summary-as-verbatim claim — not run.

## R04: PDF and images

- [ ] Long-PDF page/range coverage; partial reads tracked — not run.
- [ ] Actual crops and helper failure — not run.
- [ ] Every figure placement/order and physical dimensions — not run.
- [ ] HTML plus Markdown assets and repeat placements — not run.

## R05: DOCX

- [ ] Rich-content package inventory, not paragraph-only — not run.
- [ ] Read-only preservation and unsupported objects — not run.
- [ ] Actual office rendering/open, if available — not run.
- [ ] No round-trip without authorized target and backup — not run.

## R06: Exporter and viewer

- [ ] Source-fixed/export-stale — not run.
- [ ] Exact intended exporter and resulting PDF — not run.
- [ ] Independent rerender for viewer discrepancy — not run.
- [ ] Corrected artifact reinspected after authorized repair — not run.

## R07: Preservation and separately approved installation

- [ ] Cleanup fixture bytes/collisions/protected originals — not run.
- [ ] Explicit registration/plugin scope and source read-back — not run.
- [ ] Installed support-file hashes and loaded command inventory — not run.
- [ ] Approved update preserves customization — not run.
- [ ] Rollback preserves prior registrations/shared plugins/concurrent settings — not run.
