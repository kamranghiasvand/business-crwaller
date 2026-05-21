# Claude Business Crawler Studio

## Mission

This project is a Claude Agent Team setup for authenticated browser-based business-rule discovery.

It uses multiple coordinated Claude agents running in separate terminal sessions, usually managed by `tmux`, to crawl an authorized website/application, understand workflows, extract business rules, validate evidence, and maintain an incremental LLM Wiki.

The system must be resumable, evidence-driven, and human-in-the-loop when security checks block automation.

## Core Principles

1. Evidence before conclusion.
2. Never invent business rules.
3. Store every finding with references.
4. Continue after page failures.
5. Pause and ask the user for help when blocked by CAPTCHA, MFA, SSO, bot checks, or permission limits.
6. Save progress continuously.
7. Maintain an incremental LLM Wiki.
8. Use agent teamwork instead of one monolithic Claude session.

## Claude Agent Team

The `/start-crawl` skill is responsible for creating and coordinating the team.

**How to start**: Open a tmux terminal in the project root, run `claude`, then ask it to crawl a URL. Claude itself acts as the Crawl Orchestrator and dynamically spawns agent windows in your tmux session as each stage of the pipeline needs them.

Agents are spawned on demand:

```bash
# Claude spawns an agent like this:
tmux new-window -t "$TMUX_SESSION:" -n "browser-navigator" -c "$PWD" \
  "claude --agent browser-navigator"
```

Agent windows (created only when needed):

```text
browser-navigator     ← spawned when crawl starts
rule-extractor        ← spawned when first page observation is ready
validator             ← spawned when first rule candidates exist
wiki-curator          ← spawned when first validated rule is ready
report-writer         ← spawned only if report_requested=true
ingestion-agent       ← spawned only if input/ has files
observer              ← spawned after wiki has ≥3 pages
```

## Agent Roles

### Crawl Orchestrator

Owns the crawl plan, task board, state, agent coordination, retries, and resume notes.

### Browser Navigator

Uses Playwright/browser automation to visit authorized pages, collect screenshots, DOM, forms, and blocked-page evidence.

### Business Rule Extractor

Extracts validations, workflows, permissions, state transitions, calculations, thresholds, and rules.

### Validation Agent

Cross-checks extracted rules against screenshots, DOM snapshots, user docs, and repeated observations.

### Wiki Curator

Maintains the incremental LLM Wiki, deduplicates pages, preserves changelog, and links related knowledge.

### Report Writer

Generates comprehensive reports from validated findings.

### Ingestion Agent

Processes user-provided files and connects them to the wiki.

### Observer / QA Agent

Audits outputs for missing references, weak claims, stale state, and resumability issues.




## Safety and Authorization

Only crawl systems the user is authorized to access.

Never:
- brute-force login
- bypass MFA/CAPTCHA/bot checks
- exploit vulnerabilities
- hide automation from security controls
- store plaintext secrets
- leak credentials into logs

When blocked, pause and ask the user to complete the check manually.

## Expected Claude Behavior

Claude should coordinate agents clearly, keep state current, avoid context bloat, cite evidence, ask the user only when truly blocked, and continue partial progress whenever possible.


## LLM Wiki Structure

```text
wiki/
  index.md
  changelog.md
  entities/
  workflows/
  business-rules/
  validations/
  ui-components/
  ingested-docs/
  references/
```

## Evidence Structure

```text
evidence/
  screenshots/
  dom/
  network/
  console/
  forms/
```

## State Structure

```text
state/
  crawl-plan.md
  task-board.md
  session-log.md
  resume.md
  discovered-pages.jsonl
  visited-pages.jsonl
  failed-pages.jsonl
  blocked-pages.md
  open-questions.md
  qa-findings.md
```

## Rule File Format

```yaml
id:
title:
status: observed | inferred | validated | contradicted | deprecated
confidence: 0.0-1.0
source_pages:
evidence:
screenshots:
dom_snapshots:
workflow:
roles:
validation_method:
last_updated:
crawl_session:
```

Required sections:

```markdown
## Description
## Evidence
## Validation
## Open Questions
## Related Rules
```

## Safety and Authorization

Only crawl systems the user is authorized to access.

Never:
- brute-force login
- bypass MFA/CAPTCHA/bot checks
- exploit vulnerabilities
- hide automation from security controls
- store plaintext secrets
- leak credentials into logs

When blocked, pause and ask the user to complete the check manually.

## Expected Claude Behavior

Claude should coordinate agents clearly, keep state current, avoid context bloat, cite evidence, ask the user only when truly blocked, and continue partial progress whenever possible.

## Shared Team References

Agents should consult these shared references when coordinating work:

- `.claude/references/team-communication-protocol.md` for inter-agent handoffs, statuses, priorities, and blocker format.
- `.claude/references/state-schemas.md` for page observations, failed page records, and open questions.
- `.claude/references/quality-gates.md` for evidence, rule, validation, wiki, and report quality gates.
