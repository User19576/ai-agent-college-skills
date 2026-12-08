# Completed to-dos

## Existing skill installations

- README and both agent guides now distinguish fresh installs, normal updates, folder-copy migration, and approved replacement. Hermes hub-tracked skills use per-skill check/update; locally changed hub skills are skipped unless an exact overwrite receives approval and `update --force`. Folder copies migrate only after complete backup and review.
- OpenClaw local-directory installs have no update command and refuse an occupied destination without explicit overwrite. The documented replacement path requires exact approval, full backup and local-diff review, moving the old directory outside active discovery, then a normal scanned install without `--force`. Failure guidance preserves partial results and supports restoration.
- Source checks: current Hermes Skills System docs distinguish update from direct install and state that changed hub skills are skipped by default; local CLI help confirms `update --force` and that install `--force` means install despite blocked scan. OpenClaw docs at `d238c0e5ce710a91f1376fad00b506b60ced830b` say local installs fail on existing destinations, `--force` overwrites them, and `update` only handles ClawHub-tracked skills. No installation, update, rollback, Gateway, or document workflow was run; those tests remain pending in [TODO.md](TODO.md).

## Installation targeting and complete-bundle review

- OpenClaw manual and agent-assisted instructions now require the confirmed `--agent ID` for every install/list/check command, including the default agent. Both routes require matching install destinations with the selected Gateway's agent/workspace and distinguish local fallback inventory from Gateway verification.
- The Hermes agent guide now requires recursive inspection of every selected bundle at one recorded commit SHA, per-file manifests, and renewed review if source changes. It explicitly includes the evidence-audit reference and compares installed files before any profile edits.
- Source check: OpenClaw [CLI documentation](https://github.com/openclaw/openclaw/blob/d238c0e5ce710a91f1376fad00b506b60ced830b/docs/cli/skills.md) and [workspace resolution / Gateway inventory implementation](https://github.com/openclaw/openclaw/blob/d238c0e5ce710a91f1376fad00b506b60ced830b/src/cli/skills-cli.ts#L148-L192) confirm explicit-agent precedence and the separate inventory path. Hermes [Skills System documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) and the local bundle inventory informed the review procedure. These are documentation/source checks, not executed installations or document workflows. Existing-install handling and approved disposable-target tests remain in [TODO.md](TODO.md).

## Optional SOUL, MEMORY and USER guidance

- Offer optional `SOUL.md`, `MEMORY.md` (or an approved memory provider), and `USER.md` examples. Let the user choose which entries to save; ask for and confirm identifiers before previewing completed text. Never write unconfirmed details, raw placeholders, or another learner's identifiers.
- Provide scoped `SOUL.md` guidance: read the current coursework brief first, preserve learner authorship, distinguish reported exceptions from verified instructions, review from evidence, and protect originals.
- Provide a `MEMORY.md` example for non-submittable drafting scaffolds, accurate `AI-DISCLAIMER.md` records, and preservation of completed assignment sources and evidence.
- Provide optional `USER.md` preference examples for concise feedback, learner-written assessed prose, authorized edits, accurate AI-use records, and Obsidian completion markers.

Implemented in [optional profile guidance](installation/PROFILE_SUGGESTIONS.md) and [the approval-gated installation guide](installation/FOR_HERMES.md). The optional identity example retains `[FULL_NAME]` and uses `[COURSE]`. For a confirmed Network Administration learner, the agent strongly recommends but never requires saving `[STUDENT_NUMBER]`; use in coursework still depends on the current brief.

## Manual Caveman recommendation

- Preserve the user's Caveman recommendation and skill examples in [README.md](README.md), with a manual installation option linking the [upstream repository](https://github.com/JuliusBrussee/caveman) and its [current installation instructions](https://github.com/JuliusBrussee/caveman/blob/main/INSTALL.md).
- After verifying the four college skills, Hermes recommends those links only. The user chooses the skills-only instructions for their agent and installs independently; there is no Caveman installation prompt, selection/approval workflow, or runtime/service setup in this repository's active instructions.
- The earlier agent-assisted guide is archived, not deleted without preservation. Its planned OpenClaw counterpart is superseded by the manual-only decision. This is a documentation change, not an exercised installation or an offline-operation guarantee.

Implemented in [README.md](README.md) and [the Hermes college installation guide](installation/FOR_HERMES.md); reviewed and approved by the user. Caveman documentation work is complete. Earlier direct-install commands and agent-assisted Caveman plans are superseded; originals remain in `archive/` snapshots.

## OpenClaw installation route

- Added workspace-scoped manual and approval-gated OpenClaw installation instructions in [README.md](README.md) and [the OpenClaw guide](installation/FOR_OPENCLAW.md). The route now installs separate [OpenClaw-native copies](openclaw-skills/academic-assignment-support/SKILL.md), with tool names checked against [OpenClaw docs and source](installation/OPENCLAW_TOOLS.md). The earlier direct-Hermes-copy route is superseded. No OpenClaw runtime was available for an end-to-end check.
- Considered OpenCode, Pi, Claude Code, and other agents; defer install instructions and compatibility claims until their supported skill paths, tooling, and behavior are checked separately.
