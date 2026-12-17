# CLAUDE.md

Guide for Claude Code (claude.ai/code) working in this repo.

## Commands

No build, lint, or CI config. No application manifests or lockfiles introduced. Only verified checks are Claude Code bundle checks (run from repo root; last passed 2026-12-16 on Claude Code `2.1.339`):

```sh
python -m unittest discover -s validation -p 'test_claude_code_bundle.py' -v   # 23 structural tests
python validation/check_claude_code_bundle.py --scope all                     # pinned bundle contract
claude plugin validate --strict ./claude-code-skills                          # plugin manifest/schema
claude plugin validate --strict .                                             # marketplace catalog
```

Limits: Python checker = standard-library structural validation only. Not YAML parser, behaviour evaluator, renderer, or installer. Passing does not prove runtime loading, skill invocation, document/exporter behaviour, or successful installation.

Gitignored: `/archive/` (snapshots, never stage), `/tests/`, `/audits/`, `/.superpowers/`, `/SUGGESTIONS.md`, `/.claude/settings.local.json`, Python `__pycache__/`, `*.pyc`, and `*.pyo`. Shared `.claude/settings.json`, skill sources, and plugin/marketplace manifests remain eligible for versioning. No `tests/` directory in current tree.

## Architecture

Docs-and-skills collection, not program. Each skill = `SKILL.md` with YAML frontmatter (`name`, `description`, `version`, `author`, `license`, `metadata.hermes` in Hermes source), optional `references/` and `templates/`.

- **Three skill trees, one behaviour.** Same four workflows in:
  - `skills/`: Hermes source. Develop and review here first.
  - `openclaw-skills/`: OpenClaw adaptation, uses OpenClaw tool names. Installed per agent workspace.
  - `claude-code-skills/skills/`: Claude Code plugin copies (`claude-code-skills/.claude-plugin/plugin.json`, plugin `college-skills` 0.1.0). Root `.claude-plugin/marketplace.json` points to `./claude-code-skills` (marketplace `user19576-college-skills`). Cleanup user-invoked only; no hooks, servers, permissions, or dependencies bundled.
  - Four workflows: `academic-assignment-support`, `completed-assignment-cleanup`, `assessment-evidence-audit`, `assignment-export-verification`.
- **Target trees may lag Hermes.** Adaptations = follow-up phases tracked in `TODO.md` (completed work in `COMPLETED_TODO.md`). Don't develop all harness versions in parallel by default. Keep settled behaviour, but use each harness's native tools; ready Hermes skill does not prove OpenClaw or Claude Code runtime support.
- **Validation layered, kept separate.** `validation/` holds acceptance cases, results, runtime checklists per harness, plus Claude checker and tests. Status recorded per level:
  - OpenClaw: **source/docs-validated, runtime-untested**. Runtime checklist optional future work.
  - Claude Code: source and packaging checks pass; runtime gates (temporary loading, invocation, PDF/DOCX/exporter, persistent install/update/removal) not passed. Don't describe unexecuted checks as passes.
- **Install docs part of product.** `README.md` documents routes for all three harnesses. `installation/FOR_HERMES.md` uses direct GitHub skill installs without a clone. `installation/FOR_OPENCLAW.md` obtains a reviewed checkout after approval and installs local skill directories. `installation/FOR_CLAUDE_CODE.md` uses the scoped plugin/marketplace route; temporary `--plugin-dir` loading is separate development/qualification, not persistent installation. Each agent-assisted route has its own approval gate. Tool maps: `installation/OPENCLAW_TOOLS.md`, `installation/CLAUDE_CODE_TOOLS.md`. `installation/PROFILE_SUGGESTIONS.md` = optional Hermes SOUL/USER/MEMORY examples. Change to one usually needs matching changes in the others.
- **Design rules in `DESIGN_PRINCIPLES.md`.** Main ones: start from current brief, keep learner's work theirs, separate claims from evidence, check actual deliverable, preserve record, disclose actual assistance.

## Project rules (from AGENTS.md)

- **Archive before editing.** Before changing any existing project file, copy current bytes to `archive/<timestamp>/<repo-relative-path>`, compare source and snapshot hashes, never overwrite earlier snapshot. New files need no snapshot.
- **Publishing needs explicit approval.** Remote: `https://github.com/User19576/ai-agent-college-skills`. Check remote branch before claiming anything pushed. Exact published catalog/plugin revision unverified, so don't run guide's remote install examples as if live. Commit, push, merge each need own approval.
- **Keep main branch and in-progress work separate.** Working tree has uncommitted OpenClaw and Claude Code work; preserve it when editing or committing.
- **Update `AGENTS.md`** when real skill layout, docs, or verified commands change. Record observed conventions, not predictions.

## Scope and publishing

- Repo not assessed work. Assignment AI-use rules apply when skill used on actual coursework, not when developing it.
- `skills/academic-assignment-support/references/standing-ai-use-rules.md` quotes one learner's brief and reported clarification. Don't present as general academic policy.
- Don't publish personal identifiers, machine paths, live assignment status, or one-off course exceptions as general guidance (see `DESIGN_PRINCIPLES.md` and `installation/PROFILE_SUGGESTIONS.md`).
- Bundled third-party skills (`humanizer`, `caveman`, Nous Research skills) linked, not vendored. Keep them that way.