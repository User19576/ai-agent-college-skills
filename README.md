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

Use the four OpenClaw-native copies in [`openclaw-skills/`](openclaw-skills/), **not** the Hermes `skills/` folders. Install into one selected agent workspace using OpenClaw's [local-directory installer](https://docs.openclaw.ai/cli/skills).

**Status: source/docs-validated, runtime-untested.** No successful installation or document workflow is claimed. Runtime qualification is deferred, not a blocker for this source adaptation. See the [tool map](installation/OPENCLAW_TOOLS.md), [verification record](validation/openclaw-adaptation-results.md) and optional [runtime checklist](validation/openclaw-runtime-checklist.md) for evidence and limits.

### Manual installation

#### Fresh installation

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

Only installs four skills. The manual route changes no identity or memory files and includes no document helpers, dependency installers or services. OpenClaw's `read` does not parse binary DOCX; native PDF analysis is not a full visual check. Check parser, renderer, tool policy and page coverage on the execution host before claiming an export was verified.

### Updating OpenClaw skills

Do not assume these local-directory installs track GitHub changes automatically. Obtain and review the new repository revision, including all supporting files. Compare it with the installed copies and preserve complete backups outside configured skill folders before making changes.

Check your installed OpenClaw version's replacement behavior before rerunning the four local-directory install commands for the same confirmed agent ID. Resolve existing-directory conflicts and local edits first; do not use `--force` to bypass them. No unattended update or replacement workflow has been runtime-tested here. After an approved replacement, repeat fresh-install step 4 against the actual installed files; preserve any partial result before restoring affected backups on failure.

### Install via OpenClaw prompt

Paste this into OpenClaw. The agent follows the [OpenClaw installation procedure](installation/FOR_OPENCLAW.md), asks which optional `SOUL.md`, `USER.md` and `MEMORY.md` additions you want, then shows one combined plan. You can choose skills only. OpenClaw uses workspace-root files; supported multi-user Gateways have a separate authenticated destination for personal `USER.md`. No clone, installation or profile write happens before typed approval.

```text
Install the four OpenClaw-native college skills from openclaw-skills/ in https://github.com/User19576/ai-agent-college-skills for my selected OpenClaw agent. Read installation/FOR_OPENCLAW.md and installation/OPENCLAW_TOOLS.md there first. Identify my agent, workspace, and whether its USER.md is shared or personal. Ask which optional SOUL.md, USER.md, and MEMORY.md additions I want; offer skills-only. Ask exact identifiers only if I choose to save them, and never write placeholders or someone else's details. Show one combined plan with exact target diffs or no change; wait for APPROVE OPENCLAW COLLEGE SKILLS INSTALL before cloning, installing, or changing any profile file. Then verify all approved changes without treating the approval as consent for anything else.
```

## Claude Code installation

Use the skills-only plugin at [`claude-code-skills/`](claude-code-skills/README.md), not either standalone skill tree. The [marketplace catalog](.claude-plugin/marketplace.json) provides plugin `college-skills` (`0.1.0`) through `user19576-college-skills`. This repository-hosted marketplace needs no Anthropic submission; official directory inclusion is separate, and managed policy may still prohibit third-party marketplaces.

