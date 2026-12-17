# OpenClaw coursework adaptation: research and proposed design

**Status:** Approved for native source-only implementation. Research below records the inspected baselines and design decisions, not runtime qualification. See [execution results](../../../validation/openclaw-adaptation-results.md) for implemented scope, checks and known blockers. No OpenClaw/dependency installation or configuration is authorized by this approval.

**Repository baseline:** `3af2ed5c55a8dcecf554572c6f427918c9385eff`.

**OpenClaw source baseline:** `1b27dd68d0574b47098b6a1b670836795c8749e5` (main, not a tested release/version floor). Findings apply to this inspected revision; check the user's installed version before implementation or runtime use.

## Intent and boundaries

Port the settled reusable improvements listed in `TODO.md` into the existing OpenClaw academic-support, evidence-audit, and export-verification skills. Preserve learner authorship, current-brief authority, reported-exception boundaries, evidence integrity, scoped authorization, and accurate AI-use records. This repository is not an assignment.

Research is limited to OpenClaw file/image/document tools, execution policy, skill resources and installation, and relevant document/citation skill candidates. It does not audit the whole Gateway, messaging system, provider stack, or general skill registry.

This design proposes two separately gated deliverables:

1. **Source adaptation:** update the three existing skills, add the missing evidence reference and a conditional document-inspection reference, correct installation/tool documentation, and define reproducible acceptance cases. No new mandatory dependency or generic document skill.
2. **Runtime qualification:** exercise those instructions on a separately authorized OpenClaw installation with non-assessed fixtures. Missing runtimes, tools or renderers are reported as blocked checks, not papered over by source review.

Full Hermes `pdf`/`docx` ports, a new citation-ledger skill, Safe-DOCX integration, and third-party installs are **not** implied by source-adaptation approval. The research below informs a later decision if a real capability gap warrants them.

## Relevant source findings

### Tool contracts and operational traps

| Need | Verified contract | Design consequence |
| --- | --- | --- |
| Read text/documents | `read` supports text paging; binary documents produce a refusal/explanation, not extracted contents. Current models without vision can receive an image-omission note. Source: `read.ts:470–504`.[16] | Do not substitute `read` for Hermes document extraction. Inspect content and continuation rather than equating tool success with coverage. |
| Inventory files | `ls` lists one directory, defaults to 500 entries, and uses `after` / `details.nextAfter` continuation. Source: `ls.ts:16,43–105`.[17] | Exhaust listing continuation; use permitted recursive inspection only when scope requires it. This tool does not establish modes or ownership. |
| Inspect screenshots/pages | `view_image` accepts `path`/`paths`, optional prompt and image/byte caps; it has no crop parameter. Model route and image optimization affect what is actually seen. Source: `image-tool.ts:245–288,313–383,483–492`.[19] | Resolve exact local renders and create non-destructive crops separately when needed. A loaded full-page image does not guarantee tiny fields are legible. |
| Edit text | Current `edit` exposes `path` and `edits: [{oldText,newText}]`; replacements must be unique/non-overlapping against the original. Source: `edit.ts:91–114,128–149`.[18] | Use the active schema, not Hermes argument names. Text edit tools do not edit binary DOCX. Preserve backup and scope rules. |
| Load related skills/resources | `skills_read` loads complete instructions by `{name}` only. Workspace-hosted resources can use `workspace-skill://workspace/<name>/SKILL.md`; resource resolution is source/host-bound. Source: `installed-skill-tools.ts:25–29,68–82`; `workspace-skill-read-path.ts:15–24,31–93`.[20][21] | Do not invent `file_path` on `skills_read`. Resolve references from the returned location/base directory and actual host, not a guessed checkout or home directory. |
| Execute parsers/converters | `exec` is potentially mutating; approval is not guaranteed. Pinned docs describe sandboxing as off by default. Windows shell discovery prefers PowerShell 7 then Windows PowerShell. Source: `docs/tools/exec.md:9–11,56–98`; `shell-utils.ts:23–57,177–200`.[23][24] | Discover host, sandbox, allowed roots, shell and policy. Do not bypass denied tools through another host. Confirm capabilities on the execution host; do not assume Bash or PowerShell 7 syntax. |
| Install/check | Local-directory installs copy one root skill bundle. Workspace choice uses explicit `--agent`, then cwd inference, then default. `check` distinguishes inventory, prerequisite readiness and visibility. Source: `docs/cli/skills.md:77–97,117–145`.[22] | Use explicit confirmed agent IDs in documented commands. Verify every support file, not only discovery; a listed/ready skill does not prove a working converter or review. |

