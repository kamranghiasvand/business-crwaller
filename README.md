# Claude Business Crawler Studio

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

The **Crawl Orchestrator is your Claude session** — no separate window needed. Claude spawns the other agents as tmux windows on demand, only when their upstream trigger is met.

| tmux window (spawned on demand) | Agent flag | Spawned when |
|---------------------------------|------------|--------------|
| *(you — the main session)*      | *(none)*   | Crawl Orchestrator |
| `browser-navigator`             | `browser-navigator` | Crawl starts |
| `rule-extractor`                | `business-rule-extractor` | First page observation is written |
| `validator`                     | `validation-agent` | First rule candidates exist |
| `wiki-curator`                  | `wiki-curator` | First validated rule is ready |
| `report-writer`                 | `report-writer` | Only when `report_requested=true` |
| `ingestion-agent`               | `ingestion-agent` | Only when `input/` has files |
| `observer`                      | `observer-qa` | After wiki has ≥ 3 pages |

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

## How the Agent Team Works

You run `claude` once in a tmux terminal. That session is the **Crawl Orchestrator**. As the crawl progresses, Claude spawns specialist agents as new tmux windows — only when needed — using:

```bash
tmux new-window -t "$TMUX_SESSION:" -n "browser-navigator" -c "$PWD" \
  "claude --agent browser-navigator"
```

Each agent window loads its system prompt from `.claude/agents/<name>.md`, reads its brief from `state/agent-briefs/<name>.md`, and writes outputs to shared files under `state/`, `wiki/`, and `evidence/`. All coordination happens through these files — no direct session-to-session communication.

```
your tmux session
  (your window)      →  Crawl Orchestrator  (you — no separate window)
  browser-navigator  →  claude --agent browser-navigator      [spawned at crawl start]
  rule-extractor     →  claude --agent business-rule-extractor [spawned on first observation]
  validator          →  claude --agent validation-agent        [spawned on first rule candidate]
  wiki-curator       →  claude --agent wiki-curator            [spawned on first validated rule]
  report-writer      →  claude --agent report-writer           [spawned if report requested]
  ingestion-agent    →  claude --agent ingestion-agent         [spawned if input/ has files]
  observer           →  claude --agent observer-qa             [spawned after wiki has ≥3 pages]
```

Switch between windows with `Ctrl-b w` (interactive list) or `Ctrl-b n` / `Ctrl-b p`.

## Installing tmux

tmux must be installed before running the agent team scripts.

**macOS**
```bash
brew install tmux
```

**Ubuntu / Debian**
```bash
sudo apt update && sudo apt install tmux
```

**Fedora / RHEL / Amazon Linux**
```bash
sudo dnf install tmux
```

**Windows**
tmux runs natively on WSL (Windows Subsystem for Linux). Install WSL first, then use the Ubuntu instructions above. There is no native Windows tmux.

Verify the install:
```bash
tmux -V   # e.g. tmux 3.4
```

---

## tmux Cheatsheet

All tmux shortcuts start with the prefix **`Ctrl-b`** — press and release it, then press the next key.

### Navigating between agent windows

| Keys | Action |
|------|--------|
| `Ctrl-b 0` – `Ctrl-b 7` | Jump directly to a window by number |
| `Ctrl-b n` | Next window |
| `Ctrl-b p` | Previous window |
| `Ctrl-b w` | **Interactive window list with live previews** — use arrow keys to browse, `Enter` to switch |
| `Ctrl-b ,` | Rename the current window |

> **`Ctrl-b w` is the closest thing to a tiled overview.** It shows all 8 agent windows with a live content preview on the right, so you can see what each agent is doing before switching.

### Scrolling through Claude's output

Claude's responses can be longer than the terminal height. To scroll:

1. Press **`Ctrl-b [`** to enter scroll (copy) mode — the cursor moves to the top-right corner
2. Use **`↑` / `↓`** or **`PgUp` / `PgDn`** to scroll through the output
3. Press **`q`** to exit scroll mode and return to the live prompt

### Session management

| Command | Action |
|---------|--------|
| `Ctrl-b d` | Detach from the session (agents keep running in the background) |
| `tmux attach -t crawler-team` | Re-attach to the running session from any terminal |
| `Ctrl-b s` | List all tmux sessions |

### Stopping agents

**Stop a single agent window by name:**
```bash
tmux kill-window -t validator
tmux kill-window -t browser-navigator
```

**List all running agent windows:**
```bash
tmux list-windows
```

**Kill the entire tmux session:**
```bash
tmux kill-session -t crawler-team
```

**From inside tmux — kill just the current window:**
```bash
Ctrl-b &    # prompts for confirmation, then closes the window
```

### Tiled split-pane view (optional)

If you want to watch multiple agents simultaneously, you can open a new window and pull agents into split panes:

```bash
# From inside the tmux session, open a new window and tile any two agents side by side:
Ctrl-b c              # create a new window
Ctrl-b "             # split horizontally into two panes
# In each pane, run a read-only tail of an agent's state file, e.g.:
tail -f state/session-log.md
```

For a full side-by-side view of all agents, use `Ctrl-b w` to browse with live previews.

## Quick Start

### 1. Create and activate a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install .
playwright install
```

### 3. Open a tmux terminal in the project root

```bash
tmux new-session -s crawler-team -c /path/to/claude_business_crawler_studio
```

Or, if you already have a tmux session open, just `cd` to the project root inside it.

### 4. Start Claude and launch the crawl

```bash
claude
```

Then ask Claude to crawl:

```text
/start-crawl target_url="https://your-app.example.com" auth_mode="manual" crawl_scope="authorized-only"
```

Claude will create agent windows in your tmux session as the pipeline progresses. Switch between windows with `Ctrl-b w` to watch each agent.

### 5. Resume a previous session

Start Claude again in the same tmux terminal and run:

```text
/start-crawl target_url="https://your-app.example.com" auth_mode="manual" crawl_scope="authorized-only" resume=true
```

Or run the crawler directly:

```bash
python crawler/main.py --resume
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
