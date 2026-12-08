# AI Agent College Skills

Four agent-created skills for Hermes, plus separate OpenClaw adaptations, grew out of my Cork College of FET assignments. Classmates might find them useful, but they reflect my briefs and how I work. This repository is not assessed work; assignment AI-use rules apply when using the skills on coursework, not when developing the repository. Check your own brief and instructor directions.

### A dedicated agent profile is strongly recommended if you plan to use your choice of agent for other purposes

## Included skills

- [`academic-assignment-support`](skills/academic-assignment-support/SKILL.md) helps review briefs and drafts while keeping assessed writing with the learner. It includes a course-specific rules reference and an AI-use disclosure template.
- [`completed-assignment-cleanup`](skills/completed-assignment-cleanup/SKILL.md) helps archive old drafts without changing the submitted file or original evidence.
- [`assessment-evidence-audit`](skills/assessment-evidence-audit/SKILL.md) maps brief requirements to visible evidence in the current report and flags gaps without inventing proof. Its [filesystem and share evidence reference](skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md) distinguishes command scope, permission modes, recursive changes, and mount evidence.
- [`assignment-export-verification`](skills/assignment-export-verification/SKILL.md) compares an editable report with its PDF/DOCX export and checks images and page layout.

These are copies of skills from my own Hermes setup, not official Hermes skills. [Design principles](DESIGN_PRINCIPLES.md) explains the choices behind them.

## Development approach

Hermes comes first: develop and review skills and improvements in `skills/` before adapting them for OpenClaw. OpenClaw equivalents follow once the corresponding Hermes work is ready; they are not developed in parallel by default or required to complete the Hermes phase. Existing `openclaw-skills/` copies may therefore lag behind Hermes. Deferred adaptations are tracked in [TODO.md](TODO.md). Each adaptation still needs OpenClaw-specific tool and runtime checks; a ready Hermes skill does not prove OpenClaw support.

The Hermes guidance covers bounded revision feedback, durable research-review notes, reversible evidence organisation, and scoped source/export checks. Markdown/PDF text extraction, HTML image paths, PDF image placements, and exporter-specific pagination are inspection methods, not blanket compatibility claims. The documented procedures still need exercising on the exact documents and available tools before reporting a successful export, filesystem/share test, or installation.

## Hermes installation

### Manual installation

Use Hermes' GitHub installer rather than copying folders. It records each skill's source so Hermes can check for updates later. You do not need a clone, ZIP download, or third-party tap.

#### Fresh installation

