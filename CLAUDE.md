# Rekordbox Stats

Local web app (`python -m rbstats`) that reads Rekordbox histories from the local `master.db` and from any mounted USB's `PIONEER/rekordbox/exportLibrary.db`, shows play stats, and exports one `.txt` per history. User docs: README.md, docs/GUIDE.md (keep both in sync with behaviour changes).

- Read-only, always: databases are copied to a temp dir before opening (`sources._snapshot`). Never open, edit, move or rename the real `master.db` or USB files directly.
- No extra deps beyond `pyrekordbox` (stdlib `http.server`, vanilla JS page, no CDN). Keep it that way.
- Run: `./start.command` (creates `.venv`, needs Python 3.11+). Tests: `python -m unittest` (no library needed).
- `export_rekordbox_histories.py` is the original one-file script, superseded by `python -m rbstats export`.
- Status: local master.db path tested. USB/OneLibrary path written against pyrekordbox 0.5.0 models but not yet tested on a real stick.
