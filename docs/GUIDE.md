# Rekordbox Stats: Guide

- [Where your play history comes from](#where-your-play-history-comes-from)
- [The app, tab by tab](#the-app-tab-by-tab)
- [Using a USB stick](#using-a-usb-stick)
- [Exporting tracklists](#exporting-tracklists)
- [Troubleshooting](#troubleshooting)
- [How it works](#how-it-works)

## Where your play history comes from

Rekordbox keeps a **History** playlist for every session, named like `HISTORY 2026-11-28`. When several sessions happen on one day they become `HISTORY 2026-11-28 (1)`, `(2)` and so on. This app calls each of those a **set**.

| Library | File the app reads | Contains |
|---|---|---|
| This computer | `~/Library/Pioneer/rekordbox/master.db` | Sets played in Rekordbox, plus USB histories that Rekordbox imported |
| USB stick | `/Volumes/<stick>/PIONEER/rekordbox/exportLibrary.db` | Sets played on CDJs/XDJs from that stick, until Rekordbox imports them |

History folders are skipped. Sets with no tracks still appear in the Sets list and exports, but don't count towards stats.

## The app, tab by tab

**Stats**
- *Sets, tracks played, unique tracks, artists*: totals across the selected library.
- *Hours of music*: the summed length of every track played. This is the music's length, not how long you actually played each track.
- *Repeat rate*: the share of plays that were a track you'd already played before. 0% means every play was a different track.
- *Most played tracks*: top 25, with the date each was last played.
- *Top artists, Genres, BPM, Keys, Tracks per month*: counts over every play. Genre and key come from your Rekordbox tags, so untagged tracks are left out of those charts.

**Sets**: newest first. Click a set to see its tracklist and press *Download .txt* to save it.

**All tracks**: every track you've played, most played first. Type in the box to filter by title, artist or genre.

The library drop-down is remembered between visits.

## Using a USB stick

1. Export your playlists to the stick from Rekordbox 7 as usual.
2. DJ with it. The CDJ/XDJ writes the history onto the stick.
3. Plug it into your Mac and press **↻ Rescan**. It appears as `USB: <stick name>`.

Pick **All libraries** to combine the Mac and every connected stick. If Rekordbox has already imported a set from the stick, it would otherwise appear twice. Sets with the same date and the same tracks in the same order are counted once.

You can unplug the stick at any time. The app only reads it while loading.

## Exporting tracklists

**Export TXT** writes one file per set:

```
~/Desktop/Rekordbox_Histories/This computer (Rekordbox)/HISTORY 2026-11-28.txt
```

```
HISTORY 2026-11-28

001. Artist - Title
002. Artist - Title
```

Re-exporting overwrites the same files. Characters that aren't allowed in file names (`/ : * ? " < > |`) are replaced with `_`. Duplicate names get ` (2)`, ` (3)`… added.

## Troubleshooting

| Problem | Fix |
|---|---|
| *"needs Python 3.11 or newer"* | Install Python from [python.org](https://www.python.org/downloads/) or `brew install python`, then double-click `start.command` again. |
| *"Setup failed"* | Check your internet connection and run it again. To start over: `rm -rf .venv`. |
| macOS won't open `start.command` | Right-click → **Open** → **Open**. If it's "not executable": `chmod +x start.command`. |
| *"No Rekordbox library found"* | Rekordbox has never been run on this Mac and no USB is plugged in. Run `./start.command list` to see what's detected. |
| My USB doesn't show up | Press **↻ Rescan**. The stick must contain `PIONEER/rekordbox/exportLibrary.db`, which Rekordbox 7 creates when exporting. Older sticks with only `export.pdb` aren't supported yet. |
| Latest set is missing | Quit Rekordbox and press **↻ Rescan**. Rekordbox writes history when the session ends. |
| An error box mentions `sqlcipher` or "file is not a database" | The database is encrypted with an unknown key. Usually that means a very new Rekordbox version. Update with `.venv/bin/pip install -U pyrekordbox`. |
| Port 8765 is busy | The app automatically tries the next free port (8766, 8767…). Use the address it prints. |
| The same song counts as two tracks | Its artist or title is spelled differently in the two files. Tracks are matched on artist + title, ignoring upper/lower case. |

Still stuck? Open an issue with the output of `./start.command list` and any error shown in the Terminal window.

## How it works

```
start.command        sets up .venv on first run, then runs `python -m rbstats`
rbstats/
  sources.py         finds libraries, copies each DB to a temp dir, loads histories
  stats.py           turns histories into statistics
  export.py          writes .txt tracklists
  server.py          local web server (Python standard library) + JSON API
  static/index.html  the whole UI: plain HTML/CSS/JS, no build step, no CDN
tests/               unit tests: python -m unittest
```

**Read-only by design.** `sources._snapshot` copies the database (plus any `-wal`/`-shm` journal files) to a temp folder. pyrekordbox opens the copy, and the copy is deleted afterwards. Loaded libraries are cached in memory until the database file changes.

**Data model.** Both libraries are normalised to the same shape:

```
History(name, date "YYYY-MM-DD", tracks=[Track(title, artist, genre, bpm, key, length_seconds)])
```

The date comes from the set name (`HISTORY 2026-11-28`) and falls back to the creation date.

**API** (only on `127.0.0.1`):

| Endpoint | Returns |
|---|---|
| `GET /api/sources` | Libraries found right now |
| `GET /api/data?source=<id\|all>` | `{label, histories, stats}` |
| `GET /api/history.txt?source=<id>&index=<n>` | One set as a text download |
| `POST /api/export?source=<id\|all>` | Writes `.txt` files to the Desktop, returns the folder |

**Dependencies.** The only dependency is `pyrekordbox`, which brings SQLAlchemy and `sqlcipher3-wheels` for the encrypted databases. Keep it that way: the server and UI deliberately use only the standard library and plain JS.
