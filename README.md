# Rekordbox Stats

A small local app for DJs: see every set you've played, export them as text, and find out what you play most.

It reads **your Rekordbox library on this computer** and **any USB stick exported from Rekordbox** (plug it in, press *Rescan*). Nothing is uploaded anywhere and nothing is ever written to your library or USB: each database is copied to a temp folder and the copy is read.

## Features
- **Stats**: sets played, total plays, unique tracks/artists, hours of music, repeat rate, most played tracks, top artists, genres, BPM ranges, keys, plays per month.
- **Sets**: browse every history (set) with BPM, key and length per track; download any set as `.txt`.
- **All tracks**: searchable list of everything you've played, with play counts and when you last played it.
- **Export TXT**: writes one `.txt` per set to `~/Desktop/Rekordbox_Histories/<library name>/` (re-runs overwrite).
- **All libraries**: when a USB is plugged in you can view the computer and USB together; a set that exists in both is counted once.

## Start it
Double-click `start.command` (macOS). The first run creates `.venv` and installs `pyrekordbox` (needs internet once), then your browser opens at `http://127.0.0.1:8765`.

From a terminal:
```bash
./start.command            # web app
./start.command list       # show detected libraries
./start.command export     # export every library to ~/Desktop/Rekordbox_Histories/
```

Tip: close Rekordbox first so you see its latest histories.

## Where it looks
| Library | Path |
|---|---|
| This computer (macOS) | `~/Library/Pioneer/rekordbox/master.db` |
| This computer (Windows) | `%APPDATA%\Pioneer\rekordbox\master.db` |
| USB sticks | `<drive>/PIONEER/rekordbox/exportLibrary.db` |

USB support needs a stick exported by Rekordbox 7 (which writes `exportLibrary.db`). Sticks with only the older `export.pdb` aren't read yet.

## Layout
```
rbstats/sources.py   find libraries, load histories (read-only copies)
rbstats/stats.py     statistics
rbstats/export.py    .txt export
rbstats/server.py    local web server + JSON API
rbstats/static/      the web page
```
