---
name: bmad-doc-sync-audit
description: 'Audit post-change synchronization between shipped code/schema and BMAD planning/process artifacts (project-context, decision-log, retrospective, traceability, sprint-status, links, and portable paths). Use after any mid-sprint or post-feedback code change, or when the user says "audit doc sync", "check document drift", or "run doc sync audit".'
---

# BMad Document-Code Sync Audit (`bmad-doc-sync-audit`)

## Overview

A custom BMAD v6.12.1 workflow created for the `group-room-booking` course project to prevent **post-change document drift** — the exact failure mode warned by Lesson #6 ("同步文档是纪律") and Course Red Line #1 ("实现了没回头改文档"). Whenever code, database schema, or user feedback changes business rules, this workflow runs a deterministic audit script against live code invariants and repository artifacts, reports structured findings, guides targeted repairs, and re-verifies a zero-drift PASS state.

## On Activation

1. Resolve customization:
   `.venv/bin/python _bmad/scripts/resolve_customization.py --skill .agents/skills/bmad-doc-sync-audit --project-root . --key workflow`
   On failure, read `{skill-root}/customize.toml` and `{project-root}/_bmad/custom/bmad-doc-sync-audit.toml` directly.
2. Execute each entry in `{workflow.activation_steps_prepend}` in order.
3. Load `{workflow.persistent_facts}` as foundational constraints.
4. Load project config via `.venv/bin/python _bmad/scripts/resolve_config.py --project-root .` and stay in `{communication_language}` (`Chinese`).
5. Execute each entry in `{workflow.activation_steps_append}` in order.

## Workflow Steps

### Step 1: Run Deterministic Sync Audit

Execute:

```bash
.venv/bin/python .agents/skills/bmad-doc-sync-audit/scripts/audit_doc_sync.py \
  --project-root . \
  --output docs/evidence/bmb-doc-sync-audit/latest-audit.json
```

The script inspects seven deterministic checks without mutating frozen Experiment A archives or historical SHA-256 verification bundles:

1. **Schema & Business Rule Sync**: Reads `SCHEMA_VERSION` from `booking_app/db.py` and minute-precision check (`start_at % 60 = 0`) from `booking_app/schema.sql`, verifying `project-context.md` and `README.md` reflect the live schema version, arbitrary-minute intervals, `08:00–22:00` opening window, and minimum 3 attendees.
2. **Decision Log Integrity**: Parses `decision-log.md` headings (`## D-NNN`), verifying the header summary count matches actual decision entries and flagging entries still labeled “待实现” in headings without completed verification status.
3. **Retrospective Completeness**: Checks `retrospective.md` for stale “尚待实施” contradictions, planning-depth rationale, net-benefit reversal conditions, concrete `project-context` rule interception cases, and course reference citations.
4. **Traceability Currency**: Verifies `docs/traceability.md` maps latest decisions (including v7 `D-024`/`D-025`) and references current v7 NFR-03 performance evidence.
5. **Sprint & Epic 4 Tracking Closure**: Checks `sprint-status.yaml` for stale `open` action items on completed epics and checks `docs/evidence/epic-4-work-events.jsonl` covers all Epic 4 stories (`4-1` through `4-5`).
6. **Core Markdown Link Integrity**: Checks relative links across active course/planning/process Markdown documents (excluding immutable raw review dumps) to catch broken links.
7. **Portable Path Hygiene**: Scans active planning documents and story cards for non-portable host absolute paths (`/Users/...` or `C:\...`).

### Step 2: Triage and Repair Findings

- Group reported findings by severity (`error` vs `warning`).
- Update only active living documents (`project-context.md`, `decision-log.md`, `retrospective.md`, `docs/traceability.md`, `sprint-status.yaml`, `README.md`, story cards, pointer docs).
- **Never rewrite** frozen Experiment A originals (`docs/experiments/run-20261112/originals/`) or historical commit-pinned verification reports.

### Step 3: Re-Audit and Record Evidence

Re-run `audit_doc_sync.py` after repairs. Gate passes only when `summary.errors == 0` and `gate == "PASS"`. Save before/after JSON evidence under `docs/evidence/bmb-doc-sync-audit/`.

## On Completion

Summarize resolved drift items and remaining warnings in `{communication_language}`, then execute `{workflow.on_complete}` if configured.

## Headless Mode

When run with `--json` (or invoked from `bmad-build`'s `on_complete` hook), emit machine-readable JSON with `gate` (`PASS` / `FAIL`), `summary`, and `findings[]`, exiting `0` on `PASS` and `1` on `FAIL`.
