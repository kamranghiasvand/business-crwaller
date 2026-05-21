#!/usr/bin/env python3
"""Check Obsidian-style wiki links for missing page targets."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

WIKI_LINK = re.compile(r"(?<!!)\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")


def normalize(name: str) -> str:
    return name.strip().replace("/", " ").lower()


def collect_pages(root: Path) -> dict[str, Path]:
    pages = {}
    for path in root.rglob("*.md"):
        rel_parts = set(path.relative_to(root).parts)
        if "raw" in rel_parts:
            continue
        pages[normalize(path.stem)] = path
    return pages


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Obsidian wiki links.")
    parser.add_argument("wiki_path", help="Path to the wiki root")
    args = parser.parse_args()
    root = Path(args.wiki_path)
    if not root.exists():
        print(f"ERROR: wiki path does not exist: {root}", file=sys.stderr)
        return 2

    pages = collect_pages(root)
    broken = []
    outbound_counts = {path: 0 for path in pages.values()}
    inbound_counts = {path: 0 for path in pages.values()}

    for path in pages.values():
        text = path.read_text(encoding="utf-8", errors="replace")
        for match in WIKI_LINK.finditer(text):
            outbound_counts[path] += 1
            target_name = normalize(match.group(1))
            target = pages.get(target_name)
            if target is None:
                broken.append((path, match.group(1)))
            else:
                inbound_counts[target] += 1

    orphans = [p for p, count in inbound_counts.items() if count == 0 and p.name.lower() != "index.md"]

    if broken:
        print("Broken wiki links:")
        for path, target in broken:
            print(f"- {path}: [[{target}]]")
    if orphans:
        print("Orphan pages:")
        for path in sorted(orphans):
            print(f"- {path}")

    if broken:
        return 1

    print(f"OK: checked {len(pages)} page(s); {len(orphans)} orphan page(s) reported")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
