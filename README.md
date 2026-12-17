# AI Agent College Skills

Four agent-made skills for Hermes, plus separate OpenClaw and Claude Code ports, from my Cork College of FET assignments. Classmates may find them useful, but they reflect my briefs and how I work. Repo not assessed work; assignment AI-use rules apply when using skills on coursework, not when developing repo. Check your own brief and instructor directions. Claude Code source/packaging checks not yet prove runtime support or published install.

### A dedicated agent profile is strongly recommended if you plan to use your choice of agent for other purposes

## Included skills

- [`academic-assignment-support`](skills/academic-assignment-support/SKILL.md) help review briefs and drafts; keep assessed writing with learner. Has course-specific rules reference and AI-use disclosure template.
- [`completed-assignment-cleanup`](skills/completed-assignment-cleanup/SKILL.md) archive old drafts; submitted file and original evidence untouched.
- [`assessment-evidence-audit`](skills/assessment-evidence-audit/SKILL.md) map brief requirements to visible evidence in current report; flag gaps, no invented proof. Its [filesystem and share evidence reference](skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md) distinguishes command scope, permission modes, recursive changes, mount evidence.
- [`assignment-export-verification`](skills/assignment-export-verification/SKILL.md) compare editable report with PDF/DOCX export; check images and page layout.

These are copies of skills from my own Hermes setup, not official Hermes skills. [Design principles](DESIGN_PRINCIPLES.md) explains choices behind them.

## Development approach

Hermes first: develop and review skills and improvements in `skills/` before adapting for OpenClaw or Claude Code. Target-harness equivalents follow once Hermes work ready; not built in parallel by default, not required to finish Hermes phase. Existing `openclaw-skills/` and `claude-code-skills/skills/` copies may lag Hermes. Deferred adaptations tracked in [TODO.md](TODO.md). Each adaptation needs own native-tool/source/docs review; ready Hermes skill does not prove another harness's runtime support. Actual runtime qualification is separate evidence level, not assumed from port.

Hermes guidance covers bounded revision feedback, durable research-review notes, reversible evidence organisation, scoped source/export checks. Markdown/PDF text extraction, HTML image paths, PDF image placements, exporter-specific pagination are inspection methods, not blanket compatibility claims. Documented procedures still need exercising on exact documents and available tools before reporting successful export, filesystem/share test, or installation.

## Hermes installation

### Manual installation

Use Hermes' GitHub installer, not copying folders. Records each skill's source so Hermes can check updates later. No clone, ZIP download, or third-party tap needed.

#### Fresh installation

1. Read four skills linked above. [`standing-ai-use-rules.md`](skills/academic-assignment-support/references/standing-ai-use-rules.md) quotes brief from my course, includes clarification reported by one learner. Even same course, check your own current brief and instructor directions.
2. Choose target Hermes profile; check same-named installed skills. Back up their complete directories outside profile's skill folders; compare any local edits before replacing. If you previously copied these skills into place, follow [Migrating old folder copies](#migrating-old-folder-copies) first.
3. Run these commands in terminal for default profile. Named profile: replace each `hermes skills install` with `hermes -p NAME skills install`, real profile name. Review each security scan; confirm only if you accept source and any warnings. Do not use `--force` to bypass blocked scan. Check each command reports `Installed:`; cancelled prompt is not successful install.

   ```sh
   hermes skills install User19576/ai-agent-college-skills/skills/academic-assignment-support
   hermes skills install User19576/ai-agent-college-skills/skills/completed-assignment-cleanup
   hermes skills install User19576/ai-agent-college-skills/skills/assessment-evidence-audit
   hermes skills install User19576/ai-agent-college-skills/skills/assignment-export-verification
   ```

4. Run `hermes skills list --source hub --enabled-only` (or `hermes -p NAME skills list --source hub --enabled-only`). Confirm all four names; inspect installed directories for `SKILL.md` and any source `references/` or `templates/` folders. Start new chat in that profile, check `/skills` to confirm discovery there.

