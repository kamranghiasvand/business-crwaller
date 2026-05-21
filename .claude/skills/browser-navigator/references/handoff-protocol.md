# Browser Navigator Handoff Protocol

## General Rules

- Use file-backed evidence references.
- Keep messages short and structured.
- Ask specific questions.
- Do not make final business-rule claims; describe observations and candidate signals.
- Include page IDs and evidence paths so other agents can verify.

## Progress Update to Crawl Orchestrator

```markdown
## Browser Navigator Update

- Task: <task_id>
- Session: <session_id>
- Status: running | blocked | completed | failed
- Current page: <url or none>
- Visited pages: <count>
- Discovered pages: <count>
- Failed pages: <count>
- Blocked pages: <count>
- Latest evidence: <path or JSONL line reference>
- Next planned action: <action>
- Needs decision: yes/no
- Question: <specific question if any>
```

## Rule Candidate Handoff to Business Rule Extractor

```markdown
## Evidence Handoff: Rule Candidates

- From: browser-navigator
- To: business-rule-extractor
- Task: <task_id>
- Session: <session_id>

### Pages

| Page ID | URL | Evidence |
|---|---|---|
| page-0007 | <url> | screenshot, dom, forms |

### Candidate Signals

- Required field or validation message: <text>
- Conditional UI: <observation>
- Permission/role visibility: <observation>
- Workflow state transition: <observation>
- Calculation/threshold/deadline text: <observation>

### Request

Extract possible validations, permissions, workflows, thresholds, and open questions. Treat all items as observations until validated.
```

## Validation Request to Validation Agent

```markdown
## Validation Request

- From: browser-navigator
- To: validation-agent
- Task: <task_id>
- Claim/observation to check: <observation>
- Evidence:
  - <path>
  - <path>
- Concern: contradiction | weak evidence | repeated observation needed | role-specific visibility | stale page
- Requested action: validate, flag contradiction, or request another crawl observation.
```

## Wiki Update Candidate to Wiki Curator

```markdown
## Wiki Update Candidate

- From: browser-navigator
- To: wiki-curator
- Task: <task_id>
- Page group: <name>
- Stable facts observed:
  - <fact with evidence path>
- Related pages:
  - <page id/url>
- Suggested wiki location: wiki/workflows/<name>.md | wiki/entities/<name>.md | wiki/references/<name>.md
```

## QA Checkpoint to Observer / QA

```markdown
## QA Checkpoint

- From: browser-navigator
- To: observer-qa
- Scope covered: <summary>
- Evidence root: evidence/
- Visited pages file: state/visited-pages.jsonl
- Known gaps:
  - <gap>
- Known risks:
  - <risk>
- Request: Audit evidence completeness, redaction, and resumability.
```