### PDF: analysis is not exhaustive visual verification

Native Anthropic/Google mode sends PDF bytes to the provider and rejects `pages` and `password`. It returns analysis, not independent rendered-page artifacts. The extraction page cap is not native-PDF slicing. Source: `pdf-tool.ts:433–474`.[14]

Fallback mode uses the bundled `document-extract` PDF infrastructure. Default input limits documented for the tool include 10 PDFs, 10 MB per PDF and 20 selected pages; extraction uses a 200-character low-text threshold and a 4,000,000-pixel aggregate image budget. These are configured defaults/implementation limits at the inspected revision, not guarantees about a selected installation.[1][14]

The extractor renders only selected pages below the text threshold. Text-rich pages containing screenshots or diagrams can therefore receive no image rendering at all. Its 96-DPI default may be reduced to fit the shared budget; text/images can truncate, and a text-only selected model can discard extracted images. Source: `document-extractor.runtime.ts:11–25,94–181`; `pdf-tool.ts:478–553`.[15][14]

`document-extract` is extractor infrastructure, not a callable general-purpose DOCX tool, renderer, or Office exporter. The inspected implementation opens PDFs and returns extracted text/images plus coverage metadata.[15]

**Required behavior:** use native `pdf` for appropriate intake/analysis, but separately render and inspect the exact saved export whenever layout, screenshot content, physical image size, or completeness is being certified. Track checked pages/figures and failures explicitly. Do not claim a full visual check from a useful PDF answer.

## Equivalent skills: what actually matches

The complete, untruncated pinned OpenClaw tree contains 50 root `skills/` SKILL files and 20 extension SKILL files. Relevant bodies and candidate implementations were inspected; contributor/custodian skills were not treated as bundled end-user equivalents. No local-file DOCX package-editing or exact claim/evidence-ledger equivalent was established within that bounded root/extension inventory. This is not an ecosystem-wide absence claim.[25]