1. Read the four skills linked above. [`standing-ai-use-rules.md`](skills/academic-assignment-support/references/standing-ai-use-rules.md) quotes a brief from my course and includes a clarification reported by one learner. Even if you're in the same course, check your own current brief and instructor directions.
2. Choose the target Hermes profile and check for same-named installed skills. If a skill already exists, do not treat this as a fresh install; follow [Existing Hermes installations](#existing-hermes-installations) below. If you previously copied these skills into place, follow [Migrating old folder copies](#migrating-old-folder-copies) first.
3. Run these commands in a terminal for the default profile. For a named profile, replace each `hermes skills install` with `hermes -p NAME skills install`, using its real profile name. Review each security scan and confirm only if you accept the source and any warnings. Do not use `--force` to bypass a blocked scan. Check that each command reports `Installed:`; a cancelled prompt is not a successful installation.

   ```sh
   hermes skills install User19576/ai-agent-college-skills/skills/academic-assignment-support
   hermes skills install User19576/ai-agent-college-skills/skills/completed-assignment-cleanup
   hermes skills install User19576/ai-agent-college-skills/skills/assessment-evidence-audit
   hermes skills install User19576/ai-agent-college-skills/skills/assignment-export-verification
   ```

4. Run `hermes skills list --source hub --enabled-only` (or `hermes -p NAME skills list --source hub --enabled-only`). Confirm all four names and inspect their installed directories for `SKILL.md` and any source `references/` or `templates/` folders. Start a new chat in that profile and check `/skills` to confirm discovery there.

This installs only the four skills. It does not change `SOUL.md`, `memories/USER.md`, or `memories/MEMORY.md`. If you want to consider separate profile changes, see the optional [coursework profile suggestions](installation/PROFILE_SUGGESTIONS.md). They are not intended to copy my personal details into your profile. See the [Hermes skills guide](https://hermes-agent.nousresearch.com/docs/guides/work-with-skills) for more on loading skills.

#### Existing Hermes installations

First identify each skill's source and compare its complete directory with the reviewed source, including local edits and supporting files. Back up the entire directory outside every configured skill folder before changing it. Keep the backup until the replacement passes verification.

- **Hub-tracked, unchanged:** use `hermes skills check NAME` and `hermes skills update NAME` for that skill only. Review the check result; do not reinstall it. A repeated install may report already installed without updating it.
- **Hub-tracked, locally changed:** normal updates skip local edits. Review the diff and retain wanted changes. To restore upstream over local edits, first back up the complete directory, then obtain explicit approval for that overwrite and use `hermes skills update NAME --force` for that skill only. `--force` is not a routine update or a way to bypass a blocked install scan.
- **Copied folder without hub provenance:** compare and back up the whole folder, then move it outside all active skill discovery paths. Install from GitHub using the fresh-install commands above, with the regular security scan. Keep local edits in backup; reapply only reviewed edits after installation, knowing Hermes will then treat the skill as locally modified.
- **Approved replacement:** preview exact source, destination, local edits, backup, and recovery plan before changing anything. Do not remove or overwrite a conflicting skill until that plan is approved. After replacement, verify every installed file and any hub provenance. If an install or update fails partway, preserve the partial directory separately, restore the complete backup, then verify the restored skill is discoverable. Do not delete backups as cleanup.

Do not run an all-skills update to change only this collection. Use the skill name and selected profile on every check/update command.

#### Migrating old folder copies

Skills copied from a ZIP or clone do not have a registered update source. To migrate those copies:

1. Locate the four college skill directories in the target profile. Compare their contents with this repository, including any `references/` and `templates/` folders, and identify local edits you want to keep.
2. Move only those old copied directories to a unique backup location outside all configured skill folders. Keep the complete backups; do not delete them.
3. Run the four GitHub installer commands above for that same profile, then verify the installation as described in step 4. If installation fails, preserve any partial result separately before restoring the affected old directories from backup. Restoring folder copies does not register them for updates.

Keep local edits in the backup until you decide whether to reapply them. Reapplying edits makes the installed skill locally modified, so Hermes will skip it during normal updates.

### Updating Hermes skills

Both the manual commands above and the agent-assisted installer below record the GitHub source. Updates are explicit, not automatic. Back up installed skills before updating and review the check results first.

These commands check and update **all hub-installed skills in the selected profile**, including unrelated skills:

```sh
hermes skills check
hermes skills update
```

To limit the operation to one college skill, include its name:

```sh
hermes skills check academic-assignment-support
hermes skills update academic-assignment-support
```

Repeat with the other college skill names if you want to update only this collection. For a named profile, replace `NAME` with its real profile name:

```sh
hermes -p NAME skills check
hermes -p NAME skills update
```

Those commands also cover all hub-installed skills in that profile. Append a skill name to target only that skill, for example `hermes -p NAME skills update academic-assignment-support`.

Hermes skips locally edited skills by default; compare those edits with upstream rather than using `--force` as routine maintenance. Review the update result, verify the installed files, and check the skills in a new chat. See the [Hermes update lifecycle](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills#update-lifecycle).

### Install via Hermes prompt

Paste this once into Hermes. It will ask which optional [profile suggestions](installation/PROFILE_SUGGESTIONS.md) you want, gather only the identifiers you choose to save, and show one combined plan. After typed approval, it will install, apply approved profile changes, and verify them. You can choose skills only. After verification, it links the optional [Caveman skills](#optional-caveman-skills) for you to explore and install manually using the upstream instructions. Caveman installation is not part of this prompt or approval.

```text
Install academic-assignment-support, completed-assignment-cleanup, assessment-evidence-audit, and assignment-export-verification directly from https://github.com/User19576/hermes-agent-college-skills into my Hermes profile; no clone. Read installation/FOR_HERMES.md and installation/PROFILE_SUGGESTIONS.md there. In this setup, use clarify (or equivalent) to ask which optional SOUL.md, USER.md, MEMORY.md changes I want; offer skills-only. Ask exact identifiers only if I choose to save them; infer none, write no placeholders. If questions time out or the tool is unavailable, ask in chat and wait; never assume skills-only. Preview one exact plan and the observed LOW scan warning. Wait for the guide's typed approval before any installation or profile write. Then complete and verify all approved changes without a second installation request. Only after verification, briefly recommend optional Caveman skills by linking https://github.com/JuliusBrussee/caveman and its current installation instructions at https://github.com/JuliusBrussee/caveman/blob/main/INSTALL.md. Direct me to the manual skills-only route for my chosen agent, not Caveman services or runtime setup. Do not offer to install Caveman, ask installation-selection questions, or supply a Caveman installation prompt; this workflow ends with the recommendation and links.
```

## OpenClaw installation

Use the separate [`openclaw-skills/`](openclaw-skills/) copies, **not** the Hermes `skills/` folders. They name OpenClaw's tools; see the [docs-and-source tool map](installation/OPENCLAW_TOOLS.md). OpenClaw [installs local skill directories](https://docs.openclaw.ai/cli/skills) into an agent workspace by default, not all agents' shared skills.

### Manual installation

1. Get the repository from GitHub with **Code → Download ZIP** and extract it, or run `git clone https://github.com/User19576/hermes-agent-college-skills.git`. Open a terminal in the extracted repository root.
2. Read the four `SKILL.md` files under [`openclaw-skills/`](openclaw-skills/) and the academic skill's [rules reference](openclaw-skills/academic-assignment-support/references/standing-ai-use-rules.md). The reference describes one learner's brief and reported clarification, not your own course rules. Confirm the target OpenClaw agent ID and its configured workspace. Classify each existing skill and use [Existing OpenClaw installations](#existing-openclaw-installations) instead of fresh-install steps for conflicts. Confirm that the CLI's install destination and the selected Gateway's inventory refer to that same agent and workspace. A local install does not deploy files to a remote Gateway; stop if those targets differ.
3. From the repository root, run the commands below, replacing `ID` with the confirmed agent ID in **every** command, including for the default agent. Without `--agent ID`, OpenClaw can infer another agent from the current directory before falling back to the default. Do not use `--global` unless you deliberately want all agents using that OpenClaw state to see the skills.

   ```sh
   openclaw skills install ./openclaw-skills/academic-assignment-support --agent ID
   openclaw skills install ./openclaw-skills/completed-assignment-cleanup --agent ID
   openclaw skills install ./openclaw-skills/assessment-evidence-audit --agent ID
   openclaw skills install ./openclaw-skills/assignment-export-verification --agent ID
   ```

4. Run `openclaw skills list --agent ID --json` and `openclaw skills check --agent ID --json` with the same confirmed ID. Compare the list's `workspaceDir` with the install workspace. For each of the four names, run `openclaw skills info NAME --agent ID --json` and compare its `filePath` with the installed `SKILL.md` path; matching names alone do not prove the Gateway sees those copies. If the Gateway is unavailable or the inventory source cannot be established, report that verification as blocked; a local fallback is not a verified Gateway inventory. Confirm all four skills are visible and the academic skill's `references/` and `templates/` were copied. Start a new session if its skill list has not refreshed.

These copies keep the coursework boundaries but use OpenClaw tool names. `read` does not parse binary DOCX; PDF page limits, converter availability, tool policy, and actual rendering still need checking. No OpenClaw runtime was available here to test them end to end. This manual route changes no identity or memory files.

### Existing OpenClaw installations

OpenClaw has no update command for local-directory installs. Treat a reviewed source refresh as an approved replacement, not an in-place update. Before acting, compare the complete installed folder with the new source, preserve all local changes, back up the full skill directory outside the workspace's active skill paths, and obtain explicit approval for that skill's replacement. The CLI refuses an existing destination unless `--force` is supplied; do not use `--force` as a generic fix or to bypass an install-policy block.

After approval, move the conflicting directory to its unique backup location, then install the reviewed local directory with the same `--agent ID` command shown above, without `--force`. Keep the backup until `list`, `info`, and `check` confirm the correct workspace, `SKILL.md` path, visibility, and complete supporting files. For an interrupted or failed replacement, preserve any partial install separately, restore the original complete directory from backup, and verify it. Stop after a failure; do not continue with other skills or profile edits. Repeat only for skills included in the approved plan. A ZIP/clone copy that has never been installed is a fresh install, not an update.

### Install via OpenClaw prompt

For an approval-gated agent install, use [the OpenClaw guide](installation/FOR_OPENCLAW.md). It asks which optional `SOUL.md`, `USER.md`, and `MEMORY.md` additions you want before showing one combined, file-by-file plan. You can choose skills only. OpenClaw uses workspace-root files; on a supported multi-user Gateway, personal `USER.md` has a separate authenticated destination. The guide does not change Hermes profile files:

```text
Install the four OpenClaw-native college skills from openclaw-skills/ in https://github.com/User19576/hermes-agent-college-skills for my selected OpenClaw agent. Read installation/FOR_OPENCLAW.md and installation/OPENCLAW_TOOLS.md there first. Identify my agent, workspace, and whether its USER.md is shared or personal. Ask which optional SOUL.md, USER.md, and MEMORY.md additions I want; offer skills-only. Ask exact identifiers only if I choose to save them, and never write placeholders or someone else's details. Show one combined plan with exact target diffs or no change; wait for APPROVE OPENCLAW COLLEGE SKILLS INSTALL before cloning, installing, or changing any profile file. Then verify all approved changes without treating the approval as consent for anything else.
```

## Related skills — for Hermes

Hermes normally bundles these five skills, so you usually don't need to install them. A profile can disable or omit them; check `hermes skills list --source builtin --enabled-only` if one is missing. `humanizer` started as a third-party skill and was ported into Hermes.

- Nous Research: [`pdf`](https://github.com/NousResearch/hermes-agent/tree/main/skills/productivity/pdf) for briefs and exports; [`docx`](https://github.com/NousResearch/hermes-agent/tree/main/skills/productivity/docx) for Word reports.
- Co-authored: [`obsidian`](https://github.com/NousResearch/hermes-agent/tree/main/skills/note-taking/obsidian) for the assignment tracker (Teknium and Hermes Agent); [`grounded-citations`](https://github.com/NousResearch/hermes-agent/tree/main/skills/research/grounded-citations) for source-backed research (Hermes Agent and Teknium).
- Third-party origin: [`humanizer`](https://github.com/blader/humanizer) for wording edits. It is [listed on skills.sh](https://www.skills.sh/blader/humanizer/humanizer) and linked here, not copied into this repository.

This list shows related tools, not a count of past skill uses. The skills in this repository use the [MIT License](LICENSE). The related skills above keep their own licenses.

### Optional Caveman skills

The [Caveman repository](https://github.com/JuliusBrussee/caveman) includes skills for shorter replies and coding workflows. They are third-party skills, not included with standard Hermes installs or this repository's four college skills. You do not need them to use the college skills, but they are recommended for reduced costs and shorter answers.

For reply style, [`caveman`](https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman/SKILL.md) aims to remove filler while keeping technical detail. [`ultracave`](https://github.com/JuliusBrussee/caveman/blob/main/skills/ultracave/SKILL.md) uses shorter fragments; [`megacave`](https://github.com/JuliusBrussee/caveman/blob/main/skills/megacave/SKILL.md) uses Classical Chinese. These are separate skills: installing `caveman` alone does not install the other modes. Workflow skills such as [`investigate-first`](https://github.com/JuliusBrussee/caveman/blob/main/skills/investigate-first/SKILL.md) and [`verify-and-stop`](https://github.com/JuliusBrussee/caveman/blob/main/skills/verify-and-stop/SKILL.md) guide diagnosis and focused verification.

This recommendation is for **skills only**, selected from the current upstream source without a required connection to Caveman Cloud services. I personally don't recommend using said Caveman services, at least not on the free plan. The skills still use your agent's model and tools; a hosted model is not offline. Some skills need scripts, model APIs, a local CLI, or host-specific features. Skills requiring a Caveman service are omitted from the offer, without suggestions to install them later.

#### Manual installation

Visit the [Caveman repository](https://github.com/JuliusBrussee/caveman) and follow its current [installation instructions](https://github.com/JuliusBrussee/caveman/blob/main/INSTALL.md). Choose the skills-only route and the instructions for your agent, rather than the full runtime or service setup. This repository does not provide a prompt for Hermes or another agent to install Caveman for you.