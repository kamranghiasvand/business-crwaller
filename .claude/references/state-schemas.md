# State Schemas

## Page Observation JSONL

Append one object per visited page/state to `state/visited-pages.jsonl`.

```json
{
  "session_id": "20260521-120000",
  "task_id": "BN-001",
  "page_id": "page-0001",
  "url": "https://example.com/app/dashboard",
  "normalized_url": "https://example.com/app/dashboard",
  "title": "Dashboard",
  "depth": 1,
  "status": "visited",
  "auth_state": "authenticated",
  "scope_status": "in_scope",
  "interaction_path": ["start", "nav:Dashboard"],
  "evidence": {
    "screenshot": "evidence/screenshots/session_0001_dashboard.png",
    "dom": "evidence/dom/session_0001_dashboard.html",
    "forms": "evidence/forms/session_0001_dashboard.json",
    "network": "evidence/network/session_0001_dashboard.jsonl",
    "console": "evidence/console/session_0001_dashboard.jsonl"
  },
  "visible_text_summary": "Dashboard with task counters and recent activity.",
  "forms_found": 0,
  "validation_messages": [],
  "actions_available": ["open details", "filter"],
  "candidate_rules": [],
  "links_discovered": [],
  "blocked_reason": null,
  "notes": ""
}
```

## Failed Page JSONL

Append to `state/failed-pages.jsonl`.

```json
{
  "session_id": "20260521-120000",
  "task_id": "BN-003",
  "url": "https://example.com/app/reports",
  "page_id": "page-0014",
  "failure_type": "timeout | permission | navigation-error | render-error | unknown",
  "message": "Short non-sensitive error summary",
  "evidence": {
    "screenshot": "evidence/screenshots/session_0014_failure.png"
  },
  "retry_recommended": true,
  "next_step": "retry later or ask user for permission confirmation"
}
```

## Open Question Format

Use in `state/open-questions.md`.

```markdown
## OQ-0001 — Short question
- Owner: user | crawl-orchestrator | browser-navigator | validation-agent
- Related files:
- Why it matters:
- Needed answer/action:
- Status: open | answered | deferred
```