| Hermes capability / candidate | Coverage and limitations | Proposed decision |
| --- | --- | --- |
| PDF: OpenClaw native `pdf` | Model analysis with the coverage limits above; no independent complete visual-layout proof.[14][15] | Keep for intake. Pair with approved local rendering when verification requires it. |
| PDF: official `nano-pdf` | Natural-language editor, not a verification workflow. Inspected external CLI source sends page images/context to Gemini and reconstructs changed pages from generated images/OCR. Official skill and CLI are separate components.[26][27][28] | Do not use as an evidence-preserving assessment/export backend. No need to install it for this adaptation. |
| PDF: OpenAI upstream `pdf` | Apache-2.0 checklist with Poppler visual review and separate text extraction; the inspected skill has no helper suite.[34][35] | Reference the approach if useful, not a mandatory install or wholesale vendor. Preserve coursework authorization rather than automatic install/create instructions. |
| PDF/DOCX extraction: official `summarize` | Its inspected MarkItDown path can dynamically fetch packages and invoke OpenAI OCR when extraction is insufficient. `--extract` is not a no-network guarantee. Source: `markitdown.ts:176–227`.[29] | Not the default local-only evidence parser. Any use needs explicit data-flow/dependency review. |
| DOCX: Safe-DOCX `docx-editing` | Current inspected upstream uses Apache-2.0. Targeted edits, comments/redlines and stable paragraph addressing are promising; documents normalize on open and mid-batch execution can partially apply. Its inspected export tool emits Markdown/HTML/plaintext, not PDF; structural validation is not full OPC/XSD validation. Sources: SKILL:274–285,314–319; `export.ts:9–16`; `validate_document.ts:182–200`.[30][31][32][33] | Best optional targeted-editing candidate, not a drop-in rendering/validation solution. Defer installation/MCP work to a separately approved spike if needed. |
| DOCX: selective Hermes helpers | MIT `docx_read.py` and `docx_validate.py` support extraction and package health checks. They are not complete rich-content/placement inventories or Office rendering. A full helper port is unnecessary for conditional instructions.[9][10][13] | Prefer a small reviewed helper subset only if runtime qualification demonstrates a missing capability. Preserve provenance and test known omissions. |
| PDF: selective Hermes rasterizer | MIT `pdf_page_image.py` plus `_raster.py`; requires Python/Pillow and pypdf with pypdfium2 or Poppler. It can exit 0 with `rendered:false` when rendering is unavailable.[11][12][13] | Viable optional local backend. Success requires `rendered:true`, expected outputs and visual inspection, not exit code alone. |
| Grounding: K-Dense `citation-management` | MIT bibliography/DOI/metadata workflow, not URL-to-ID identity plus verbatim fetched-evidence checking. Its skill asks for its own paper to be cited automatically. Sources: SKILL:293–328,344–359.[36][37] | Optional bibliography complement only. Do not import automatic bibliography changes into coursework. |
| Grounding: native search/fetch and Tavily-style retrieval | Retrieval is not mechanical claim/evidence validation; source URLs alone do not prove a claim is supported. | Use available native retrieval with checked primary sources and short evidence notes. A mechanical ledger port remains a separate option, not assumed installed. |
| Anthropic document skills / converted mirrors | The inspected per-skill license has additional restrictions against copying, derivatives and distribution; public source availability does not establish redistribution rights.[38] | Exclude from a public MIT port unless separate rights are established. Do not import their code/prompts. |

Candidate versions must not be conflated: inspected Safe-DOCX upstream SHA is `8ecc724811b72c377438deae5f4b9144c5e8d418`; its skill metadata and backend package have separate versions. This proposal chooses no third-party installation/version and makes no blanket offline/security claim.

## Proposed architecture

**Recommended approach:** adapt the existing three workflows using OpenClaw-native tools and conditional local inspection, without adding a compulsory document stack. This preserves the four-skill installation contract and avoids duplicating native PDF analysis or introducing generative evidence edits.

Alternatives considered:

- **Full Hermes document-skill ports now:** broader extraction/creation/manipulation scope and dependency/licensing maintenance than this backlog requires. Defer.
- **Make Safe-DOCX plus external skills mandatory:** more setup and permissions, no complete PDF-layout or grounding replacement, and untested runtime integration. Defer.
- **Native PDF alone:** smallest setup but fails the visual-evidence requirements. Reject as a complete verification architecture.

Keep the existing OpenClaw authorship and non-transferability wording. Do not replace the tree mechanically with Hermes text. Do not rewrite `completed-assignment-cleanup`: its archive/hash/collision safeguards already substantially match, and draft cleanup is a different workflow.

### Adaptation requirements

