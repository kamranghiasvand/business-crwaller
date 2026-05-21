# Claude Business Crawler Studio

A Claude Agent Team setup for authenticated browser-based business-rule discovery. Claude orchestrates specialist agents directly to crawl authorized applications, extract business rules, validate evidence, and maintain an incremental LLM Wiki.

## Core Principles

- Evidence before conclusion — never invent business rules
- Every finding stored with source references and confidence scores
- Pause and ask the user when blocked by CAPTCHA, MFA, SSO, or bot checks
- Resume from any point without losing progress
- Agent teamwork instead of one monolithic Claude session

## Core Stack

- **Claude Code** — orchestrator and all agent sessions
- **Chrome DevTools MCP** — authenticated browser automation via `chrome-devtools-mcp`
- **SQLite** — crawl state tracking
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
  main.py           # State initialization CLI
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

Claude is the **Crawl Orchestrator**. It delegates specialist tasks to agents using the built-in Agent tool as each pipeline stage becomes ready.

| Agent | Skill | Delegated when |
|-------|-------|----------------|
| Browser Navigator | `browser-navigator` | Crawl starts |
| Business Rule Extractor | `business-rule-extractor` | First page observation is written |
| Validation Agent | `validation` | First rule candidates exist |
| Wiki Curator | `wiki-curator` | First validated rule is ready |
| Report Writer | `report-writer` | Only when `report_requested=true` |
| Ingestion Agent | `ingestion` | Only when `input/` has files |
| Observer / QA | `observer-qa` | After wiki has ≥ 3 pages |

## Skills

| Skill                    | Invocation              | Purpose                                          |
|--------------------------|-------------------------|--------------------------------------------------|
| `start-crawl`            | `/start-crawl`          | Launch and coordinate the full agent team        |
| `browser-navigator`      | `/browser-navigate`     | Drive chrome-devtools MCP navigation for one page/flow |
| `business-rule-extractor`| `business-rule-extractor` | Extract rules from crawl evidence              |
| `validation`             | `validation`            | Validate candidate rules against evidence        |
| `wiki-curator`           | `wiki-curator`          | Ingest knowledge, update and maintain the wiki   |
| `report-writer`          | `report-writer`         | Generate crawl reports                           |
| `ingestion`              | `ingestion`             | Process and ingest user-provided documents       |
| `observer-qa`            | `observer-qa`           | Audit outputs for quality and safety             |

## How the Agent Team Works

You run `claude` in the project root. Claude is the **Crawl Orchestrator** — it delegates specialist tasks to agents using the built-in Agent tool as each pipeline stage becomes ready.

Each agent reads its brief from `state/agent-briefs/<name>.md` and writes outputs to shared files under `state/`, `wiki/`, and `evidence/`. All coordination is file-based.

```
Claude (you)
  → delegates to browser-navigator      when crawl starts
  → delegates to business-rule-extractor when first observation is ready
  → delegates to validation-agent        when first rule candidates exist
  → delegates to wiki-curator            when first validated rule is ready
  → delegates to report-writer           if report requested
  → delegates to ingestion-agent         if input/ has files
  → delegates to observer-qa             after wiki has ≥3 pages
```

## Quick Start

### 1. Create and activate a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 2. Install Python dependencies

```bash
pip install .
```

The chrome-devtools MCP server (`chrome-devtools-mcp`) is configured in `.mcp.json` and starts automatically with Claude Code — no separate browser installation needed.

### 3. Start Claude and launch the crawl

```bash
claude
```

Then ask Claude to crawl:

```text
/start-crawl target_url="https://your-app.example.com" auth_mode="manual" crawl_scope="authorized-only"
```

Claude will coordinate all specialist agents automatically as the pipeline progresses.

### 4. Resume a previous session

Run `claude` again in the project root and use:

```text
/start-crawl target_url="https://your-app.example.com" auth_mode="manual" crawl_scope="authorized-only" resume=true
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
