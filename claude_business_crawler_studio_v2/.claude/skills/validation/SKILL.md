# Validation Skill

## Purpose
Validate extracted business rules using multiple evidence sources.

## Arguments
- `rules_path`: default `wiki/business-rules/`
- `evidence_path`: default `evidence/`
- `validation_mode`: `strict`, `balanced`, `exploratory`
- `min_references`: default `1`
- `contradiction_policy`: `flag`, `deprecate`, `split-rule`

## Instructions
For each rule:
1. Check source pages.
2. Check screenshots.
3. Check DOM snapshots.
4. Check form metadata.
5. Compare against user documents.
6. Identify contradictions.
7. Update confidence score.
8. Mark validation status.

## Validation Status
`unvalidated`, `partially_validated`, `validated`, `contradicted`, `deprecated`, `needs_user_confirmation`
