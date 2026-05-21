#!/usr/bin/env bash
set -euo pipefail

SESSION="${1:-crawler-team}"

if tmux has-session -t "$SESSION" 2>/dev/null; then
  echo "tmux session '$SESSION' already exists."
  echo "Attach with: tmux attach -t $SESSION"
  exit 0
fi

tmux new-session -d -s "$SESSION" -n "0-orchestrator"
tmux send-keys -t "$SESSION:0-orchestrator" "echo 'Crawl Orchestrator session ready. Start Claude Code here.'" C-m

for win in "1-browser-navigator" "2-rule-extractor" "3-validator" "4-wiki-curator" "5-report-writer" "6-ingestion-agent" "7-observer"; do
  tmux new-window -t "$SESSION" -n "$win"
  tmux send-keys -t "$SESSION:$win" "echo '$win agent session ready.'" C-m
done

echo "Created tmux session: $SESSION"
echo "Attach with: tmux attach -t $SESSION"
