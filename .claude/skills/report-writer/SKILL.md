# Report Writer Skill

## Purpose

Create evidence-backed crawl reports from validated wiki findings, rule files, validation notes, and selected screenshots. Use this skill when producing executive, technical, business-rule, or full reports for the user.

## Arguments

```yaml
report_type: executive | technical | business-rules | full
wiki_path: wiki/
evidence_path: evidence/
output_format: markdown | html | pdf
include_screenshots: true
include_open_questions: true
minimum_rule_status: partially_validated
audience: business | technical | executive | mixed
```

## Inputs

Read:

- `state/crawl-plan.md`
- `state/resume.md`
- `state/blocked-pages.md`
- `wiki/index.md`
- `wiki/business-rules/`
- `wiki/workflows/`
- `wiki/entities/`
- `wiki/validations/`
- `state/open-questions.md`

## Output Paths

Write reports under `reports/`:

```text
reports/<session_id>-executive-summary.md
reports/<session_id>-business-rules.md
reports/<session_id>-technical-evidence-report.md
reports/<session_id>-full-report.md
```

## Report Structure

For `full` reports use:

```markdown
# Business Crawler Report — <Target / Session>

## Executive Summary
## Scope and Authorization Boundary
## Methodology
## Application Overview
## Key Workflows
## Roles and Permissions
## Business Rules
## Validations and Evidence Quality
## Data Entities and Dependencies
## Screenshots and Evidence Highlights
## Contradictions, Gaps, and Open Questions
## Risks and Limitations
## Recommended Next Steps
## Appendix A — Evidence Inventory
## Appendix B — Rule Inventory
```

For `business-rules` reports emphasize:

```markdown
| Rule ID | Title | Type | Status | Confidence | Evidence | Notes |
|---|---|---|---|---:|---|---|
```

## Writing Rules

- Distinguish validated facts from observed or inferred candidates.
- Include evidence paths and wiki file references for every material claim.
- Include blocked pages and limitations.
- Avoid raw secrets, tokens, cookies, personal data, and unredacted sensitive screenshots.
- Explain methodology succinctly.
- Keep executive summaries short and decision-oriented.
- Keep technical reports detailed enough for reproducibility.

## QA Before Final

Before marking a report final, ask Observer / QA Agent to review when available. If QA is not available, self-check:

- Are claims cited?
- Are statuses accurate?
- Are open questions included?
- Are limitations clear?
- Are sensitive values absent?
