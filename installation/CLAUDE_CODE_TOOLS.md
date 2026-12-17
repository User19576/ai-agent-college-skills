# Claude Code capability map

Evidence checked 2026-12-10 UTC. Local CLI: `2.1.339 (Claude Code)`. This is a dated map of documented capabilities plus actual help/schema validation, not a claim that agent tools, authentication, installed skills, model sessions, document helpers or exporters ran successfully. Claude Code rolling docs are not a commit-pinned public implementation; no implementation revision is invented.

## Primary sources

- [Skills and resources](https://code.claude.com/docs/en/skills): supported frontmatter, invocation, `${CLAUDE_SKILL_DIR}`, namespaced plugin skills and supporting files.
- [Native tools](https://code.claude.com/docs/en/tools-reference): exact tools, platform-dependent search availability, image/PDF limits, WebFetch behavior.
- [Plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference) and [marketplace creation](https://code.claude.com/docs/en/plugins/create-marketplace): standard `skills/` layout, catalog source paths, metadata and strict validation.
- [Plugin installation](https://code.claude.com/docs/en/plugins/install) and [distribution](https://code.claude.com/docs/en/plugins/publish): scopes, registration, updates and independent repository marketplaces; official directory inclusion is separate.
- [Settings](https://code.claude.com/docs/en/settings) and [memory](https://code.claude.com/docs/en/memory): project/local/user configuration and explicit instructions versus auto memory. Do not copy Hermes profile persistence paths into Claude Code.

## Conversion and limitations

| Need | Claude Code method | Evidence boundary |
| --- | --- | --- |
| Text/instructions | `Read` exact files, continue partial reads | Native docs; source adaptation, not model/tool execution. Read applicable CLAUDE.md and supplied AGENTS.md/HERMES.md explicitly when needed. |
| File/content search | Exposed `Glob`/`Grep`, otherwise bounded permitted `Bash`/native-shell searches | Current docs omit Glob/Grep by default on Linux/macOS/WSL. Do not restore them through permission changes just to run these skills. |
| Images/small fields | `Read` image, separate original-resolution crop through an available permitted utility | Read may resize/recompress. No invented vision/crop tool or evidence alteration. |
| PDF | `Read` whole short files or explicit ranges with coverage ledger | Docs describe ranges for files over 10 pages, at most 20 pages per call, and `pdftoppm` helper. Actual availability/range execution untested; no silent install. |
| Office binaries | Available permitted parser/package utility and real office renderer where required | Read is not a full Office parser; ZIP health/relationships/paragraph extraction do not prove rich-content or Word rendering. |
| Figures/layout | Conditional PyMuPDF placement/text/render APIs plus exact rendered pages | Raster objects are not visible-figure counts; size in pixels is not displayed centimetres. APIs/methods are documented guidance until exercised. |
| Authorized text edits | `Edit`/`Write`, exact working target, current read, unique backup | Loading/review is not edit consent. Do not use text edit tools on Office binaries. |
| Hash/move/convert | `Bash` or actually exposed native shell, platform-appropriate commands | Preserve bytes, collision-free mappings and originals; denied operations are blockers, not alternative-tool invitations. |
| Primary research | `WebSearch`/`WebFetch` when exposed; claim/URL/source ledger | WebFetch commonly uses a separate model to answer about a page. Not equivalent to raw full-text extraction; exact wording needs permitted direct evidence or a declared gap. |
| Related workflows | `Skill` with `college-skills:<skill-name>` | Sibling names are bundled; runtime invocation not yet tested. No generic pdf/docx/citation/humanizer skill assumed installed. |
| Clarification | `AskUserQuestion` if exposed, otherwise chat and wait | Skipped/ambiguous replies are not approval. |
| Explicit persistence | Confirm actual requested Claude-native instruction/auto-memory target; preview minimal changes | No encoded-path guesses or silent substitution for MEMORY.md. No automatic profile/identity/memory install; never persist credentials. |

Read the bundle-local [document reference](../claude-code-skills/skills/assignment-export-verification/references/document-inspection.md) for conditional PDF, rich DOCX, crops, figure geometry and exporter checks. Its existence does not establish a successful document run.

## Packaging choices actually checked

- Skills-only plugin `college-skills`, version `0.1.0`, at `claude-code-skills/`; catalog `user19576-college-skills` points to `./claude-code-skills`.
- Exactly four workflow files plus four supporting reference/template files; complete root MIT notice copied into the independent subtree.
- Supported frontmatter and provenance metadata, no Hermes-only top-level metadata assumptions. Cleanup explicitly uses `disable-model-invocation: true`; other skills can be invoked manually or when relevant.
- No `allowed-tools`, model override, forked agent, dynamic injection, permission configuration, hook/server/runtime service or third-party document skill is shipped.
- Resource references use `${CLAUDE_SKILL_DIR}`/skill-local paths; no runtime dependency on this repository's Hermes/OpenClaw trees or the assignment CWD.
- New standard-library checker unit tests exercise synthetic structural fixtures; upstream strict validator checks actual plugin/catalog/YAML. Neither is an agent decision evaluator, renderer, security/policy review or proof of installation.

## CLI help observed, not state-changing execution

`claude plugin validate --strict ./claude-code-skills` and `claude plugin validate --strict .` were executed successfully. Read-only help additionally exposed plugin install/list/update/uninstall and marketplace add/list/update/remove, including these boundaries:

- Plugin install defaults to user scope; marketplace add also defaults to user scope. The guide explicitly supplies `--scope local` for both.
- One-step plugin install with `--marketplace` can register the marketplace in user settings. We use explicit two-step registration to make scope visible.
- Marketplace update takes a name but no scope flag in this CLI; omitting its name updates all marketplaces. Shared-source effects must be previewed.
- Plugin update help says restart required; rolling docs describe `/reload-plugins` where supported. Verify exact loaded version after the applicable route.
- Marketplace removal supports `--scope`; omission can remove all declarations. Removal can affect other plugins and is not an automatic rollback step.

Validator advisory text suggested a one-step marketplace install and inferred a repository name from origin. Advice did not change either strict validation verdict. We retain two-step explicit-scope instructions. The user subsequently approved `User19576/ai-agent-college-skills` as the active source, matching origin; active documentation and plugin URLs are aligned to it. This resolves the source-identifier inconsistency, not the separate remote-publication or installation gate. Historical evidence retains its original observations. The [install guide](FOR_CLAUDE_CODE.md) contains review/approval/read-back/rollback contracts.

## Qualification status

Current follow-up as of 2026-12-16: all 23 structural tests, the full-bundle check and both strict validators passed again with CLI `2.1.339`. Both checker regression gaps are fixed and active URLs match the approved source. The three description fields have concrete triggers, but their effect on automatic invocation is untested. The user supplied a source review attributed to Claude Code using Sonnet 5.5 reporting valid tools/frontmatter/manifests/install forms; it reported no file writes or validator reruns. Model provenance and review execution are user-supplied, not independently reproduced metadata or target-runtime evidence.

Source/packaging checks are separate from decision behavior, temporary loading, persistent install and exact-document checks. All real runtime gates remain in [the checklist](../validation/claude-code-runtime-checklist.md), with latest status in the [current addendum](../validation/claude-code-adaptation-results.md#current-status-addendum-2026-12-16). The earlier tool-documentation check date above remains unchanged; this follow-up is not a fresh upstream-doc or platform-compatibility audit. OpenClaw's accepted source-only completion does not determine Claude Code's release boundary. No minimum-version floor, cross-platform runtime guarantee or full-support claim follows from local CLI validation.
