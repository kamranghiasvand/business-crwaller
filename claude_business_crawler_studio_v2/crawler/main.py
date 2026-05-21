import typer
from pathlib import Path
from rich import print
import sqlite3
from datetime import datetime

app = typer.Typer()
STATE = Path("state")
DB = STATE / "crawl.db"

def ensure_dirs():
    for d in [
        "state/agent-briefs",
        "wiki/entities",
        "wiki/workflows",
        "wiki/business-rules",
        "wiki/validations",
        "wiki/ui-components",
        "wiki/ingested-docs",
        "wiki/references",
        "evidence/screenshots",
        "evidence/dom",
        "evidence/network",
        "evidence/console",
        "evidence/forms",
        "reports",
        "input",
    ]:
        Path(d).mkdir(parents=True, exist_ok=True)

def init_db():
    ensure_dirs()
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS pages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT UNIQUE,
            status TEXT,
            depth INTEGER,
            last_seen TEXT,
            notes TEXT
        )
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT,
            message TEXT,
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

def write_initial_state():
    files = {
        "state/crawl-plan.md": "# Crawl Plan\n\nPending initialization by /start-crawl.\n",
        "state/task-board.md": "# Task Board\n\n## Active\n\n## Pending\n\n## Blocked\n\n## Failed\n\n## Completed\n",
        "state/session-log.md": f"# Session Log\n\nStarted: {datetime.utcnow().isoformat()}Z\n",
        "state/resume.md": "# Resume State\n\nNo active crawl yet.\n",
        "state/blocked-pages.md": "# Blocked Pages\n",
        "state/open-questions.md": "# Open Questions\n",
        "state/qa-findings.md": "# QA Findings\n",
        "wiki/index.md": "# LLM Wiki Index\n",
        "wiki/changelog.md": "# Wiki Changelog\n",
    }
    for path, content in files.items():
        p = Path(path)
        if not p.exists():
            p.write_text(content, encoding="utf-8")

@app.command()
def run(resume: bool = False):
    init_db()
    write_initial_state()
    if resume:
        print("[yellow]Resume mode enabled.[/yellow]")
    print("[green]Claude Business Crawler Studio v2 initialized.[/green]")
    print("[cyan]Use /start-crawl from Claude Code to coordinate the agent team.[/cyan]")

if __name__ == "__main__":
    app()