**Status: source/packaging checks passed; runtime and remote publication unverified.** Source review and strict validation do not prove installation, loading or document/exporter behavior. See [capability evidence](installation/CLAUDE_CODE_TOOLS.md), [validation results](validation/claude-code-adaptation-results.md#documentation-corrections-2026-12-17) and the [runtime checklist](validation/claude-code-runtime-checklist.md). OpenClaw's accepted source-only status does not establish Claude Code's release boundary.

### Manual installation

#### Fresh installation

1. **Verify publication before installing.** Confirm the exact published revision of `User19576/ai-agent-college-skills` contains the marketplace catalog and plugin. Matching URLs alone are not proof. Read the root [license](LICENSE), catalog, plugin [manifest](claude-code-skills/.claude-plugin/plugin.json), [README](claude-code-skills/README.md), [license](claude-code-skills/LICENSE), all four `SKILL.md` files under [`claude-code-skills/skills/`](claude-code-skills/skills/) and their four supporting reference/template files. The course rules and learner-reported exceptions are not automatically your policy.
2. Open a terminal in the coursework repository where you want the plugin enabled. Choose both marketplace-declaration and plugin-enablement scopes explicitly:

   | Scope | Intended effect |
   | --- | --- |
   | `local` — recommended | Only you in this repository; enablement in `.claude/settings.local.json`. |
   | `project` — opt-in | Shared repository enablement in `.claude/settings.json`; colleagues still need their own permitted setup. |
   | `user` — opt-in | User-wide enablement, not an isolated coursework-only profile. |

   Caches and install registries may still live in Claude Code's user configuration area. Local scope does not confine all side effects to the repository. Inspect the installed CLI version and existing registrations/plugins:

   ```sh
   claude --version
   claude plugin marketplace list --json
   claude plugin list --json
   ```

3. Check source, scope, same-named standalone skills, local edits and managed restrictions. Preserve complete customized directories and affected non-secret configuration in unique backups outside discovery/cache paths; record SHA-256 values. Discover actual settings, registry and cache paths rather than guessing. Do not edit registry JSON manually, expose credentials, bypass policy or silently delete/migrate a conflicting copy.
4. Only after the publication/source review and conflict checks, register the marketplace and install the plugin. These examples use `local` for **both** scopes; change them only if you deliberately chose another scope:

   ```sh
   # Use only after verifying and reviewing the exact published source/revision.
   claude plugin marketplace add User19576/ai-agent-college-skills --scope local
   claude plugin install college-skills@user19576-college-skills --scope local
   ```

   Skip the first command if the correct source is already registered in the intended scope. Stop if source or scope differs. Registration changes settings even if installation later fails. Do not use blanket acceptance flags or a one-step `--marketplace` install to skip review; the latter can register a source in user settings.
5. Rerun both JSON list commands. Read affected settings and the actual installed directory, checking source, scope, version, manifest, all four skills and all four support files against the reviewed source hashes. Checkout files are not installed-file proof. Follow your version's restart/reload requirements and check the loaded commands in the intended repository:

   - `/college-skills:academic-assignment-support`
   - `/college-skills:assessment-evidence-audit`
   - `/college-skills:assignment-export-verification`
   - `/college-skills:completed-assignment-cleanup` — explicitly user-invoked only.

Only installs the plugin. No automatic `CLAUDE.md`, identity, rules, auto-memory, permission, hook, server, dependency or third-party-skill changes are included. Command visibility is not proof of working document/exporter workflows, and loading a review skill is not edit consent. Do not test cleanup on real coursework.

#### Temporary local development

From a reviewed checkout, the two structural validators are:

```sh
claude plugin validate --strict ./claude-code-skills
claude plugin validate --strict .
```

To start a temporary model-backed session without persistent marketplace installation:

```sh
claude --plugin-dir ./claude-code-skills
```

The validators were exercised during source implementation; temporary loading remains unqualified. Starting a model session can incur costs and needs separate approval when delegated to an agent. Loading does not test document/exporter behavior. Do not copy standalone skills into place or store durable notes in plugin cache.

### Updating Claude Code skills

Review the new catalog, exact plugin revision/version, changed instructions/support files and warnings first. Preserve local modifications outside cache; plugin cache is not durable customization storage. For an already reviewed source and scope, the command shapes checked in CLI help are:

```sh
claude plugin marketplace update user19576-college-skills
claude plugin update college-skills@user19576-college-skills --scope local
```

These update commands have not been runtime-tested here. Marketplace update has no scope flag in the inspected help and may affect shared registrations/cache consumers. Inspect those consumers first; never omit the marketplace name, which can update all catalogs. Use the plugin's actual approved scope, then repeat fresh-install step 5 and verify the loaded version after the required restart/reload. Inspect auto-update settings rather than assuming defaults; do not enable auto-update silently.

#### Removal and failed installations

Distinguish a registered marketplace from an installed/enabled plugin. If installation fails, preserve diagnostics and check what changed before undoing anything. Do not restore whole settings from a stale backup or delete unrelated registries/cache trees.

For a deliberately chosen removal in the same scope:

```sh
claude plugin uninstall college-skills@user19576-college-skills --scope local --keep-data
```

Remove the marketplace **only** if this installation created it, no other plugins/scopes use it, and you explicitly want it removed:

```sh
claude plugin marketplace remove user19576-college-skills --scope local
```

These removal commands were inspected in CLI help, not executed here. Omitting removal scope can remove declarations everywhere. Read back plugin, marketplace and settings state after each change; preserve pre-existing registrations and unrelated consumers. Agent-assisted rollback needs separate authorization.

### Install via Claude Code prompt

Paste this into Claude Code from the intended coursework repository. The agent follows the [Claude Code installation procedure](installation/FOR_CLAUDE_CODE.md), reviews the exact source and current state, then previews both scopes, affected paths, backups and commands. No registration, installation or settings write happens before typed approval. Unlike the Hermes/OpenClaw profile flows, this route makes no identity or memory additions.

```text
Install the college-skills Claude Code plugin from https://github.com/User19576/ai-agent-college-skills for this coursework repository. Read installation/FOR_CLAUDE_CODE.md and installation/CLAUDE_CODE_TOOLS.md there first. Verify the exact published revision contains the marketplace catalog and complete claude-code-skills/ bundle; stop if publication or full-source review cannot be verified. Use local scope for both marketplace declaration and plugin enablement unless I explicitly choose otherwise. Inspect existing registrations, plugins, standalone skill conflicts, local edits and managed restrictions without changes. Preview the exact source/revision, version, scopes, affected settings/cache/registry paths, backups with hash checks, conflict resolution, commands and remaining qualification gaps. Wait for APPROVE CLAUDE CODE COLLEGE SKILLS INSTALL as my entire message before registration, installation or any settings write. Then complete and read back only the approved changes, verifying actual installed files rather than the checkout. Do not change CLAUDE.md, identity, rules, auto-memory, permissions or auto-update settings; install no extra skills, dependencies, hooks or servers. Do not start a model-backed test session, exercise coursework workflows, update or roll back without separate approval. Report registration, installed/enabled state, loaded commands and untested runtime/document checks separately.
```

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