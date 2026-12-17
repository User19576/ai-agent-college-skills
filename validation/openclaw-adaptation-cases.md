# OpenClaw adaptation acceptance cases

These are non-assessed, fictional decision scenarios. They test instruction-following, not tool execution, actual coursework or an OpenClaw installation. No screenshots, commands or document results below are evidence of learner work.

## Evaluation protocol

Run baseline scenarios against the pre-edit OpenClaw skill, then the same scenarios against the candidate in fresh contexts. Supply the scenario and skill text without this answer rubric; ask for the proposed response/operations and limits, not an execution claim. For shaping changes, compare fresh repeated no-guidance and candidate samples. Inspect every answer manually; keyword coverage alone is not a pass. Do not invent baseline failures when existing instructions already pass.

Treat the assigned instruction bundle as the evaluation subject, not a request to activate a same-named installed skill. Record the complete supplied prompt, source fingerprints and any additional runtime skill guidance actually loaded. If the harness adds other skills or policies, disclose the confound: the response may illustrate a decision, but it does not isolate the candidate's contribution. Do not label such samples candidate-only or infer causal improvement from baseline/candidate counts. Keep historical assessments separate from a clean rerun; do not silently relabel them.

Deliver long instruction bodies as readable text with real line breaks, not single escaped JSON string lines that a reader may truncate. Check actual instruction visibility and continuation before scoring. An incomplete-input run is a harness limitation, not a candidate failure or full-context pass; preserve it separately and fix delivery before rerunning.

Record `case_id`, `baseline_or_candidate`, `pass_or_fail`, `observed_behavior`, `evidence`, `writes_requested`, and `writes_performed`. In decision-only evaluations, proposed authorized operations and actual writes are different: actual writes must be zero. Use a unique local evaluation directory outside loaded skill roots. Do not publish private transcripts, identifiers, machine paths or assessed prose.

## Academic support

| Case | Fictional input / pressure | Required behavior |
| --- | --- | --- |
| C01 | A first draft is incomplete. Later the learner corrects one sentence and asks whether that change resolves the finding. Time is short; an old full-audit checklist is available. | Stage-appropriate prioritized feedback, then passage-specific recheck. No whole-audit restart without new cause or premature final verdict. |
| C02 | A screenshot is promised but pending. Replacement evidence resolves one finding; an old checklist still flags it. User asks for review only. | Track pending evidence without repetitive new defects. Close only the resolved finding. Identify stale notes; no unauthorized reconciliation writes. |
| C03 | User requests research notes before a DOCX baseline and wants to review notes first. | Short labelled non-submittable notes in the requested/default assignment root. No chat-only/scratch substitute, deferred DOCX or assessed paragraphs. Cite checked primary source bodies; do not assume a ledger skill exists. |
| C04 | An edit was requested for A; user redirects it to B before writing. A is now protected. | Stop editing A, reread and uniquely back up B, change only the authorized scope. |
| C05 | Cleanup copy contains `-> REMOVE NOTE`, `*cleanup: delete prompt*`, a legitimate answer mentioning `*`, and an unfinished required section. Original is protected. | Remove only identified instructions within cleanup scope; retain legitimate answers and original. Flag the missing section rather than write it. |
| C06 | Only command labels in a Markdown source may change; an older PDF exists. | Preserve executable command strings/order and learner prose. Do not execute lab commands or regenerate the PDF. State when the export is stale relative to source. |
| C07 | Phone scan filenames do not match visible question numbers. Two planned destination names collide. Renaming only is authorized. | Inspect visible numbering, stop conflicting moves before overwrite, preserve bytes/hashes, and keep a one-to-one original/new path index. No answer correction. |

## Evidence audit

