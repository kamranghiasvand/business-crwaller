# Validation Skill

## Purpose

Validate candidate business rules against screenshots, DOM snapshots, form metadata, page observations, user-provided documents, and repeated crawl evidence. Use this skill when a rule needs to be confirmed, contradicted, narrowed, split, deprecated, or marked for user confirmation.

## Inputs

Default paths:

- `wiki/business-rules/`
- `wiki/validations/`
- `wiki/ingested-docs/`
- `state/visited-pages.jsonl`
- `state/failed-pages.jsonl`
- `state/blocked-pages.md`
- `state/open-questions.md`
- `evidence/`

Arguments:

```yaml
rules_path: wiki/business-rules/
evidence_path: evidence/
validation_mode: strict | balanced | exploratory
min_references: 1
contradiction_policy: flag | deprecate | split-rule
```

## Validation Workflow

1. Read assigned rule files.
2. Confirm referenced evidence exists.
3. Check whether each evidence item supports the rule text.
4. Compare screenshots, DOM, form metadata, and page observations.
5. Compare with ingested user documents when available.
6. Identify duplicates, contradictions, role-specific behavior, data-state conditions, and stale findings.
7. Update rule `status`, `confidence`, and `## Validation` section.
8. Write a validation note in `wiki/validations/`.
9. Create follow-up tasks for Browser Navigator, Business Rule Extractor, or user confirmation.

## Validation Modes

- `strict`: require direct evidence and clear scope. Use for reports or final deliverables.
- `balanced`: allow direct evidence plus reasonable context. Default mode.
- `exploratory`: useful during early crawl; accepts partial support but marks gaps clearly.

## Allowed Statuses

- `unvalidated`: not yet reviewed.
- `partially_validated`: evidence supports part of the rule but scope or condition remains unresolved.
- `validated`: evidence sufficiently supports the rule for the current crawl scope.
- `contradicted`: evidence conflicts with the rule.
- `deprecated`: replaced by a better-supported or narrower rule.
- `needs_user_confirmation`: cannot be resolved safely or technically with available evidence.

## Validation Note Template

```markdown
# VAL-0001 — Validation for BR-0001

## Summary
- Rule:
- Decision:
- Confidence:

## Evidence Checked
| Evidence | Exists | Supports | Notes |
|---|---|---|---|

## Reasoning

## Contradictions or Gaps

## Decision

## Follow-Up Tasks
```

## Contradiction Handling

- `flag`: leave rule intact and add contradiction details.
- `deprecate`: mark rule deprecated only when replacement is available.
- `split-rule`: create or request narrower rules for role, workflow state, region, product type, data condition, or feature flag.

## Confidence Adjustment

Raise confidence only when evidence is direct and specific. Lower confidence when evidence is indirect, stale, role-dependent, contradicted, or missing.

## Follow-Up Task Examples

```markdown
| BN-002 | Browser Navigator | medium | queued | Revisit /settings as admin role if authorized | New evidence for BR-0005 | role unknown |
| BRE-006 | Business Rule Extractor | medium | queued | Split BR-0008 by status condition | Narrower rule files | contradiction found |
```
