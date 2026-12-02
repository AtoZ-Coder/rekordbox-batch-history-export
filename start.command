#!/bin/bash
# Double-click to start Rekordbox Stats. First run sets up Python packages (needs internet once).
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  # macOS's built-in python3 is too old for pyrekordbox, so pick the first 3.11+ we can find.
  PY=$(for p in python3.14 python3.13 python3.12 python3.11 python3; do
         command -v $p >/dev/null && $p -c 'import sys; sys.exit(sys.version_info < (3, 11))' 2>/dev/null && { echo $p; break; }
       done)
  if [ -z "$PY" ]; then
    echo "Rekordbox Stats needs Python 3.11 or newer. Install it from https://www.python.org/downloads/ (or: brew install python), then run this again."
    read -n1 -p "Press any key to close."; exit 1
  fi
  echo "First run: setting up with $PY (takes a minute)…"
  "$PY" -m venv .venv && .venv/bin/python -m pip install -q --disable-pip-version-check -r requirements.txt || { rm -rf .venv; echo "Setup failed (see above)."; read -n1; exit 1; }
fi
exec .venv/bin/python -m rbstats "$@"
