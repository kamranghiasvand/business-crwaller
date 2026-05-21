# Claude Business Crawler Studio v1

Ready-to-go Claude Code setup for:
- Browser-based authenticated crawling
- Incremental LLM-Wiki knowledge extraction
- Business rule discovery and validation
- Resume/retry crawling sessions
- Human-in-the-loop CAPTCHA/security handling
- Evidence-backed reporting

## Core Stack
- Claude Code
- Playwright
- SQLite state tracking
- Markdown-based LLM Wiki
- Incremental ingestion pipeline

## Structure
- .claude/
  - agents/
  - skills/
  - commands/
- crawler/
- wiki/
- state/
- reports/
- ingest/

## Quick Start

```bash
npm install
pip install -r requirements.txt
playwright install
```

Run:

```bash
python crawler/main.py
```

Resume:

```bash
python crawler/main.py --resume
```

## Human Checkpoints
When bot protection or MFA appears:
- system pauses
- stores screenshot
- requests user intervention
- resumes automatically afterward

## LLM Wiki
Knowledge is stored incrementally:
- entities
- workflows
- business rules
- validation evidence
- screenshots
- references
- confidence scores

Inspired by:
https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f