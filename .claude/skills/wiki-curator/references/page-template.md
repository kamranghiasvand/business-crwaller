# Page template

Use this template for every curated wiki page unless the existing wiki has a stricter standard.

```markdown
# Page Title

**Summary**: One to two sentences describing this page.

**Sources**:
- `raw/path-or-source-name.ext` - short provenance note

**Last updated**: YYYY-MM-DD

---

## Overview

Main content goes here. Use short paragraphs and clear headings.

## Key facts

- Fact with source provenance where helpful.
- Fact with related concept link: [[Related Concept]].

## Details

Add domain-specific sections. Examples: API endpoints, business rules, workflow steps, entity attributes, risks, assumptions, screenshots, decisions, or open questions.

## Relationships

- [[Source Page]] -> relationship type -> [[Target Page]]

## Related pages

- [[related-concept-1]]
- [[related-concept-2]]

## Tags

- #type/concept
- #status/verified
- #confidence/high
```

## Quality bar

- Title is stable and human-readable.
- Summary explains why the page exists.
- Sources are explicit enough to trace provenance.
- At least one relevant tag is present.
- Related pages are curated, not exhaustive.
- Uncertainty is marked instead of hidden.
