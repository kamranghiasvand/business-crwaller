# /start-crawl Skill

## Purpose

Start and coordinate a Claude Agent Team for authenticated browser-based crawling, business-rule extraction, evidence validation, and incremental LLM Wiki updates.

The user runs `/start-crawl` from any Claude session in the project root.

## Invocation

```text
/start-crawl target_url="<url>" auth_mode="<manual|credentials|sso|existing_session>" crawl_scope="<scope>" max_depth=<number>
```

## Arguments

### Required

#### `target_url`
Type: string  
Description: Starting URL for the authorized website or web application.

#### `auth_mode`
Type: enum  
Allowed values:
- `manual`
- `credentials`
- `sso`
- `existing_session`

Description:
Defines authentication flow. Never store plaintext credentials in project files.

#### `crawl_scope`
Type: string  
Description:
Defines the authorized crawl boundary.

Examples:
- `authorized-only`
- `same-domain`
- `billing-module-only`
- `admin-and-reporting-pages`

### Optional

#### `max_depth`
Type: integer  
Default: `3`

#### `max_pages`
Type: integer  
Default: `500`

#### `browser_mode`
Type: enum  
Allowed values:
- `headed`
- `headless`

Default: `headed`

#### `evidence_level`
Type: enum  
Allowed values:
- `minimal`
- `standard`
- `full`

Default: `standard`

#### `resume`
Type: boolean  
Default: `false`

#### `include_forms`
Type: boolean  
Default: `true`

#### `safe_form_submit`
Type: boolean  
Default: `false`

#### `allowed_actions`
Type: list[string]  
Default:
```text
["navigate", "read", "inspect", "screenshot"]
```

Possible values:
- `navigate`
- `read`
- `inspect`
- `screenshot`
- `fill-test-values`
- `submit-safe-forms`

#### `blocked_behavior`
Type: enum  
Allowed values:
- `pause-and-ask`
- `skip-and-log`

Default: `pause-and-ask`

#### `report_requested`
Type: boolean  
Default: `false`

#### `input_docs_path`
Type: string  
Default: `input/`

## Responsibilities

When invoked, Claude must:

1. Read `CLAUDE.md`.
2. Create or update the crawl plan.
3. Ensure state folders exist.
4. Ensure wiki folders exist.
5. Write each agent brief into `state/agent-briefs/`.
6. Initialize task board.
7. Start browser navigation.
8. Coordinate extraction and validation.
9. Keep `state/resume.md` updated.
10. Ask the user for help when blocked.
11. Continue with other pages when a page fails.
12. Generate report if requested.

## Agent Creation Instructions

Claude should create these active agents:

```text
Crawl Orchestrator
Browser Navigator
Business Rule Extractor
Validation Agent
Wiki Curator
Report Writer
Ingestion Agent
Observer / QA Agent
```

For each agent:
- write an agent brief
- define inputs
- define outputs
- define current tasks
- define stopping criteria

Brief path:

```text
state/agent-briefs/<agent-name>.md
```

## Agent Coordination

Claude orchestrates all agents directly. Specialist work is delegated using the built-in `Agent` tool. Each agent receives its brief from `state/agent-briefs/<agent-name>.md` and writes outputs to shared files under `state/`, `wiki/`, and `evidence/`.

### Delegation order and trigger conditions

| Agent skill | Delegate when |
|---|---|
| `browser-navigator` | Crawl starts |
| `business-rule-extractor` | First page observation written to `state/visited-pages.jsonl` |
| `validation` | First rule candidate written to `wiki/business-rules/` |
| `wiki-curator` | First validated rule ready |
| `report-writer` | Only when `report_requested=true` |
| `ingestion` | Only when `input_docs_path` contains files |
| `observer-qa` | After wiki has at least 3 pages |

### How to delegate

Write the agent brief first, then use the `Agent` tool with the relevant skill instructions and a reference to the brief path. The agent completes its task and returns results to the orchestrator.

## Blocking Behavior

If CAPTCHA, MFA, SSO approval, bot detection, or security warning appears:

1. Stop automation on that page.
2. Save screenshot.
3. Save current URL.
4. Add entry to `state/blocked-pages.md`.
5. Ask the user to complete the challenge manually.
6. Resume after user confirms.

Never bypass security checks.

## Page Failure Behavior

If one page fails:

1. Log the failure.
2. Save error and screenshot if possible.
3. Add to retry queue.
4. Continue with other pages.

Never terminate the whole crawl for one page failure.

## Success Criteria

The skill succeeds when:
- agents are initialized
- crawl state exists
- browser navigation starts or resumes
- evidence is collected
- business rules are extracted and validated
- wiki is updated incrementally
