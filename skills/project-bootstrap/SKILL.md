---
name: project-bootstrap
description: Initialize or reconcile a project's agent working environment across Codex, Cursor and Claude Code. Use when starting a new repository, onboarding an existing repository or its fresh cloud workspace, or explicitly asked to add shared skills and project knowledge. Select relevant skills, preserve existing instructions, and verify discovery.
---

# Project bootstrap

Coordinate existing skills; don't replace their workflows or add template clutter.

## 1. Identify the scope

- Use the owner's chosen repository, checkout and environment. Read applicable root/nested AGENTS.md, CLAUDE.md, Cursor rules, README, existing skill/knowledge routing, tracked structure, actual entry points, tests and invariants. Avoid secrets, personal data, builds and unrelated projects.
- Distinguish empty/new repo, existing project, and fresh cloud checkout of an already configured project. Preserve tracked and uncommitted work, local instructions, branch and hooks. Scope a short plan: existing evidence, useful missing skills by client, proposed files/checks, skips and conflicts. If asked for inspection only, report without writing; if asked to adopt, implement that scope and validate.
- Do not run remote installers or unreviewed commands, create accounts, credentials, infrastructure, dependencies, hooks, commits, PRs, deploys, CI jobs or permissions merely because bootstrap was requested. Follow explicit authorization; ask about consequential conflicting rules.

Optional read-only helper from the installed skill folder:
`python scripts/inspect_project.py --repo <checkout> --client codex --intent orientation`.
Repeat client/intent flags as needed; pass `--home <explicit skills home>` only when authorized to inspect known user-level skill metadata. This conventional-path inventory is not proof of active-client discovery; still read actual project instructions.

## 2. Select, don't duplicate

| Project evidence and requested work | Route |
| --- | --- |
| Durable capabilities, decisions and cross-chat orientation | `okf-capabilities` and its starter; reuse existing wiki. |
| Complex code navigation or explicitly requested repository index | `repo-index-factory`; delegate generator/templates, adapt real layers/skip paths. |
| Durable design or risk-review gap | Reuse existing project skill; tailor corresponding factory template only to actual invariants. |
| Real domain model or ontology | Concept-map template; otherwise skip. |
| Performance change or claim | `performance-journey-validation` matched complete workflow; not an unrelated feature gate. |
| No implemented behavior | Truthful minimal routing; don't invent architecture, tests, deployed state or capability cards. |

Find existing skills by frontmatter name, directory, bytes and provenance across selected client user/project paths. A project wrapper may intentionally specialize a shared skill; inspect and preserve it. Don't install duplicate names or overwrite conflicts blindly. Prefer one user-level package per client/environment for an explicitly selected missing shared skill; use a repo copy only for needed project distribution or fresh cloud fallback. Copy complete package and references from an authorized, exact upstream revision; record version/commit and content identity. Don't automatically fetch or run third-party code.

## 3. Adopt lean project knowledge

- Merge missing useful guidance into existing AGENTS.md (or existing convention), preserving owner rules. Claude Code can append a single root `@AGENTS.md` import if needed; respect existing memory instructions and no duplicate import. Cursor's project rules remain intact.
- Use the existing OKF capability index, cards, schema, decision history and validator. If scoped to create them, use the OKF card template, real paths and observed behavior. Empty repo: minimal index stating no implemented capabilities, no fictional cards. Add a small project-appropriate validation check for index/card/reference/frontmatter when a new bundle warrants it and no existing validator; avoid unnecessary dependencies. Route AGENTS to actual paths/command.
- Reuse existing repository index; use factory for initial scaffolding, not a second generator. Before wiring hooks or CI, review scope, skip secrets/data/builds and preserve current hooks. Defer unnecessary large generated index in small/empty repo. Tailor only relevant templates and resolve placeholders.
- One project source of truth. Route client entry points to it; where mirrors are genuinely needed, maintain byte parity with validation; preserve intentional specializations.

## 4. Validate and leave a receipt

Check diff against authorized scope, preserved instructions and hooks, actual reference paths/frontmatter, duplicate names, relevant project/wiki/index validators. Repeat the workflow: no duplicate installs/imports or unnecessary rewrites. In each selected **available** client confirm discovery/invocation at the intended checkout: Codex `$project-bootstrap`, Cursor ask agent to use it, Claude Code `/project-bootstrap` plus `/memory` if applicable. Static path inspection is not client invocation. A separate cloud workspace does not inherit laptop user-level installs, credentials or edits; verify environment/checkout and install separately or use a checked-in fallback.

For later implementation inspect complete diff including new files; update affected OKF cards in same PR with actual validator receipt or specific no-change reason. Apply proportional correctness/authorization gates; independent risk review for critical work; UI usability/accessibility and actual entry-point tests for interface changes; matched complete-journey benchmark for performance changes. Do not imply independent/device/live tests or merge/deploy approval without evidence. PR first description line `Created by: <agent name>`, configured project/client name, not impersonation.

Report exact upstream/project revisions, new/reused/skipped items, discovery evidence vs unknown, checks/results and unresolved gaps. See [receipt](references/bootstrap-receipt.md).
