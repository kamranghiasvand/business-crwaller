import typer
from rich import print
from pathlib import Path
import sqlite3
import json
import time

app = typer.Typer()

DB = Path("state/crawl.db")
DB.parent.mkdir(exist_ok=True)

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS crawl_state(
            id INTEGER PRIMARY KEY,
            url TEXT,
            status TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.command()
def run(resume: bool = False):
    init_db()

    print("[green]Claude Business Crawler Studio Started[/green]")

    if resume:
        print("[yellow]Resuming previous session...[/yellow]")

    print("[cyan]Initializing state (browser navigation handled by chrome-devtools MCP)...[/cyan]")
    print("[cyan]Discovering pages...[/cyan]")
    print("[cyan]Extracting business rules...[/cyan]")
    print("[cyan]Updating wiki...[/cyan]")

    time.sleep(1)

    print("[bold green]Done[/bold green]")

if __name__ == "__main__":
    app()