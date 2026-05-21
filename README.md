# Claude Business Crawler Studio v2

A Claude Agent Team setup for authenticated browser-based business-rule discovery. Multiple coordinated Claude agents run in separate tmux windows to crawl authorized applications, extract business rules, validate evidence, and maintain an incremental LLM Wiki.

## Core Principles

- Evidence before conclusion — never invent business rules
- Every finding stored with source references and confidence scores
- Pause and ask the user when blocked by CAPTCHA, MFA, SSO, or bot checks
- Resume from any point without losing progress
- Agent teamwork instead of one monolithic Claude session

## Core Stack

- **Claude Code** — orchestrator and all agent sessions
- **Playwright** — authenticated browser automation
- **SQLite** — crawl state tracking
- **tmux** — multi-agent session management
- **Markdown LLM Wiki** — incremental, Obsidian-compatible knowledge base

## Project Structure

```
.claude/
  agents/           # Agent definitions (one per role)
  commands/         # Slash commands (start-crawl, browser-navigate)
  skills/           # Skill implementations per agent role
  references/       # Shared team protocols and schemas
  settings.json
CLAUDE.md           # Mission, principles, and agent team spec
crawler/
  main.py           # Playwright crawler entry point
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
evidence/
  screenshots/
  dom/
  network/
  console/
  forms/
state/
  crawl-plan.md
  task-board.md
  session-log.md
  resume.md
  agent-briefs/
  discovered-pages.jsonl
  visited-pages.jsonl
  failed-pages.jsonl
  blocked-pages.md
  open-questions.md
  qa-findings.md
input/              # User-provided docs for ingestion
reports/
```

## Agent Team

| tmux Window         | Agent                  | Responsibility                                              |
|---------------------|------------------------|-------------------------------------------------------------|
| `0-orchestrator`    | Crawl Orchestrator     | Crawl plan, task board, coordination, retries, resume state |
| `1-browser-navigator` | Browser Navigator    | Playwright crawling, screenshots, DOM, forms, evidence      |
| `2-rule-extractor`  | Business Rule Extractor| Rules, workflows, permissions, thresholds, state transitions|
| `3-validator`       | Validation Agent       | Cross-check rules against evidence; quality gate            |
| `4-wiki-curator`    | Wiki Curator           | Incremental LLM Wiki, deduplication, changelog, links       |
| `5-report-writer`   | Report Writer          | Evidence-backed reports from validated findings             |
| `6-ingestion-agent` | Ingestion Agent        | Process user-provided files, connect to wiki                |
| `7-observer`        | Observer / QA Agent    | Audit evidence quality, safety, resumability                |

## Skills

| Skill                    | Invocation              | Purpose                                          |
|--------------------------|-------------------------|--------------------------------------------------|
| `start-crawl`            | `/start-crawl`          | Launch and coordinate the full agent team        |
| `browser-navigator`      | `/browser-navigate`     | Drive Playwright navigation for one page/flow    |
| `business-rule-extractor`| `business-rule-extractor` | Extract rules from crawl evidence              |
| `validation`             | `validation`            | Validate candidate rules against evidence        |
| `wiki-curator`           | `wiki-curator`          | Ingest knowledge, update and maintain the wiki   |
| `report-writer`          | `report-writer`         | Generate crawl reports                           |
| `ingestion`              | `ingestion`             | Process and ingest user-provided documents       |
| `observer-qa`            | `observer-qa`           | Audit outputs for quality and safety             |

## Quick Start

### 1. Install dependencies

```bash
npm install
pip install -r requirements.txt   # or: pip install .
playwright install
```

### 2. Start the tmux agent team

```bash
bash scripts/start_tmux_team.sh
# or:
npm run tmux
```

### 3. Launch the crawl from the orchestrator window

In `crawler-team:0-orchestrator`:

```text
/start-crawl target_url="https://your-app.example.com" auth_mode="manual" crawl_scope="authorized-only"
```

### 4. Resume a previous session

```bash
python crawler/main.py --resume
# or:
npm run resume
```

## `/start-crawl` Arguments

| Argument        | Required | Default              | Description                                        |
|-----------------|----------|----------------------|----------------------------------------------------|
| `target_url`    | yes      | —                    | Starting URL for the authorized application        |
| `auth_mode`     | yes      | —                    | `manual` \| `credentials` \| `sso` \| `existing_session` |
| `crawl_scope`   | yes      | —                    | Authorized crawl boundary (e.g. `same-domain`)     |
| `max_depth`     | no       | `3`                  | Max link depth from start URL                      |
| `max_pages`     | no       | `500`                | Max pages to visit                                 |
| `browser_mode`  | no       | `headed`             | `headed` or `headless`                             |
| `evidence_level`| no       | `standard`           | `minimal` \| `standard` \| `full`                 |
| `resume`        | no       | `false`              | Continue from last saved state                     |
| `report_requested` | no    | `false`              | Generate report on completion                      |

## Human Checkpoints

When bot protection, CAPTCHA, MFA, SSO approval, or a security warning appears:

1. Automation pauses on that page
2. Screenshot and URL are saved to `state/blocked-pages.md`
3. User is asked to complete the challenge manually
4. Crawl resumes automatically after confirmation

Security checks are never bypassed. Credentials are never stored in plaintext.

## LLM Wiki

Knowledge is stored incrementally under `wiki/` in Obsidian-compatible markdown:

- **entities** — actors, objects, and systems discovered
- **workflows** — end-to-end process flows
- **business-rules** — validated rules with confidence scores
- **validations** — evidence cross-checks and contradiction records
- **ui-components** — forms, buttons, and key UI elements
- **ingested-docs** — summaries of user-provided documents
- **references** — source page links and screenshots

Each rule file uses a standard format with `id`, `status` (`observed | inferred | validated | contradicted | deprecated`), `confidence` (0.0–1.0), `source_pages`, and required sections: Description, Evidence, Validation, Open Questions, Related Rules.

## Shared Team References

Agents coordinate using:

- `.claude/references/team-communication-protocol.md` — handoff format, statuses, blocker protocol
- `.claude/references/state-schemas.md` — page observation, failed-page, and open-question schemas
- `.claude/references/quality-gates.md` — evidence, rule, validation, wiki, and report quality gates

## Safety

Only crawl systems you are authorized to access. This tool must never:

- Brute-force login or bypass MFA/CAPTCHA
- Exploit application vulnerabilities
- Hide automation from security controls
- Store plaintext credentials or leak them into logs

---

Inspired by [Karpathy's LLM OS gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
