# /start-crawl

Use this command to start or resume the Claude Agent Team crawl.

## Example

```text
/start-crawl target_url="https://example.com/app" auth_mode="manual" crawl_scope="same-domain" max_depth=3 evidence_level="standard" browser_mode="headed" report_requested=true
```

## Behavior

Invoke `.claude/skills/start-crawl/SKILL.md`.

The command must:

1. Read `CLAUDE.md`.
2. Normalize arguments into `state/crawl-plan.md`.
3. Ensure state, wiki, evidence, report, and input folders exist.
4. Start or connect to the tmux team.
5. Create or refresh agent briefs in `state/agent-briefs/`.
6. Initialize `state/task-board.md`.
7. Assign Browser Navigator first.
8. Queue Business Rule Extractor, Validation Agent, Wiki Curator, Ingestion Agent, Report Writer, and Observer / QA work.
9. Maintain `state/resume.md` after every major transition.
10. Pause and ask the user for help on CAPTCHA, MFA, SSO approval, bot detection, permission uncertainty, or destructive-action risk.

## Arguments

Required:

- `target_url`
- `auth_mode`: `manual`, `credentials`, `sso`, `existing_session`
- `crawl_scope`

Optional:

- `max_depth`, default `3`
- `max_pages`, default `500`
- `browser_mode`, default `headed`
- `evidence_level`, default `standard`
- `include_forms`, default `true`
- `safe_form_submit`, default `false`
- `allowed_actions`, default `navigate,read,inspect,screenshot`
- `blocked_behavior`, default `pause-and-ask`
- `report_requested`, default `false`
- `resume`, default `false`
- `input_docs_path`, default `input/`
