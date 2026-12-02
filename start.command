#!/bin/bash
# Double-click to start Rekordbox Stats. First run sets up Python packages (needs internet once).
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  echo "First run: setting up (this takes a minute)…"
  python3 -m venv .venv && .venv/bin/python -m pip install -q -r requirements.txt || { echo "Setup failed."; read -n1; exit 1; }
fi
exec .venv/bin/python -m rbstats "$@"
