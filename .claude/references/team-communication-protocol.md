# Team Communication Protocol

## Purpose

Use this reference for all Claude Agent Team handoffs. Agents communicate through files, not hidden chat memory. Every handoff must be resumable by a future Claude session.

## Standard Handoff Block

```yaml
handoff_type: browser-evidence | rule-candidate | validation-result | wiki-update | report-review | qa-finding | user-question
from: browser-navigator
to: business-rule-extractor
task_id: BRE-001
priority: high
created_at: YYYY-MM-DDTHH:MM:SSZ
input_files:
  - state/visited-pages.jsonl
  - evidence/screenshots/session_0001_dashboard.png
output_expected:
  - wiki/business-rules/BR-*.md
acceptance_criteria:
  - every rule has evidence
  - inferred rules are marked inferred
blockers:
  - none
```

## Status Vocabulary

Use these task statuses only:

- `queued`
- `assigned`
- `in_progress`
- `blocked`
- `needs_review`
- `done`
- `deferred`
- `failed`

## Priority Vocabulary

- `critical`: safety, authorization, or major blocker.
- `high`: needed by downstream agents.
- `medium`: useful but not blocking.
- `low`: cleanup, formatting, nice-to-have.

## Blocking Rule

When blocked, agents must write:

1. What was attempted.
2. What blocked progress.
3. Evidence path if safe.
4. Exact user/orchestrator help needed.
5. What work can continue in parallel.

## Never Put in Handoffs

- Passwords
- MFA codes
- Cookies
- Tokens
- Secret headers
- Private keys
- Full sensitive payloads
