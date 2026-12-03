# Rekordbox Stats

Rekordbox history stats + export. Two modes sharing one page (`rbstats/static/`): the Mac app (`python -m rbstats`, Python server) reads Rekordbox histories from the local `master.db` and from any mounted USB's `PIONEER/rekordbox/exportLibrary.db`, and the GitHub Pages web app reads a user-picked `.db` in the browser (`static/reader.js`, sqlcipher-wasm). Stats, merging, the .txt format and reading .txt/.zip tracklists back (`parseHistoryText`, web app only) live only in `static/stats.js`; keep its format in sync with `export.history_text`. User docs: README.md, docs/GUIDE.md (keep both in sync with behaviour changes).

- Read-only, always: databases are copied to a temp dir before opening (`sources._snapshot`). Never open, edit, move or rename the real `master.db` or USB files directly.
- No extra deps beyond `pyrekordbox` (stdlib `http.server`, vanilla JS, no build step). The web app loads pinned sqlcipher-wasm (jsDelivr) and JSZip (cdnjs).
- Pushing to main deploys `rbstats/static` to GitHub Pages (`.github/workflows/pages.yml`).
- Run: `./start.command` (creates `.venv`, needs Python 3.11+). Tests: `python -m unittest` and `node --test tests/*.mjs` (no library needed).
- `export_rekordbox_histories.py` is the original one-file script, superseded by `python -m rbstats export`.
- Rekordbox 6 master.db: same key + schema as 7; verified with pyrekordbox's `.testdata/rekordbox 6/master_locked.db` (sets added to a scratch copy). RB6 USB sticks (export.pdb only) are not supported.
- Status: local master.db tested in both modes (same numbers). USB/OneLibrary path written against pyrekordbox 0.5.0 models but not yet tested on a real stick.