| ID | Behavior to carry across | Owning OpenClaw file(s) |
| --- | --- | --- |
| R1 | Stage-appropriate review and passage-specific rechecks; missing documentation is not proof of failed execution. | `academic-assignment-support/SKILL.md` |
| R2 | Track pending evidence, close only resolved findings, and reconcile authorized dependent notes without reopening accepted issues. | Academic support; export verification for stale exports |
| R3 | Requested research-review notes are durable, short, labelled and distinct from assessed prose; wait for learner review before deferred DOCX creation. | Academic support |
| R4 | Reread the latest authorized target; bounded cleanup/wording/command-label/chronology scope; preserve originals; source-only edits do not trigger unrequested exports. | Academic support |
| R5 | Organize scans by visible question order, not phone filenames; collision checks, unchanged bytes/hashes and one-to-one path index. | Academic support |
| R6 | Separate command intent, observed permissions, recursive scope, inheritance and actual mount evidence; do not expand directory-only scope. | Evidence audit plus new `references/filesystem-and-share-evidence.md` |
| R7 | Learner-confirmed latest-copy authority is not verified cloud sync, correct export or submission; keep sync-only questions bounded. Classify source/export corrections separately. | Export verification |
| R8 | Raw-HTML-aware Markdown/text comparison; entities/whitespace/order artifacts investigated; no substantive deletions to force equality; text equality is not layout proof. | Export verification plus new `references/document-inspection.md` |
| R9 | Resolve both Markdown and raw HTML image paths against the source; verify images in the exact output. | All three skills; document-inspection reference |
| R10 | Enumerate visible placements and all expected figures, including unnumbered/repeated images; distinguish object counts, masks and vectors; check physical sizes/aspect ratios. | Evidence audit; export verification and inspection reference |
| R11 | Repair pagination only with permission, observed benefit and verified intended-exporter behavior; independently check viewer discrepancies; inspect exact output and adjacent pages. | Academic support; export verification and inspection reference |

Paths in this table are below `openclaw-skills/`. The implementation plan maps these requirements to explicit acceptance cases.

### Conditional document methods

Place reusable technical details in `openclaw-skills/assignment-export-verification/references/document-inspection.md`, adjacent to the workflow that owns them. It must remain usable after installing that one skill; no links that require the repository's `installation/` directory at runtime.

- First record the actual execution host, model image support, tool schemas/roots and available parser/renderer. Never install dependencies or widen policy merely to make a check pass.
- Markdown: use an available parser with raw HTML enabled and an HTML text parser, decode entities and normalize whitespace; document exclusions and inspect mismatches. Do not claim a universal exact-text comparison for code, tables, headers or reordered extraction.
- PDF: conditional PyMuPDF extraction/placement inspection and independent rasterization; no required new package. `page.get_image_info(xrefs=True)`/bounding boxes are aids, not a complete visible-figure inventory; vectors/repeats require rendered-page reconciliation.
- DOCX: approved local parser/OOXML inspection for text, embedded media and intended deltas; real Word/LibreOffice rendering for paginated layout. A package health check is not XSD validation or proof of Word fidelity. Preserve OMML, drawings, tracked content and formatting; do not rebuild unsupported rich content silently.
- Exporter repair: confirm the actual VS Code Markdown PDF stylesheet defines the intended `.page` behavior before proposing `<div class="page"></div>`. A Chromium substitute must be identified as a different export route.
- Failures: identify blocked checks, affected pages/figures and partial results. No fabricated extraction, render or success report.

## Verification and completion model

1. **Static/source reviewed:** files, links, schemas and policy text agree with inspected sources. This can be completed without OpenClaw.
2. **Behavior evaluated:** fresh-context scenarios test whether the instructions preserve scope and correctly distinguish evidence. These are model behavior tests, not OpenClaw integration tests.
3. **Runtime qualified:** selected-agent discovery, resource delivery, actual parser/render output and negative paths exercised on a named OpenClaw version and host. This remains blocked until an installation is separately authorized/available.

Do not call the whole adaptation runtime-ready because levels 1–2 pass. Keep document-skill-port and runtime work pending in `TODO.md` until their actual gates pass. No build/test/lint commands presently exist in this repository; any future validation artifacts or commands must be described as new, not inherited infrastructure.

## Explicit non-goals and approval boundary

No edits to Hermes source skills, installed profile skills, learner documents, profile/memory files or OpenClaw configuration. No package/MCP installs, remote writes, publishing, commits, pushes, generic helper vendoring or course-policy generalization under this proposal. Existing files must be archived at unique `archive/<timestamp>/<repo-relative-path>` paths with matching hashes immediately before any approved edit.

