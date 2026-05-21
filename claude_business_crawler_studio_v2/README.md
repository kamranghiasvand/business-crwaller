# Claude Business Crawler Studio v2

Agent Team Edition for Claude Code.

## What changed in v2

- Added root `CLAUDE.md`
- Added Claude Agent Team design
- Added detailed `/start-crawl` skill
- Added tmux multi-session coordination
- Added detailed skill arguments
- Added state/resume model
- Added evidence and validation workflows

## Quick Start

```bash
npm install
pip install -r requirements.txt
playwright install
```

Start tmux workspace:

```bash
bash scripts/start_tmux_team.sh
```

Then in Claude Code:

```text
/start-crawl target_url="https://example.com" auth_mode="manual" crawl_scope="authorized-only" max_depth=3
```
