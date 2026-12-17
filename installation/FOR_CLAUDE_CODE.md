# Install the Claude Code college-skills plugin

## Scope and release status

This installs four course-specific workflows, not general academic policy. Review your current brief and instructor directions. No third-party PDF/DOCX skills, dependency installers, hooks, servers, background processes, extra permissions, identity records or automatic CLAUDE.md/rules/memory changes are included.

**Branch artifact, not a published installation claim.** Version `0.1.0` and its own marketplace catalog exist in this checkout. Remote availability, persistent installation, runtime loading and real document/exporter checks have not been verified. See [results](../validation/claude-code-adaptation-results.md) and [runtime gates](../validation/claude-code-runtime-checklist.md). Local syntax/manifest checks used Claude Code `2.1.339`; that is not a tested historical minimum or proof of cross-platform behavior.

The user-approved repository source is `User19576/ai-agent-college-skills`, matching this checkout's observed origin. Active installation URLs and plugin metadata use that source. Before using a remote command, verify the exact published revision contains this catalog and plugin, and preview that source. Consistent URLs are not evidence that the remote currently serves this branch's package. Historical records and the separately user-maintained root `CLAUDE.md` may retain earlier identifiers; do not use them to substitute a different installation source.

**Current review/validation status (2026-12-16):** a user-supplied Claude Code review attributed to Sonnet 5.5 found the source and installation command forms valid, while explicitly reporting no file writes or validator reruns. Separately, Hermes reran all 23 structural tests, the full-bundle check and both strict validators successfully with CLI `2.1.339`. See the [current-status addendum](../validation/claude-code-adaptation-results.md#current-status-addendum-2026-12-16) for provenance and limitations. Neither source review nor strict validation proves loading, scope isolation, actual installation/update/rollback or document execution. Those checks remain unrun and separately permission-gated; this documentation update grants no installation or model-session approval.

## Review before installation

Read the current exact source revision, root `LICENSE`, `.claude-plugin/marketplace.json`, and these plugin files:

- `.claude-plugin/plugin.json`, `README.md`, `LICENSE` under `claude-code-skills/`.
- `skills/academic-assignment-support/SKILL.md`, its `references/standing-ai-use-rules.md` and `templates/AI-DISCLAIMER.md`.
- `skills/assessment-evidence-audit/SKILL.md` and `references/filesystem-and-share-evidence.md`.
- `skills/assignment-export-verification/SKILL.md` and `references/document-inspection.md`.
- `skills/completed-assignment-cleanup/SKILL.md`.

The quoted policy/learner-reported exceptions concern the original learner, not every installer. Use [tool capability evidence](CLAUDE_CODE_TOOLS.md) for what is documented versus exercised. A manifest validation pass is neither a security/policy review nor successful runtime execution.

## Choose scope and preserve conflicts

Run commands from the intended coursework repository. Marketplace declaration and plugin enablement each have a scope; do not rely on defaults:

| Scope | Intended effect |
| --- | --- |
| `local` — recommended | Only this user in this repository; enablement in `.claude/settings.local.json`. |
| `project` — opt-in | Shared repository enablement in `.claude/settings.json`; colleagues still need their own permitted setup. |
| `user` — opt-in | User-wide enablement in user settings. Not an isolated coursework-only profile. |

Caches/install registries may still be under Claude Code's user configuration area regardless of enablement scope. Discover the exact actual settings/registry/cache paths from the installed version and read-back output before changes. A local enablement scope does not mean every install side effect lives in the repository. Do not edit registry JSON manually or read/print credentials.

Inspect current state read-only:

```sh
claude --version
claude plugin marketplace list --json
claude plugin list --json
```

Identify existing marketplace source/revision/scope, same-named plugin installations/enabled scopes, standalone same-named skills, and managed restrictions. A name match does not establish trusted provenance. Preserve complete edited plugin/standalone directories and affected non-secret configuration with unique backups outside discovery/cache paths. Record SHA-256 values before changes. Do not delete, overwrite, merge, disable or migrate an existing copy merely to avoid a name conflict; preview the exact resolution and obtain approval. Do not bypass managed policy or denied operations.

## Manual installation

After personally reviewing the exact published source and choosing scope, the two-step command shape is:

```sh
# FUTURE example: use only after the source/revision and publication gate above is satisfied.
claude plugin marketplace add User19576/ai-agent-college-skills --scope local
claude plugin install college-skills@user19576-college-skills --scope local
```

Registering the marketplace changes settings even if plugin installation later fails. If the correct source is already registered in the intended scope, do not add another registration. If source/scope differ, stop and resolve them explicitly. Do not use blanket `--yes`, command-acceptance flags or one-step source installs to skip review. In this CLI, a one-step `--marketplace` install can register its source in user settings; the explicit two-step route makes our intended registration scope clear.

Our repository-hosted catalog requires no Anthropic submission. Optional inclusion in Anthropic's directory is a separate review process. An organization's policy can still prohibit third-party marketplaces.

### Local development without persistent installation

For an explicitly authorized fixture session, from the reviewed checkout:

```sh
claude plugin validate --strict ./claude-code-skills
claude plugin validate --strict .
claude --plugin-dir ./claude-code-skills
```

Only the two validator commands were exercised during source implementation. Launching the third command starts a model-backed session and requires separate approval in agent-assisted work. Temporary loading is not persistent marketplace installation; loading does not test document/exporter capabilities. Do not add a standalone-copy installer or place generated notes inside the plugin cache.

## Agent-assisted procedure

1. **Inspect without changes.** Read this guide and every source/support file listed above. Identify exact source revision, chosen coursework directory, CLI version, source/policy warnings, current collisions/edits and managed restrictions. No registration, installation, memory write or dependency install yet.
2. **Preview scope.** Show the exact source/revision, plugin `college-skills`, marketplace `user19576-college-skills`, version, both scopes, exact commands, discovered settings/cache/registry paths affected, backup paths/hash checks, conflict resolution and no-change targets. Explain network retrieval, potential model/session costs if testing, optional helpers not bundled, current qualification gaps, update policy and rollback limits. Do not publish private paths or identifiers in repository docs.
3. **Wait for the entire approval message:**

   `APPROVE CLAUDE CODE COLLEGE SKILLS INSTALL`

   This approves only that preview. A changed source, revision, scope, destination, command, warning or conflict requires a new preview and approval. Approval for installation does not approve later arbitrary edits, assessed prose, dependencies or publishing.
4. **Preserve then install.** Back up exact affected non-secret configuration/customized directories without overwriting prior backups; compare hashes. Run only the previewed commands. Do not execute a newly introduced marketplace command/helper or accept changed source instructions without new review. Stop on failure or denial and report actual partial state.
5. **Read back exact targets.** Use marketplace/plugin JSON lists and actual affected settings to verify source, version, status and intended scope. Discover the actual installed directory, inspect its exact manifest, all four SKILL.md files and all four support files, and compare their hashes with the reviewed source. Do not treat source checkout files as installed-file proof. Follow observed restart/reload requirements; CLI update help requires a restart, while current docs also describe `/reload-plugins` for supported sessions. Verify loaded state after the applicable route.
6. **Exercise only approved checks.** Confirm all four `/college-skills:<skill-name>` commands are visible, relevant sibling `Skill` calls work, and support resources load from another CWD. Cleanup is explicitly user-invoked. Optional PDF/DOCX/parser/render/export checks need actual fixtures/tool runs; helper discovery or command visibility does not pass them. Do not move real coursework to test cleanup.
7. **Report facts.** Separate registration, installed/enabled state, loaded commands, resource delivery, actual workflow runs, document checks and unverified gates. No local file or install implies submission, grading or instructor approval. Preserve diagnostics on partial failure.

## Reviewed updates

Review the new catalog, exact plugin revision/version, all changed instructions/support files and warnings before approving an update. Preserve local modifications outside cache; plugin cache is not durable customization storage. Increment the plugin manifest version for releases; do not duplicate it in the marketplace entry without a schema requirement.

For an already approved source/scope, command shapes checked in local CLI help are:

```sh
claude plugin marketplace update user19576-college-skills
claude plugin update college-skills@user19576-college-skills --scope local
```

These update commands were not executed here. Marketplace update has no scope flag in the inspected help and may affect shared catalog/cache state; preview affected registrations/consumers first. Never omit the marketplace name (that can update all catalogs). Recheck exact source, installed files and loaded version afterward. Do not silently enable auto-update: custom marketplace behavior is user-controlled in `/plugin` → Marketplaces; documented defaults and actual settings must be inspected rather than assumed.

## Failure and bounded rollback

| Condition | Required response |
| --- | --- |
| Existing registration or customized plugin | Preserve it; do not silently replace/delete/migrate. Resolve exact source/scope with user. |
| Newly registered marketplace, plugin install fails | Report registration versus installation separately; rollback only newly approved state, after checking other consumers. |
| Another plugin uses this marketplace | Do not remove the marketplace as a rollback shortcut. Preserve unrelated plugins/scopes. |
| Settings changed since backup | Compare current state and restore only owned changes; never overwrite whole settings with a stale snapshot. |
| Denied operation or unexpected command/helper | Stop; no alternate-tool bypass or blanket command acceptance. |

With separate rollback authorization, inspected CLI supports:

```sh
claude plugin uninstall college-skills@user19576-college-skills --scope local --keep-data
# Only if newly created by this installation, unused elsewhere and explicitly approved:
claude plugin marketplace remove user19576-college-skills --scope local
```

Marketplace removal can affect its installed plugins; exact scope is essential (omitting scope can remove declarations everywhere). Do not use prune, delete unrelated registries/cache trees, or remove pre-existing registrations. Read back plugin/marketplace/settings state after each write and verify preserved unrelated state. A successful command alone does not establish rollback success.