Researcher-proposed choices subsequently approved for source-only implementation: native-first/conditional-tooling architecture; technical-reference placement; unchanged four-skill install surface; separate runtime qualification; optional rather than mandatory third-party tools. Runtime installations and third-party integrations still require separate approval.

## Sources

[1] https://docs.openclaw.ai/tools/pdf
[9] https://raw.githubusercontent.com/NousResearch/hermes-agent/e29c42a8f5a4d4fcaf192017a43a111076261525/skills/productivity/docx/scripts/docx_validate.py
[10] https://raw.githubusercontent.com/NousResearch/hermes-agent/e29c42a8f5a4d4fcaf192017a43a111076261525/skills/productivity/docx/scripts/docx_read.py
[11] https://raw.githubusercontent.com/NousResearch/hermes-agent/e29c42a8f5a4d4fcaf192017a43a111076261525/skills/productivity/pdf/scripts/pdf_page_image.py
[12] https://raw.githubusercontent.com/NousResearch/hermes-agent/e29c42a8f5a4d4fcaf192017a43a111076261525/skills/productivity/pdf/scripts/_raster.py
[13] https://raw.githubusercontent.com/NousResearch/hermes-agent/e29c42a8f5a4d4fcaf192017a43a111076261525/LICENSE
[14] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/agents/tools/pdf-tool.ts
[15] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/extensions/document-extract/document-extractor.runtime.ts
[16] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/agents/sessions/tools/read.ts
[17] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/agents/sessions/tools/ls.ts
[18] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/agents/sessions/tools/edit.ts
[19] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/agents/tools/image-tool.ts
[20] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/agents/tools/installed-skill-tools.ts
[21] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/skills/workspace-skill-read-path.ts
[22] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/docs/cli/skills.md
[23] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/docs/tools/exec.md
[24] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/src/agents/shell-utils.ts
[25] https://api.github.com/repos/openclaw/openclaw/git/trees/1b27dd68d0574b47098b6a1b670836795c8749e5?recursive=1
[26] https://github.com/openclaw/openclaw/blob/1b27dd68d0574b47098b6a1b670836795c8749e5/skills/nano-pdf/SKILL.md
[27] https://github.com/gavrielc/Nano-PDF/blob/9b9ddae5833c72d19a28ce2a5712a2e6f35870be/nano_pdf/ai_utils.py
[28] https://github.com/gavrielc/Nano-PDF/blob/9b9ddae5833c72d19a28ce2a5712a2e6f35870be/nano_pdf/pdf_utils.py
[29] https://github.com/steipete/summarize/blob/ac39889e961b4fc348ce1474e1e4d5ab01165825/src/markitdown.ts
[30] https://github.com/UseJunior/safe-docx/blob/8ecc724811b72c377438deae5f4b9144c5e8d418/skills/docx-editing/SKILL.md
[31] https://github.com/UseJunior/safe-docx/blob/8ecc724811b72c377438deae5f4b9144c5e8d418/packages/docx-mcp/src/tools/export.ts
[32] https://github.com/UseJunior/safe-docx/blob/8ecc724811b72c377438deae5f4b9144c5e8d418/packages/docx-core/src/primitives/validate_document.ts
[33] https://github.com/UseJunior/safe-docx/blob/8ecc724811b72c377438deae5f4b9144c5e8d418/packages/safe-docx/LICENSE
[34] https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/pdf/SKILL.md
[35] https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/pdf/LICENSE.txt
[36] https://github.com/K-Dense-AI/claude-scientific-skills/blob/593377bb048752abb0152deab9fbb1083a6087df/skills/citation-management/SKILL.md
[37] https://github.com/K-Dense-AI/claude-scientific-skills/blob/593377bb048752abb0152deab9fbb1083a6087df/LICENSE.md
[38] https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/docx/LICENSE.txt
