# Rekordbox Stats

Local web app (`python -m rbstats`) that reads Rekordbox histories from the local `master.db` and from any mounted USB's `PIONEER/rekordbox/exportLibrary.db`, shows play stats, and exports one `.txt` per history. See README.md.

- Read-only, always: databases are copied to a temp dir before opening (`sources._snapshot`). Never open, edit, move or rename the real `master.db` or USB files directly.
- No extra deps beyond `pyrekordbox` (stdlib `http.server`, vanilla JS page, no CDN). Keep it that way.
- Run: `./start.command` (creates `.venv`). The older env `~/rekordbox-export-env` also works: `~/rekordbox-export-env/bin/python -m rbstats`.
- `export_rekordbox_histories.py` is the original one-file script, superseded by `python -m rbstats export`.
- Tests: `python -m unittest` (no library needed). Local master.db path tested (20 sets). USB/OneLibrary path written against pyrekordbox 0.5.0 models but not yet tested on a real stick.
