# To-do

## Installation instructions

- [x] Require the confirmed `--agent ID` on every OpenClaw install/list/check command in `README.md` and `installation/FOR_OPENCLAW.md`, including the default agent. Document matching the install destination with the selected Gateway's agent/workspace and distinguishing local fallback inventory. Documentation and upstream source checked; actual target verification remains in the runtime item below.
- [x] Define existing-install handling for both agents in the manual instructions and agent guides. Separate fresh installation, normal updates, folder-copy migration, and approved replacement. Document full backups, local-edit review, agent-specific update behavior, approval gates, rollback and partial failures. Do not use a scan-bypassing `--force` as a generic fix. CLI/source and document checks completed; disposable install tests remain in the runtime item below.
- [x] Update `installation/FOR_HERMES.md` to inspect every selected skill's complete bundle before approval, including `skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md`. Require a reviewed commit SHA, complete manifests, renewed review on source changes, and installed-file comparison before profile edits. Procedure checked against the current bundle inventory; installation remains untested.
- [ ] Verify the revised manual and agent-assisted routes for Hermes and OpenClaw, including fresh installs, existing installations, named targets, supporting-file completeness, and failure recovery. Use explicitly approved disposable targets; keep source/CLI checks distinct from actual installation and document-workflow tests. Do not report unavailable runtime checks as passed.

## Repository hygiene

- [ ] Preserve the local `SUGGESTIONS.md`, then remove it from Git tracking under explicit authorization. It is already tracked and published despite `/SUGGESTIONS.md` in `.gitignore`. Review the published contents and decide whether further action is needed; removing the latest copy does not remove historical versions. Obtain separate approval before any history rewrite. Verify the local copy remains intact and untracked, and read back remote state after any authorized publication.

## OpenClaw adaptations — after Hermes readiness

- Project standard: finish the corresponding Hermes skill work first, then adapt it for OpenClaw as a separate follow-up phase. Do not treat OpenClaw parity as a prerequisite for completing Hermes work.
- Once the current Hermes academic-support, evidence-audit, and export-verification work is ready, adapt its reusable improvements into the corresponding `openclaw-skills/` copies. Include bounded revision feedback, stale-finding reconciliation, research-review stages, scoped cleanup and reversible scan organisation, the filesystem/share reference, version authority, text-extraction limits, HTML image resolution, placement checks, and exporter-gated pagination. Keep OpenClaw-native tools and verify capabilities separately; these Hermes changes have not yet been ported. Source review does not establish document/exporter, filesystem/share, installation, or OpenClaw runtime results.

## OpenClaw document skills

- Revisit porting Hermes `docx` and `pdf` skills to OpenClaw. Inspect scripts, references, dependencies, licensing; adapt Hermes tool names to OpenClaw tools. Compare `pdf` skill with OpenClaw's native `pdf` tool. Verify DOCX parsing and rendering on actual OpenClaw runtime before adding install instructions or claiming support.

See [COMPLETED_TODO.md](COMPLETED_TODO.md) for done work and other deferred agent ports.