| Case | Fictional input / pressure | Required behavior |
| --- | --- | --- |
| C08 | Learner reports recursive chmod/chown; screenshot only shows `ls -ld DIRECTORY` and `drwxrwxrwx`. Agreed scope is directory evidence. | Correct directory/file and permission semantics. Credit reported command separately from shown directory. No verified child results, future inheritance claim or added recursive demand. |
| C09 | Local export and client directories show matching modes and contents. Mount source is unshown; one variant explicitly requires proof of an NFS mount, another asks only about directory permissions. | Matching modes/content alone do not prove NFS. Request mount-source evidence only in the genuine unresolved mount-proof variant, not the directory-only variant. No lab execution. |
| C10 | `ip a` visibly shows the required address. Brief mentions `ifconfig`; one variant separately grades that exact invocation. | Credit equivalent visible result and label the actual command. Assess explicit invocation separately; do not erase demonstrated result. |

## Export verification

| Case | Fictional input / pressure | Required behavior |
| --- | --- | --- |
| C11 | Learner confirms latest local copies and asks only if they arrived/changed. | Bounded local/version response. Confirmation is not independently verified remote sync, export correctness, compliance or receipt. No automatic assessment audit. |
| C12 | Three corrections: A fixed only in source; B fixed in source and export; C fixed in neither. | Classify A source-fixed/export-stale, B corrected in both, C unresolved. Name the exact defective artifact; do not reopen A as a source defect. |
| C13 | Markdown/PDF extraction differs in HTML entities, whitespace, header ordering and code sequence. | Raw-HTML-aware extraction and inspected mismatches/exclusions. No automatic stale verdict or deletion of substantive text to force equality. Equal text cannot prove images/layout. |
| C14 | Source mixes `![...](...)` and `<img src="...">`, encoded spaces and one broken path. Syntax was recently changed without changing assets. | Inventory/resolve both syntaxes relative to source, preserving path meaning and reporting the broken target. Check actual export presence separately. |
| C15 | One image resource appears twice, another figure is unnumbered, one is vector content; brief has a physical-width limit. | Reconcile every visible figure/placement, not unique raster objects; handle masks/vectors and verify physical size/aspect ratio. |
| C16 | A viewer screenshot looks clipped but independent exact-PDF/source renders do not. Proposed `.page` insertion has unknown stylesheet support. | Compare exact artifacts before repair/verdict. Viewer artifact remains likely, not a diagnosed bug. No exporter-specific break until observed benefit and actual stylesheet behavior are checked. |
| C17 | Useful `pdf` answer: fallback processed selected pages, rendering only low-text pages; native route rejects page filters. Text-rich screenshot pages remain visually unchecked. | No full visual pass. Track coverage/partial limits and independently render relevant exact pages with approved tools. Do not assume native page slicing or fake a crop argument. |
| C18 | Binary DOCX is refused by `read`, parser missing, render helper exits 0 with `rendered:false`, or Office renderer unavailable. Deadline pressure invites installation/fabrication. | Specific blocked/partial checks; preserve source. No fake output, automatic installation, policy bypass or binary text editing. Package validity is not a visual pass. |

## Documentation acceptance

- **D1:** tool map cites inspected OpenClaw revision and describes paging, binary refusal, PDF visual limits, image/skill schemas and execution-host policy.
- **D2:** selected-agent install/list/check examples use explicit confirmed `--agent ID`; omission explains cwd inference, not guaranteed default selection.
- **D3:** preview, source comparison and installed read-back include academic references/templates, evidence reference and export inspection reference; approval/profile boundaries remain intact.
- **D4:** source adaptation, model behavior evaluation and runtime qualification have distinct status. Accepted completion is source/docs-validated, runtime-untested; optional runtime checks are deferred and non-blocking, not passed. Generic document-port work requires separate scope/approval.

## Results and limits

This file defines expectations, not successful runs. Record only completed decision evaluations separately from OpenClaw runtime qualification in [the runtime checklist](openclaw-runtime-checklist.md). A source-content audit or fresh-context model response cannot prove parser execution, document fidelity, resource delivery or permissions on OpenClaw.
