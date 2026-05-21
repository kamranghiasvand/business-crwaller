# Business Rule Extractor Skill

## Purpose

Extract evidence-backed business rules from browser crawl evidence, page observations, form metadata, screenshots, DOM snapshots, network/console summaries, and user-provided documents. Use this skill when turning raw crawler outputs into structured candidate rules, workflow notes, entity notes, validation requests, and open questions.

## Inputs

Default paths:

- `state/visited-pages.jsonl`
- `state/discovered-pages.jsonl`
- `state/task-board.md`
- `state/open-questions.md`
- `evidence/screenshots/`
- `evidence/dom/`
- `evidence/forms/`
- `evidence/network/`
- `evidence/console/`
- `wiki/business-rules/`
- `wiki/workflows/`
- `wiki/entities/`
- `wiki/ingested-docs/`

Optional arguments:

```yaml
evidence_path: evidence/
wiki_path: wiki/
confidence_threshold: 0.70
include_inferred_rules: true
source_types:
  - dom
  - screenshot
  - form
  - network
  - user-doc
focus:
  - validations
  - workflow
  - permissions
  - calculations
```

## Extraction Workflow

1. Read assigned task brief and relevant page observation records.
2. Load referenced evidence files only as needed.
3. Identify candidate business rules, workflows, entities, roles, states, and validations.
4. Deduplicate against existing `wiki/business-rules/BR-*.md`.
5. Create new rule files or update existing ones.
6. Record confidence and uncertainty.
7. Add validation requests to `state/task-board.md`.
8. Add unresolved assumptions to `state/open-questions.md`.
9. Ask Wiki Curator to index updated files.

## Rule Categories

Extract these categories when supported by evidence:

- `validation`: required fields, allowed values, ranges, formats, uniqueness, conditional validation.
- `workflow`: steps, entry points, state changes, approvals, rejects, cancellations, reopen flows.
- `permission`: role visibility, editability, access restrictions, admin-only features.
- `calculation`: formulas, totals, scoring, fees, taxes, discounts, percentages, derived values.
- `threshold`: limits, caps, minimums, maximums, warnings, escalation thresholds.
- `document`: upload requirements, file type/size rules, mandatory attachments.
- `timing`: cutoffs, SLAs, deadlines, recurrence, grace periods, effective dates.
- `exception`: overrides, manual review, warning paths, blocked states.
- `data-dependency`: lookup tables, statuses, categories, regions, owners, business units.

## Rule File Naming

Use stable IDs and filenames:

```text
wiki/business-rules/BR-0001-short-slug.md
```

Do not renumber existing rules. Use the next available ID.

## Rule File Template

```markdown
---
id: BR-0001
title: Descriptive rule title
status: observed
confidence: 0.82
rule_type: validation
source_pages:
  - page-0007
evidence:
  - evidence/screenshots/session_0007_settings.png
  - evidence/dom/session_0007_settings.html
  - evidence/forms/session_0007_settings.json
screenshots:
  - evidence/screenshots/session_0007_settings.png
dom_snapshots:
  - evidence/dom/session_0007_settings.html
workflow: create-order
roles:
  - unknown
validation_method: direct-ui-observation
last_updated: YYYY-MM-DD
crawl_session: session-id
---

# BR-0001 — Descriptive rule title

## Description
State the rule in one or two precise paragraphs. Include conditions and scope.

## Evidence
- `path/to/evidence`: explain exactly what the evidence shows.

## Extraction Notes
Explain why the observation is interpreted as a business rule.

## Confidence Rationale
Explain directness, repetition, source reliability, and uncertainty.

## Validation
- Status: unvalidated
- Suggested checks:

## Open Questions
- `None` or concrete unresolved questions.

## Related Rules
- `None` or related rule IDs.
```

## Status Rules

The extractor may assign only:

- `observed`: directly seen in UI, form metadata, DOM, or user document.
- `inferred`: implied by UI behavior or indirect evidence.

Do not assign `validated`, `contradicted`, or `deprecated`; those belong to Validation Agent.

## Confidence Scoring

- `0.95-1.00`: direct evidence plus corroboration from repeated observations or authoritative docs.
- `0.80-0.94`: direct observation once, clear and specific.
- `0.60-0.79`: partial or indirect evidence; mark uncertainty.
- `0.40-0.59`: weak; add open question and usually avoid creating a rule unless useful for validation.
- `<0.40`: do not create a rule.

## Handoff to Validation Agent

Append task board item:

```markdown
| VAL-0001 | Validation Agent | high | queued | BR-0001 | Validate screenshot, DOM, and form support | |
```

## Quality Bar

A usable rule must include: rule ID, title, type, status, confidence, evidence path, source page, explanation, and at least one validation suggestion.
