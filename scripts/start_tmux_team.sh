#!/usr/bin/env bash
# RETIRED: Agent windows are now created on demand by Claude itself.
#
# New workflow:
#   1. Open a tmux terminal in the project root.
#   2. Run: claude
#   3. Ask Claude to crawl a URL — it will spawn agent windows as needed.
#
# This script is kept only as a reference for the window/agent mapping.

set -euo pipefail

echo "This script is no longer the primary entry point."
echo ""
echo "To start a crawl:"
echo "  1. Open a tmux terminal in the project root"
echo "  2. Run: claude"
echo "  3. Ask Claude to crawl a URL"
echo ""
echo "Claude will dynamically create agent windows in your tmux session"
echo "as each pipeline stage needs them."
echo ""
echo "Agent window → agent flag mapping (for reference):"
echo "  browser-navigator  →  claude --agent browser-navigator"
echo "  rule-extractor     →  claude --agent business-rule-extractor"
echo "  validator          →  claude --agent validation-agent"
echo "  wiki-curator       →  claude --agent wiki-curator"
echo "  report-writer      →  claude --agent report-writer"
echo "  ingestion-agent    →  claude --agent ingestion-agent"
echo "  observer           →  claude --agent observer-qa"
