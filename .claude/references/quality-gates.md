# Quality Gates

## Evidence Gate

A finding passes the evidence gate only when:

- Referenced files exist.
- Evidence visibly or textually supports the finding.
- Sensitive content is redacted or avoided.
- The finding does not depend on inaccessible chat memory.

## Rule Gate

A business rule passes the rule gate only when:

- It has a stable ID.
- It has a type, status, confidence, source page, evidence path, and rationale.
- It is not a duplicate of an existing rule.
- Its wording is scoped to the evidence.

## Validation Gate

A rule can be marked `validated` only when:

- Evidence has been explicitly checked by Validation Agent.
- Contradictions were considered.
- Known role/data/scope limitations are documented.

## Wiki Gate

A wiki update passes when:

- Index and changelog are current.
- Pages cross-link where useful.
- Unvalidated content is not presented as final truth.

## Report Gate

A report passes when:

- Material claims include wiki/evidence references.
- Limitations and blocked items are included.
- Rule statuses are accurately represented.
- No secrets or unsafe screenshots are included.