Only installs four skills. Does not change `SOUL.md`, `memories/USER.md`, `memories/MEMORY.md`. For optional profile changes, see [coursework profile suggestions](installation/PROFILE_SUGGESTIONS.md). Not meant to copy my personal details into your profile. See [Hermes skills guide](https://hermes-agent.nousresearch.com/docs/guides/work-with-skills) for more on loading skills.

#### Migrating old folder copies

Skills copied from ZIP or clone have no registered update source. To migrate:

1. Locate four college skill directories in target profile. Compare contents with this repo, including any `references/` and `templates/` folders; identify local edits to keep.
2. Move only those old copied directories to unique backup location outside all configured skill folders. Keep complete backups; do not delete.
3. Run four GitHub installer commands above for same profile, verify as in step 4. If install fails, preserve any partial result separately before restoring affected old directories from backup. Restoring folder copies does not register them for updates.

Keep local edits in backup until you decide whether to reapply. Reapplying edits makes installed skill locally modified, so Hermes skips it during normal updates.

### Updating Hermes skills

Manual commands above and agent-assisted installer below both record GitHub source. Updates explicit, not automatic. Back up installed skills before updating; review check results first.

These commands check and update **all hub-installed skills in selected profile**, including unrelated skills:

```sh
hermes skills check
hermes skills update
```

To limit to one college skill, include its name:

```sh
hermes skills check academic-assignment-support
hermes skills update academic-assignment-support
```

Repeat with other college skill names to update only this collection. Named profile: replace `NAME` with real profile name:

```sh
hermes -p NAME skills check
hermes -p NAME skills update
```

Those commands also cover all hub-installed skills in that profile. Append skill name to target only that skill, e.g. `hermes -p NAME skills update academic-assignment-support`.

Hermes skips locally edited skills by default; compare those edits with upstream rather than `--force` as routine maintenance. Review update result, verify installed files, check skills in new chat. See [Hermes update lifecycle](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills#update-lifecycle).

### Install via Hermes prompt

Paste this once into Hermes. It asks which optional [profile suggestions](installation/PROFILE_SUGGESTIONS.md) you want, gathers only identifiers you choose to save, shows one combined plan. After typed approval, installs, applies approved profile changes, verifies. You can choose skills only. After verification, links optional [Caveman skills](#optional-caveman-skills) for you to explore and install manually using upstream instructions. Caveman install not part of this prompt or approval.

```text
Install academic-assignment-support, completed-assignment-cleanup, assessment-evidence-audit, and assignment-export-verification directly from https://github.com/User19576/ai-agent-college-skills into my Hermes profile; no clone. Read installation/FOR_HERMES.md and installation/PROFILE_SUGGESTIONS.md there. In this setup, use clarify (or equivalent) to ask which optional SOUL.md, USER.md, MEMORY.md changes I want; offer skills-only. Ask exact identifiers only if I choose to save them; infer none, write no placeholders. If questions time out or the tool is unavailable, ask in chat and wait; never assume skills-only. Preview one exact plan and the observed LOW scan warning. Wait for the guide's typed approval before any installation or profile write. Then complete and verify all approved changes without a second installation request. Only after verification, briefly recommend optional Caveman skills by linking https://github.com/JuliusBrussee/caveman and its current installation instructions at https://github.com/JuliusBrussee/caveman/blob/main/INSTALL.md. Direct me to the manual skills-only route for my chosen agent, not Caveman services or runtime setup. Do not offer to install Caveman, ask installation-selection questions, or supply a Caveman installation prompt; this workflow ends with the recommendation and links.
```

## OpenClaw installation

Use separate [`openclaw-skills/`](openclaw-skills/) copies, **not** Hermes `skills/` folders. They name OpenClaw tools; see [docs-and-source tool map](installation/OPENCLAW_TOOLS.md). OpenClaw [installs local skill directories](https://docs.openclaw.ai/cli/skills) into agent workspace by default, not all agents' shared skills.

Academic-support, evidence-audit, export-verification copies now carry reusable Hermes improvements: bounded revision feedback, durable research-review notes, scoped cleanup/scan organisation, filesystem/share interpretation, version-aware export checks. Evidence skill includes its [filesystem/share reference](openclaw-skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md); export skill includes [conditional document-inspection methods](openclaw-skills/assignment-export-verification/references/document-inspection.md). No generic document skill, parser, renderer, third-party service installed by these additions. [Decision cases](validation/openclaw-adaptation-cases.md) and [runtime qualification](validation/openclaw-runtime-checklist.md) are separate: reviewed instructions and model responses are not executed OpenClaw/document workflows.

**Validation status: source/docs-validated, runtime-untested.** Install instructions and tool contracts checked against OpenClaw source revision `1b27dd68d0574b47098b6a1b670836795c8749e5` and its docs. No local or remote OpenClaw environment available. Runtime checks deferred, optional future work, not blocker for this adaptation; no successful install or document workflow claimed. See [verification record](validation/openclaw-adaptation-results.md) for scope and limits.

### Manual installation

1. Get repo from GitHub with **Code → Download ZIP** and extract, or run `git clone https://github.com/User19576/ai-agent-college-skills.git`. Open terminal in extracted repo root.
2. Read four `SKILL.md` files under [`openclaw-skills/`](openclaw-skills/) and all supporting files before installing: academic skill's [rules reference](openclaw-skills/academic-assignment-support/references/standing-ai-use-rules.md) and [AI-use record template](openclaw-skills/academic-assignment-support/templates/AI-DISCLAIMER.md), [filesystem/share evidence reference](openclaw-skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md), and [document-inspection reference](openclaw-skills/assignment-export-verification/references/document-inspection.md). Course reference describes one learner's brief and reported clarification, not your rules. Choose target OpenClaw agent; check same-named skills; back those up before replacing anything.
3. Confirm target agent's actual ID and workspace, then replace `ID` in **every** command below with that ID, including default agent. Omitting `--agent` can select workspace from current working directory before falling back to configured default. Do not use `--global` unless you deliberately want all agents using that OpenClaw state to see skills.

   ```sh
   openclaw skills install ./openclaw-skills/academic-assignment-support --agent ID
   openclaw skills install ./openclaw-skills/completed-assignment-cleanup --agent ID
   openclaw skills install ./openclaw-skills/assessment-evidence-audit --agent ID
   openclaw skills install ./openclaw-skills/assignment-export-verification --agent ID
   ```

4. Run `openclaw skills list --agent ID` and `openclaw skills check --agent ID` with same confirmed ID. Distinguish inventory, prerequisite readiness, agent visibility. Read all four installed `SKILL.md` files, academic references/templates, evidence-audit `references/filesystem-and-share-evidence.md` and export-verification `references/document-inspection.md` from actual installed resource locations. Start new session if skill list not refreshed.

These copies keep coursework boundaries but use OpenClaw tool names. `read` does not parse binary DOCX; native PDF analysis not full visual check, fallback can leave text-rich screenshot pages unrendered. Converter availability, tool policy, exact-output rendering still need checking on execution host. No OpenClaw runtime available here for end-to-end qualification. Manual route changes no identity or memory files, authorizes no extra dependency/service install.

### Install via OpenClaw prompt

For approval-gated agent install, use [OpenClaw guide](installation/FOR_OPENCLAW.md). Asks which optional `SOUL.md`, `USER.md`, `MEMORY.md` additions you want before showing one combined, file-by-file plan. You can choose skills only. OpenClaw uses workspace-root files; on supported multi-user Gateway, personal `USER.md` has separate authenticated destination. Guide does not change Hermes profile files:

```text
Install the four OpenClaw-native college skills from openclaw-skills/ in https://github.com/User19576/ai-agent-college-skills for my selected OpenClaw agent. Read installation/FOR_OPENCLAW.md and installation/OPENCLAW_TOOLS.md there first. Identify my agent, workspace, and whether its USER.md is shared or personal. Ask which optional SOUL.md, USER.md, and MEMORY.md additions I want; offer skills-only. Ask exact identifiers only if I choose to save them, and never write placeholders or someone else's details. Show one combined plan with exact target diffs or no change; wait for APPROVE OPENCLAW COLLEGE SKILLS INSTALL before cloning, installing, or changing any profile file. Then verify all approved changes without treating the approval as consent for anything else.
```

## Claude Code installation

Third tree is skills-only plugin at [`claude-code-skills/`](claude-code-skills/README.md), containing complete Claude-native copies of all four workflows and support files under `skills/`. Root [marketplace catalog](.claude-plugin/marketplace.json) identifies our own marketplace, `user19576-college-skills`, and plugin `college-skills` (`0.1.0`). Hosting own marketplace needs no Anthropic submission; official directory inclusion separate.

Use [Claude Code installation guide](installation/FOR_CLAUDE_CODE.md) for manual and approval-gated agent routes. Recommends explicit `local` scope for both marketplace declaration and plugin enablement; user/project scopes opt-in. No automatic CLAUDE.md, identity, rules, auto-memory, permissions, hooks, servers, dependencies, or third-party skills installed. Temporary `--plugin-dir` development is distinct from persistent install.

**Publication gate:** catalog/guide are local branch artifacts until exact remote revision verified. Active repo URLs use user-approved `User19576/ai-agent-college-skills`, matching origin. Alignment does not prove branch's catalog/plugin published or remote install works. Do not run guide's future remote example until exact published source/revision confirmed.

Four commands: `/college-skills:academic-assignment-support`, `/college-skills:assessment-evidence-audit`, `/college-skills:assignment-export-verification`, `/college-skills:completed-assignment-cleanup`. Cleanup explicitly user-invoked; review skill loading never grants edit consent.

**Verified so far:** all 23 structural checker tests, full-bundle check, strict plugin/marketplace validation passed again 2026-12-16 with Claude Code `2.1.339`. Both checker review gaps fixed; three auto-invoked descriptions now include concrete triggers without changing procedures. User also supplied source review attributed to Claude Code using Sonnet 5.5 that found no source blockers; did not rerun validators or establish runtime behavior. See [capability evidence](installation/CLAUDE_CODE_TOOLS.md) and [current-status addendum](validation/claude-code-adaptation-results.md#current-status-addendum-2026-12-16), which supersedes historical pending-review/slug statements without erasing them.

**Still to qualify:** fresh-context decisions, temporary loading/invocations/resources, real PDF/DOCX/exporter and preservation behavior, persistent install/update/removal. Concrete trigger wording does not prove better automatic selection. Proposed next step: separately approved disposable-workspace smoke test, then remaining [runtime checks](validation/claude-code-runtime-checklist.md). Exact remote publication also unverified. Claude Code's full-support release boundary not accepted as source-only; OpenClaw's accepted status does not carry over. The user's root `CLAUDE.md` update is complete and reviewed; future edits remain separately scoped. See [documentation corrections](validation/claude-code-adaptation-results.md#documentation-corrections-2026-12-17); this does not complete runtime qualification.

## Related skills — for Hermes

Hermes normally bundles these five skills, so usually no install needed. Profile can disable or omit them; check `hermes skills list --source builtin --enabled-only` if one missing. `humanizer` started as third-party skill, ported into Hermes.

- Nous Research: [`pdf`](https://github.com/NousResearch/hermes-agent/tree/main/skills/productivity/pdf) for briefs and exports; [`docx`](https://github.com/NousResearch/hermes-agent/tree/main/skills/productivity/docx) for Word reports.
- Co-authored: [`obsidian`](https://github.com/NousResearch/hermes-agent/tree/main/skills/note-taking/obsidian) for assignment tracker (Teknium and Hermes Agent); [`grounded-citations`](https://github.com/NousResearch/hermes-agent/tree/main/skills/research/grounded-citations) for source-backed research (Hermes Agent and Teknium).
- Third-party origin: [`humanizer`](https://github.com/blader/humanizer) for wording edits. [Listed on skills.sh](https://www.skills.sh/blader/humanizer/humanizer) and linked here, not copied into repo.

This list shows related tools, not count of past skill uses. Skills in this repo use [MIT License](LICENSE). Related skills keep own licenses.

### Optional Caveman skills

[Caveman repo](https://github.com/JuliusBrussee/caveman) includes skills for shorter replies and coding workflows. Third-party skills, not included with standard Hermes installs or this repo's four college skills. Not needed for college skills, but recommended for reduced costs and shorter answers.

For reply style, [`caveman`](https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman/SKILL.md) aims to remove filler while keeping technical detail. [`ultracave`](https://github.com/JuliusBrussee/caveman/blob/main/skills/ultracave/SKILL.md) uses shorter fragments; [`megacave`](https://github.com/JuliusBrussee/caveman/blob/main/skills/megacave/SKILL.md) uses Classical Chinese. Separate skills: installing `caveman` alone does not install other modes. Workflow skills such as [`investigate-first`](https://github.com/JuliusBrussee/caveman/blob/main/skills/investigate-first/SKILL.md) and [`verify-and-stop`](https://github.com/JuliusBrussee/caveman/blob/main/skills/verify-and-stop/SKILL.md) guide diagnosis and focused verification.

Recommendation is for **skills only**, selected from current upstream source without required connection to Caveman Cloud services. I personally don't recommend using those services, at least free plan. Skills still use your agent's model and tools; hosted model not offline. Some skills need scripts, model APIs, local CLI, or host-specific features. Skills requiring Caveman service omitted from offer, without suggestions to install later.

#### Manual installation

Visit the [Caveman repo](https://github.com/JuliusBrussee/caveman) and follow its current [installation instructions](https://github.com/JuliusBrussee/caveman/blob/main/INSTALL.md). Choose skills-only route and instructions for your agent, not full runtime or service setup. This repo does not provide prompt for Hermes or another agent to install Caveman for you.