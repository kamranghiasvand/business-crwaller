#!/usr/bin/env bash
set -euo pipefail

SESSION="${1:-crawler-team}"
WINDOW="${2:-}"

if ! tmux has-session -t "$SESSION" 2>/dev/null; then
  echo "No tmux session named '$SESSION' is running."
  exit 0
fi

if [[ -n "$WINDOW" ]]; then
  # Kill a single window
  if tmux list-windows -t "$SESSION" -F "#{window_name}" | grep -qx "$WINDOW"; then
    tmux kill-window -t "$SESSION:$WINDOW"
    echo "Killed window '$WINDOW' in session '$SESSION'."
  else
    echo "Window '$WINDOW' not found in session '$SESSION'."
    echo ""
    echo "Available windows:"
    tmux list-windows -t "$SESSION" -F "  #{window_index}  #{window_name}"
    exit 1
  fi
else
  # Kill the entire session
  tmux kill-session -t "$SESSION"
  echo "Killed tmux session '$SESSION' (all agents stopped)."
fi
