# Rekordbox Stats: Guide

- [Where your play history comes from](#where-your-play-history-comes-from)
- [Web app or Mac app?](#web-app-or-mac-app)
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
| USB stick (Rekordbox 7 export) | `/Volumes/<stick>/PIONEER/rekordbox/exportLibrary.db` | Sets played on CDJs/XDJs from that stick, until Rekordbox imports them |

Rekordbox 6 and 7 store `master.db` the same way (same encryption, same tables), so both work.
This was checked against the Rekordbox 6 test database that ships with pyrekordbox.
Rekordbox 6 USB exports are different: they only contain the older `export.pdb`, which this app doesn't read.

History folders are skipped. Sets with no tracks still appear in the Sets list and exports, but don't count towards stats.

## Web app or Mac app?

The **[web app](https://atoz-coder.github.io/rekordbox-batch-history-export/)** needs no install: press *Open library file…* and pick your `master.db` or a USB's `exportLibrary.db` (the README says where they are). The **Mac app** (`start.command`) finds your library and plugged-in USB sticks automatically, and exports straight to your Desktop. The pages, tabs and numbers are identical in both.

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
3. Plug it into your computer.
   - *Mac app:* press **↻ Rescan**. It appears as `USB: <stick name>`.
   - *Web app:* press **Open library file…** and pick `PIONEER/rekordbox/exportLibrary.db` on the stick. Select it together with your `master.db` to see both at once.

Pick **All libraries** to combine the Mac and every connected stick. If Rekordbox has already imported a set from the stick, it would otherwise appear twice. Sets with the same date and the same tracks in the same order are counted once.

You can unplug the stick at any time. The app only reads it while loading.

## Exporting tracklists

In the **web app**, **Export TXT** downloads `Rekordbox_Histories.zip` with one `.txt` per set. In the **Mac app** it writes them to your Desktop:

```
~/Desktop/Rekordbox_Histories/This computer (Rekordbox)/HISTORY 2026-11-28.txt
```

```
HISTORY 2026-11-28

001. Artist - Title
002. Artist - Title
```

Re-exporting overwrites the same files. Characters that aren't allowed in file names (`/ : * ? " < > |`) are replaced with `_`. Duplicate names get ` (2)`, ` (3)`… added.

## Reading tracklists someone sent you

If another DJ sends you their `Rekordbox_Histories.zip` (or loose `.txt` files), open the web app, press **Open library file…** and pick the `.zip` or the `.txt` files. You get the same Stats, Sets and All tracks views. A zip of the Mac app's Desktop folder works too.

A tracklist only holds artist and title, so BPM, key, genre and hours stay empty. Dates come from the set name (`HISTORY 2026-11-28`). Tracks are split into artist and title at the first ` - `. You can open their zip together with your own library to compare: a set that's in both only counts once.

## Troubleshooting

| Problem | Fix |
|---|---|
| Web app: can't find `master.db` on a Mac | The Library folder is hidden. In the file picker press **Cmd+Shift+G**, paste `~/Library/Pioneer/rekordbox` and press Enter. |
| Web app: *"isn't a Rekordbox … database"* | Pick `master.db` (not `master.backup…db` or `datafile.edb`) or `exportLibrary.db`. If it is the right file, your Rekordbox version may be newer than this app supports. |
| Web app: stuck on "Loading the database engine" | The ~4 MB engine comes from cdn.jsdelivr.net. Check your connection, and that an ad blocker or company network isn't blocking it. |
| *"needs Python 3.11 or newer"* | Install Python from [python.org](https://www.python.org/downloads/) or `brew install python`, then double-click `start.command` again. |
| *"Setup failed"* | Check your internet connection and run it again. To start over: `rm -rf .venv`. |
| macOS won't open `start.command` | Right-click → **Open** → **Open**. If it's "not executable": `chmod +x start.command`. |
| *"No Rekordbox library found"* | Rekordbox has never been run on this Mac and no USB is plugged in. Run `./start.command list` to see what's detected. |
| My USB doesn't show up | Press **↻ Rescan**. The stick must contain `PIONEER/rekordbox/exportLibrary.db`, which Rekordbox 7 creates when exporting. Older sticks with only `export.pdb` aren't supported yet. |
| My Rekordbox 6 USB stick isn't read | Rekordbox 6 sticks only have `export.pdb`. Plug the stick in while Rekordbox is open so it imports the stick's play history, then use your computer's `master.db`. |
| Latest set is missing | Quit Rekordbox and press **↻ Rescan**. Rekordbox writes history when the session ends. |
| An error box mentions `sqlcipher` or "file is not a database" | The database is encrypted with an unknown key. Usually that means a very new Rekordbox version. Update with `.venv/bin/pip install -U pyrekordbox`. |
| Port 8765 is busy | The app automatically tries the next free port (8766, 8767…). Use the address it prints. |
| The same song counts as two tracks | Its artist or title is spelled differently in the two files. Tracks are matched on artist + title, ignoring upper/lower case. |

Still stuck? Open an issue with the output of `./start.command list` and any error shown in the Terminal window.

## How it works

**Run it from source**

```bash
git clone https://github.com/AtoZ-Coder/rekordbox-batch-history-export.git && cd rekordbox-batch-history-export
./start.command            # Mac app (creates .venv on first run)
./start.command list       # show which libraries were found
./start.command export     # export every library to ~/Desktop/Rekordbox_Histories/
.venv/bin/python -m unittest
node --test tests/*.mjs
```

To work on the web app, serve `rbstats/static/` with any static server (e.g. `python3 -m http.server -d rbstats/static`). README screenshots in `docs/images/` use made-up demo data, never a real library.


One page (`rbstats/static/index.html`) runs in two modes. When it loads, it asks for `api/sources`:
- **Mac app** (`python -m rbstats`): the request succeeds, so Python finds and reads the libraries and the page shows them.
- **Web app** (GitHub Pages): there's no server, so the page shows *Open library file…* and reads the files itself with `reader.js`.

Statistics, set ordering, merging and the `.txt` format live in one place, `stats.js`, which both modes use.

```
start.command          sets up .venv on first run, then runs `python -m rbstats`
rbstats/
  sources.py           Mac app: finds libraries, copies each DB to a temp dir, loads histories (pyrekordbox)
  export.py            Mac app: writes .txt files to the Desktop
  server.py            Mac app: local web server (Python standard library) + JSON API
  static/              the web app, published as-is to GitHub Pages
    index.html         UI (plain HTML/CSS/JS, no build step)
    stats.js           statistics, merging, .txt format (shared by both modes)
    reader.js          web app: decrypts and queries a picked .db file in the browser
tests/                 python -m unittest  ·  node --test tests/*.mjs
.github/workflows/     runs the JS tests and publishes rbstats/static to GitHub Pages on push to main
```

**Read-only by design.**
- *Mac app:* `sources._snapshot` copies the database (plus any `-wal`/`-shm` files) to a temp folder. pyrekordbox opens the copy, which is deleted afterwards.
- *Web app:* the picked file is read into memory and opened with [sqlcipher-wasm](https://github.com/7mind/sqlcipher-wasm), SQLCipher compiled to WebAssembly and loaded from jsDelivr (pinned to v1.4.0). Nothing is sent anywhere.
- *Both:* Rekordbox databases are encrypted. They're opened with the keys pyrekordbox publishes; `reader.js` stores them obfuscated in the same way pyrekordbox does.

**Data model.** Every library is normalised to the same shape:

```
{name, date: "YYYY-MM-DD", tracks: [{title, artist, genre, bpm, key, length (seconds)}]}
```

The date comes from the set name (`HISTORY 2026-11-28`) and falls back to the creation date.

**Mac app API** (only on `127.0.0.1`):

| Endpoint | Returns |
|---|---|
| `GET /api/sources` | Libraries found right now |
| `GET /api/histories?source=<id>` | `{label, histories}` for one library |
| `POST /api/export?source=<id\|all>` | Writes `.txt` files to the Desktop (one folder per library), returns the folders |

**Dependencies.** The Mac app needs only `pyrekordbox`. The web app loads two pinned files from CDNs: sqlcipher-wasm (jsDelivr), plus JSZip (cdnjs) only when you export. There's no build step.
