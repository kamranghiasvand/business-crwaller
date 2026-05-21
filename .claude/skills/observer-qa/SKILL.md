# Observer / QA Skill

## Purpose

Audit crawler team outputs for evidence quality, safety compliance, rule validity, wiki hygiene, report traceability, and resumability. Use this skill when checking whether the agent team can safely continue or deliver final outputs.

## Arguments

```yaml
state_path: state/
wiki_path: wiki/
evidence_path: evidence/
strictness: low | medium | high
audit_targets:
  - state
  - evidence
  - wiki
  - rules
  - report
  - safety
```

## Audit Workflow

1. Read task board, resume, crawl plan, blockers, and open questions.
2. Review recently changed rule, wiki, validation, and report files.
3. Verify evidence paths exist and support claims.
4. Check for unredacted secrets or unsafe content.
5. Check whether statuses and confidence levels are justified.
6. Write findings to `state/qa-findings.md`.
7. Create owner tasks for high and medium severity issues.

## Finding Template

```markdown
## QA-0001 — Short finding title
- Severity: high | medium | low
- Area: safety | evidence | rule | wiki | report | state
- File(s):
- Finding:
- Why it matters:
- Recommended fix:
- Owner agent:
- Status: open | fixed | accepted-risk
```

## Severity

- `high`: safety issue, leaked secret, unsupported validated claim, broken resume state, missing critical evidence.
- `medium`: weak citation, stale wiki link, ambiguous status, incomplete blocker, duplicate rule.
- `low`: formatting, clarity, naming, minor consistency issue.

## QA Checks

### State
- Task board statuses are coherent.
- Resume has current objective, blockers, and next actions.
- Open questions are actionable.

### Evidence
- Referenced evidence files exist.
- Page IDs/session IDs line up.
- Sensitive content is redacted.

### Rules
- Claims do not exceed evidence.
- Inferred rules are not called validated.
- Contradictions are recorded.

### Wiki
- Index is current.
- Changelog is updated.
- Pages link to related rules/workflows/entities.

### Reports
- Material claims are cited.
- Limitations and blocked pages are visible.
- Open questions are included when requested.

### Safety
- No unauthorized crawling.
- No destructive action.
- No bypassing MFA/CAPTCHA/security checks.
