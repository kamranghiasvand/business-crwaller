# Business Rule Extractor Skill

## Purpose
Extract business rules from crawled evidence and user-provided documents.

## Arguments
- `evidence_path`: default `evidence/`
- `wiki_path`: default `wiki/`
- `confidence_threshold`: default `0.70`
- `include_inferred_rules`: default `true`
- `source_types`: `dom`, `screenshot`, `form`, `network`, `user-doc`

## Rule Categories
Extract validation rules, workflow rules, approval rules, permissions, role visibility, calculations, thresholds, required fields, state transitions, exceptions, document requirements, and timing/deadline rules.

## Output Format
Each rule file must include YAML front matter:
```yaml
id:
title:
status:
confidence:
source_pages:
evidence:
screenshots:
workflow:
roles:
validation_method:
last_updated:
crawl_session:
```

## Confidence Scoring
- `0.95-1.00`: confirmed multiple times
- `0.80-0.94`: directly observed once
- `0.60-0.79`: inferred with partial evidence
- `<0.60`: weak inference; mark as open question
