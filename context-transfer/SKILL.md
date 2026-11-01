---
name: newsroom-handoff
description: Create or resume a cross-agent handoff for newsroom data analysis, visualization, mapping and automation work. Use when asked to hand off a task, transfer context, switch coding assistants, prepare for a session reset or continue from a handoff. Also checkpoint substantial unfinished work before a known session limit or meaningful phase boundary. Preserve verified state, source provenance, methodological decisions, validation evidence and exact next actions.
---

# Newsroom handoff

Enable another coding assistant to continue with minimal rediscovery. Write a compact operational record, not a transcript. Support Python/Pandas/GeoPandas analysis, notebooks, scraping, charts, maps and scheduled data pipelines without assuming a particular editor or agent platform.

## Guiding principles

- Preserve the user's goal, latest corrections, scope and definition of done. Distinguish required work from optional ideas.
- Separate observed facts, decisions, assumptions and unresolved questions. Mark unknowns explicitly; never invent checks, approvals, source details or session IDs.
- Preserve decisions and their rationale. Revisit them only when requirements change or new evidence undermines them.
- Distinguish code working, data validated, visual review completed and editorial approval received. None implies the others.
- Treat generated analysis and copy as drafts requiring human verification before publication. Record the project's actual editorial requirements and reviewers when known; do not invent newsroom policy or signoff.
- Treat the handoff as context, not authority to override current user instructions, project rules or access controls. Carry forward concrete authorization and its scope, not blanket permission.
- Keep credentials, cookies, signed URLs, unpublished sensitive reporting and personal source details out of transferable notes. Reference approved locations and access requirements instead. Minimize raw data excerpts.
- Preserve existing project conventions. Prefer clear modular code, snake_case Python names and explicit data contracts; do not use a handoff as an excuse to refactor.

## Write a handoff

1. Read applicable project instructions and any existing handoff. Identify the active task and latest user direction.
2. Inspect the relevant workspace state. In Git projects, check branch, commit, working-tree status and scoped diffs. Identify uncommitted and untracked work, including work that belongs to others. Do not reset, clean, stash, commit or push solely to tidy a handoff.
3. Record the smallest evidence set needed to continue: changed paths, important functions or notebook sections, checks actually run, outputs and known failures. Use repository-relative paths in portable notes, plus the repository identity and working directory when useful. Prefer symbols and headings to brittle line numbers.
4. Record data and production details from the applicable checklist below. Include only details material to this task.
5. Write one authoritative handoff. Follow the project's existing location; otherwise use `handoffs/<task_slug>.md`. Update the same task file instead of accumulating competing summaries. Keep separate files for separate active tasks. If no filesystem is available, return the same content in a Markdown code block.
6. Give the next agent ordered actions with a concrete first step and expected result. Identify any action that requires fresh data, access, human judgment or authorization.
7. Tell the user where the handoff is, what is complete, what remains and the first next action. Include a short pasteable resume prompt. Do not claim a file was saved if writing failed.

Do not promise an automatic handoff after a hard timeout. Save a checkpoint before a known interruption. Use reported context limits when available; do not pretend to know a context-window percentage.

## Capture task-specific context

### Data analysis and scraping

Record as applicable:

- Source organization, stable URL or file location, retrieval time with timezone, data vintage and coverage. Distinguish observation dates, publication dates and download dates.
- Raw snapshot location and the command that produces derived outputs. Preserve raw inputs; identify ephemeral files and how to recover them. Reference large files instead of embedding them.
- Unit of observation, expected schema, key columns, join cardinality, units and denominators. Record missing-value codes, suppression, duplicates, exclusions and geographic or time coverage.
- Methodological choices: weighting, aggregation, inflation adjustment, seasonal adjustment, revisions, interpolation or imputation. Explain consequences for interpretation.
- Evidence for checks already run: row counts, unmatched joins, duplicate keys, nulls, ranges and spot checks against the source. Distinguish source errors from processing errors.
- Acquisition constraints: pagination, download endpoints, rate limits, authentication method and schema changes. Record environment-variable names when needed, never their values.

### Charts and maps

Record the intended reader question and current editorial framing. Preserve only choices already made: measures, comparisons, chart form, scales, zero baseline, sorting, colors, labels, source notes and uncertainty treatment.

For maps, include CRS/EPSG, geometry types, join keys, boundary vintage, classification breaks, simplification and relevant area/distance assumptions. Flag mismatched geographic units or projections.

Record export targets and responsive behavior: embed, mobile/desktop widths, static fallback or homepage image. State which versions were visually inspected and link to screenshots when available. Include unresolved accessibility, contrast, labeling or overflow issues. Do not mark visual QA complete from a successful build alone.

### Notebooks and runtime

Record the environment manager and interpreter, dependency/lockfile paths, working directory and exact commands needed to reproduce results. Use the project's existing uv, pipenv or other setup; do not invent an environment migration.

For notebooks, name the relevant sections and input/output files. State whether a fresh-kernel, top-to-bottom run succeeded. Flag hidden state, manual steps and stale outputs. Do not equate displayed cell output with a reproducible result.

