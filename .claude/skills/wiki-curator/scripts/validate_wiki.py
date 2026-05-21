#!/usr/bin/env python3
"""Validate basic wiki page hygiene for the wiki-curator skill."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_PATTERNS = {
    "summary": re.compile(r"\*\*Summary\*\*\s*:", re.IGNORECASE),
    "sources": re.compile(r"\*\*Sources\*\*\s*:", re.IGNORECASE),
    "last_updated": re.compile(r"\*\*Last updated\*\*\s*:", re.IGNORECASE),
    "related_pages": re.compile(r"^##\s+Related pages\s*$", re.IGNORECASE | re.MULTILINE),
    "tags": re.compile(r"^##\s+Tags\s*$", re.IGNORECASE | re.MULTILINE),
}

SKIP_NAMES = {"index.md", "log.md", "schema.md", "source-registry.md", "tag-registry.md", "relation-registry.md", "SKILL.md"}
SKIP_DIRS = {"raw", "references", "scripts", "agents", "assets", ".git"}


def iter_pages(root: Path):
    for path in root.rglob("*.md"):
        rel_parts = set(path.relative_to(root).parts)
        if rel_parts & SKIP_DIRS or path.name in SKIP_NAMES:
            continue
        yield path


def validate(root: Path) -> int:
    if not root.exists():
        print(f"ERROR: wiki path does not exist: {root}", file=sys.stderr)
        return 2

    issues = []
    pages = list(iter_pages(root))
    for path in pages:
        text = path.read_text(encoding="utf-8", errors="replace")
        if not text.lstrip().startswith("# "):
            issues.append((path, "missing top-level '# Page Title' heading"))
        for name, pattern in REQUIRED_PATTERNS.items():
            if not pattern.search(text):
                issues.append((path, f"missing required section or field: {name}"))

    if not pages:
        print("WARN: no curated markdown pages found")

    if issues:
        print("Wiki validation issues:")
        for path, issue in issues:
            print(f"- {path}: {issue}")
        return 1

    print(f"OK: validated {len(pages)} curated markdown page(s)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate wiki-curator page template compliance.")
    parser.add_argument("wiki_path", help="Path to the wiki root")
    args = parser.parse_args()
    return validate(Path(args.wiki_path))


if __name__ == "__main__":
    raise SystemExit(main())
