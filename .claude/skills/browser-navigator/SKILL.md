# Browser Navigator Skill

## Purpose

Navigate an authorized target website or web application using the chrome-devtools MCP, authenticate with user-approved help, collect traceable evidence, and communicate structured observations to the Claude Agent Team.

This skill is used by the `Browser Navigator` agent and may be invoked by `/start-crawl` or by an orchestrator task assignment.

## Arguments

### Required

- `target_url`: starting URL.
- `auth_mode`: `manual`, `credentials`, `sso`, or `existing_session`.
- `crawl_scope`: authorized crawl boundary.

### Optional

- `browser_mode`: `headed` or `headless`; default `headed`.
- `max_depth`: integer; default `3`.
- `max_pages`: integer; default `500`.
- `include_forms`: boolean; default `true`.
- `safe_form_submit`: boolean; default `false`.
- `evidence_level`: `minimal`, `standard`, or `full`; default `standard`.
- `allowed_actions`: list; default `["navigate", "read", "inspect", "screenshot"]`.
- `blocked_behavior`: `pause-and-ask` or `skip-and-log`; default `pause-and-ask`.
- `session_id`: optional orchestrator-provided ID; otherwise generate UTC timestamp.
- `task_id`: optional orchestrator task ID.
- `priority_routes`: optional list of URLs/routes to prioritize.
- `exclude_patterns`: optional list of URL patterns to avoid.
- `rate_limit_ms`: optional delay between navigations; default `750`.

## Reference Files

Load these only when needed:

- `references/chrome-devtools-crawl-protocol.md` for the crawl loop, MCP tool usage, captures, and safe interactions.
- `references/auth-protocol.md` for manual, credential, SSO, MFA, and existing-session handling.
- `references/evidence-schema.md` for JSONL schemas, naming, redaction, and evidence quality rules.
- `references/handoff-protocol.md` for inter-agent request/response formats.

## Operating Rules

1. Follow `CLAUDE.md` and `.claude/agents/browser-navigator.md`.
2. Crawl only authorized pages and states.
3. Never bypass CAPTCHA, MFA, SSO, bot checks, access controls, security warnings, or rate limits.
4. Never store plaintext usernames, passwords, tokens, cookies, authorization headers, recovery codes, session IDs, or personal secrets.
5. Redact sensitive fields before saving DOM, forms, network, console, screenshots when feasible.
6. Inspect forms by default; submit only when both `safe_form_submit=true` and `allowed_actions` contains `submit-safe-forms`.
7. Avoid destructive actions even if visible in the UI.
8. Continue after page failures unless the failure indicates unsafe automation or loss of authorization.
9. Keep state current after every page or meaningful interaction.
10. Produce evidence references, not unsupported conclusions.

## Workflow

### 1. Prepare

1. Read crawl plan, task board, resume notes, and agent brief.
2. Confirm `target_url`, `auth_mode`, `crawl_scope`, `max_depth`, `max_pages`, `evidence_level`, and allowed actions.
3. Create missing folders:
   - `state/`
   - `state/agent-briefs/`
   - `evidence/screenshots/`
   - `evidence/dom/`
   - `evidence/forms/`
   - `evidence/network/`
   - `evidence/console/`
4. Generate or reuse `session_id`.
5. Initialize crawl queue from `target_url`, `priority_routes`, and `state/resume.md` if resuming.

### 2. Authenticate

1. Use `auth_mode` to select auth path.
2. Prefer headed mode for `manual`, `credentials`, and `sso`.
3. Ask for user help when CAPTCHA, MFA, SSO approval, conditional access, or bot checks appear.
4. After authentication, verify that the current page is in authorized scope.
5. Record auth outcome without recording secrets.

### 3. Crawl

For each queued page/state:

1. Check scope and exclusions.
2. Navigate or interact safely.
3. Wait for network idle or stable UI where appropriate.
4. Capture screenshot.
5. Save redacted DOM snapshot.
6. Extract page title, visible text summary, landmarks, controls, links, buttons, menus, tabs, modals, pagination, and forms.
7. Capture form metadata without secrets.
8. Capture console and network metadata with sensitive values removed.
9. Discover next pages/states and add in-scope items to queue.
10. Append page observation record to `state/visited-pages.jsonl`.
11. Append discovered routes to `state/discovered-pages.jsonl`.
12. Log failures to `state/failed-pages.jsonl` and continue.
13. Update `state/resume.md` and `state/session-log.md`.

### 4. Handle Blocks

When blocked by security or permissions:

1. Stop automation for that page.
2. Save safe screenshot if it does not expose secrets.
3. Save current URL and sanitized reason.
4. Add entry to `state/blocked-pages.md`.
5. Notify Crawl Orchestrator with a clear next action.
6. If `blocked_behavior=pause-and-ask`, ask the user to complete the challenge manually.
7. If `blocked_behavior=skip-and-log`, skip page and continue.

### 5. Handoff

After each batch or significant finding:

1. Notify Crawl Orchestrator of progress.
2. Send rule-candidate pages to Business Rule Extractor.
3. Send uncertain or contradictory observations to Validation Agent.
4. Send stable page summaries to Wiki Curator only when useful.
5. Send evidence-quality concerns to Observer / QA.

### 6. Complete

The task is complete when:

- queue is exhausted, or
- max page/depth limit is reached, or
- orchestrator stops the crawl, or
- authorization boundary blocks further progress.

Write final navigator summary:

```markdown
# Browser Navigator Completion Summary

Task ID:
Session ID:
Target URL:
Scope:
Auth Mode:
Visited Pages:
Discovered Pages:
Failed Pages:
Blocked Pages:
Evidence Root:
Key UI Areas Observed:
Rule Candidate Handoffs:
Validation Handoffs:
Open Questions:
Resume Notes:
```

## Quality Bar

A high-quality Browser Navigator run has:

- reproducible state files
- evidence for every material observation
- no secret leakage
- clear blocked/failure handling
- structured handoffs to other agents
- enough context for extractor and validator agents to work without revisiting every page