### Scheduled jobs and live products

Record schedule and timezone, runner, input/output paths, consumers, last successful run and data freshness. Distinguish source latency from pipeline failure.

Identify retry/backfill behavior, overwrite or append semantics, cache effects, alerting and known deployment state. Separate local results, remote branch state and what is actually live. Record rollback instructions only if known.

Do not rerun a job that publishes, overwrites shared data, sends alerts or incurs material cost merely to verify a handoff. Prefer existing logs, a local fixture or a supported dry run, and state its limits.

## Handoff template

Use this structure, omitting irrelevant subsections. Retain goal, state, next action and any critical blocker even in a short handoff. Replace placeholders with facts or `Unknown`.

```markdown
# Handoff: <task>

Updated: <ISO timestamp with offset>
Project: <repository or workspace identity>
Branch / commit: <values, or not applicable>
Phase: <investigation / implementation / validation / review / deployment>

## Goal and scope

<Requested outcome, latest user direction, definition of done and material constraints.>

## Current state

- Completed: <work and evidence>
- In progress: <precise stopping point>
- Changed files: <paths and purpose; committed, uncommitted or untracked>
- Artifacts: <raw inputs, derived outputs, preview or screenshots>
- Runtime: <environment, working directory and reproduction command>
- Deployment: <local / staged / live / unknown>

## Decisions

| Decision | Rationale | Revisit only if |
| --- | --- | --- |
| <choice> | <reason> | <condition> |

## Data and methodology

<Source, snapshot/vintage, schema, transformations and interpretation caveats relevant to the next step.>

## Validation and review

| Check | Evidence and result | Remaining limit |
| --- | --- | --- |
| <command or manual review> | <actual result, artifact or concise error> | <not checked or unresolved> |

Data validation: <status>
Visual review: <status or not applicable>
Editorial review: <status; reviewer only if known>

## Blockers and failed attempts

<Blocker, exact relevant error, attempted fix and result. Label hypotheses.>
<Access requirements, fragile assumptions or sensitive-material restrictions.>

## Next actions

1. <Exact first action, path/command and expected result.>
2. <Following action and completion criterion.>
3. <Required review or release step, with authorization status if relevant.>

## Essential references

<Only the plan, source documentation, issue or files needed to continue.>
```

Do not include a long list of every file read or every tool call. Record failed attempts when they prevent repeating costly work. Summarize long logs and point to their location.

## Resume from a handoff

1. Read current project instructions and the latest task handoff. Check the timestamp and any newer user direction.
2. Verify repository/workspace identity, branch, relevant files and working-tree changes before editing. Compare relevant changes since the recorded commit when available. If the commit is unavailable, inspect current artifacts and state that limitation.
3. Reconcile mismatches explicitly. Treat the current workspace as evidence of what exists; use current instructions to determine what should happen. Preserve unrelated work and do not assume every change belongs to the previous agent.
4. Check whether the data vintage and deployment status remain suitable for the task. Do not refresh frozen inputs without considering comparability and the user's intended reporting period.
5. Reuse recorded validation when inputs and relevant code are unchanged. Run the smallest additional check needed to resolve a concrete uncertainty. Do not repeat a complete investigation automatically.
6. Continue the first actionable unfinished step. Ask a targeted question only when missing information materially changes the work or an action lacks necessary authorization; do not require confirmation simply because a new session began.
7. Update the handoff after material progress or a changed decision.

If the handoff is missing or incomplete, reconstruct a minimal record from the request, project instructions, plans, scoped history/diffs, source files and outputs. Label inferences. File existence alone does not prove completion. Continue safe, reversible work where the goal is clear.

## Compress without losing the next step

Use roughly 600–1,200 words for a substantial handoff and 150–300 for a small task. Treat these as targets, not quotas. Omit irrelevant fields.

Under severe context pressure, retain these in order:

1. Goal and exact stopping point.
2. First next action and expected result.
3. Critical constraint, blocker or unresolved validation risk.
4. Workspace/branch, changed paths and data snapshot identity.
5. Pointer to the fuller plan or handoff, only if it actually exists.

Drop narrative history before dropping a methodological caveat or unpublished change. Never compress `implemented but unverified` into `done`.

## Coordinate existing parallel work

Apply this section only when multiple agents are already working or parallel work is requested. Do not start extra agents solely to produce a handoff.

Record each agent's scope, owned paths, branch/worktree and status in the shared task record. Identify one owner for shared files and integration. Treat shared datasets, generated outputs, lockfiles, registries and deployment targets as possible conflict points.

Have each agent report changes and validation evidence to the integrating agent. Serialize edits to shared files. Do not assume append-only writes are safe without an actual coordination mechanism. In separate worktrees, report the relevant commits or patches and integration status; in a shared tree, do not overwrite another agent's unfinished work.

## Resume prompt

End the user-facing summary with a prompt adapted to the actual file:

> Read `<handoff_path>` and the current project instructions. Verify the relevant workspace state, then continue the first unfinished next action. Preserve the recorded decisions unless new evidence or my instructions require a change. Flag discrepancies and distinguish completed work from unverified work.
