# College skills for Claude Code

A complete harness-specific adaptation of four Hermes coursework workflows. These skills grew from one learner's course; they are not general academic policy. Read the current brief and preserve learner authorship.

## Commands

- `/college-skills:academic-assignment-support`
- `/college-skills:assessment-evidence-audit`
- `/college-skills:assignment-export-verification`
- `/college-skills:completed-assignment-cleanup` — explicitly user-invoked, after learner-confirmed completion.

Review workflows may also load when relevant. Loading a skill is not edit permission. References/templates live inside each skill and resolve from `${CLAUDE_SKILL_DIR}`, not the coursework working directory. No third-party PDF/DOCX skills, document converters, hooks, servers, automatic installs or extra permissions are bundled. Do not write durable user notes into the plugin cache.

## Installation and status

Use the repository README's [Claude Code installation instructions](https://github.com/User19576/ai-agent-college-skills/blob/main/README.md#claude-code-installation) for manual setup, updates and the copyable agent prompt. The separate [agent installation procedure](https://github.com/User19576/ai-agent-college-skills/blob/main/installation/FOR_CLAUDE_CODE.md) is for the agent carrying out an approved installation. A main-branch URL is not evidence that this package is available remotely; verify and review the exact published revision before installation.

Initial version: `0.1.0`. Source/packaging validation is recorded in the repository's `validation/claude-code-adaptation-results.md`; runtime loading, installation and document/exporter qualification are separate gates, not established by this README. No persistent install or publication has been performed by building this bundle.

Status update, 2026-12-16: all 23 structural tests and both strict validators passed again with Claude Code `2.1.339`; the checker review gaps are fixed and the three auto-invoked descriptions include concrete triggers. The user also supplied a source review attributed to Claude Code using Sonnet 5.5 reporting no source blockers, no file writes and no validator reruns. This is not a successful runtime test, proof of improved automatic selection or publication. The repository evidence record's current-status addendum distinguishes these facts from earlier historical checkpoints. Root `CLAUDE.md` remains user-maintained and is not changed by installing these skills.

The full MIT license is included in this subtree.
