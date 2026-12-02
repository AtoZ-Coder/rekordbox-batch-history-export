# Rekordbox Stats

See every DJ set you've played in Rekordbox, export the tracklists as text, and find out what you actually play most.

### ▶ [Open the web app](https://atoz-coder.github.io/rekordbox-batch-history-export/)

No install. Works on Mac and Windows in Chrome, Edge, Safari or Firefox. Your files are read inside your browser and never uploaded.

## Features

| | |
|---|---|
| **Stats** | Sets played, total plays, unique tracks and artists, hours of music, repeat rate, most played tracks, top artists, genres, BPM ranges, keys, plays per month |
| **Sets** | Every set (Rekordbox *History*) with BPM, key and length per track; download any set as `.txt` |
| **All tracks** | Searchable list of everything you've played, with play counts and last played date |
| **Export TXT** | One `.txt` tracklist per set: a `.zip` download in the web app, or a folder on your Desktop in the Mac app |
| **All libraries** | Combine your computer and USB sticks; a set that exists in both is counted once |

## Two ways to use it

| | Web app | Mac app |
|---|---|---|
| Setup | None, just open the link | Python 3.11+, one double-click |
| Finding your library | You pick the file (see below) | Automatic, including USB sticks: plug in and press *Rescan* |
| Export | `.zip` download | Folder on your Desktop |
| Works on | Mac and Windows | Mac |

Both use the same page and the same numbers.

## Web app

1. **Close Rekordbox** so its latest histories are saved.
2. Open **https://atoz-coder.github.io/rekordbox-batch-history-export/**
3. Press **Open library file…** and pick one or more of:

| Library | File |
|---|---|
| USB stick | `PIONEER/rekordbox/exportLibrary.db` on the stick |
| Mac | `~/Library/Pioneer/rekordbox/master.db`. The Library folder is hidden: in the file picker press **Cmd+Shift+G** and paste `~/Library/Pioneer/rekordbox` |
| Windows | `%APPDATA%\Pioneer\rekordbox\master.db`. Paste `%APPDATA%\Pioneer\rekordbox` into the file picker's address bar |

The first time, it downloads a ~4 MB database engine. After that, reading a library takes a few seconds.

## Mac app

Use this if you want USB sticks found automatically, or exports saved straight to your Desktop.

**Requirements:** macOS and Python **3.11 or newer**. Check with `python3 --version`. If it's older, install it from [python.org](https://www.python.org/downloads/) or with `brew install python`.

```bash
git clone https://github.com/AtoZ-Coder/rekordbox-batch-history-export.git
cd rekordbox-batch-history-export
./start.command
```

Or download the ZIP from GitHub (**Code → Download ZIP**), unzip it and double-click **`start.command`**.

The first run creates a private Python environment in `.venv/` and installs [pyrekordbox](https://github.com/dylanljones/pyrekordbox). This takes about a minute and needs internet once. Then your browser opens at <http://127.0.0.1:8765>. To stop it, close the Terminal window or press `Ctrl+C`.

> **macOS says the file "can't be opened"?** Right-click `start.command` → **Open** → **Open**. You only have to do this once. If it says the file isn't executable, run `chmod +x start.command`.

From the terminal:

```bash
./start.command list      # show which libraries were found
./start.command export    # export every library to ~/Desktop/Rekordbox_Histories/
```

The full guide, with troubleshooting, is in **[docs/GUIDE.md](docs/GUIDE.md)**.

## Is it safe for my library?

Yes. Neither version ever changes your files:
- **Web app:** the browser reads the file you pick into memory. Nothing is uploaded or written back, and the page has no server.
- **Mac app:** it copies each database to a temporary folder, reads the copy and deletes it. The page is only reachable from your own computer (`127.0.0.1`).

## Limitations

- **Rekordbox 6 and 7 libraries** (`master.db`) both work; they use the same format.
- **USB sticks** need the `exportLibrary.db` file that Rekordbox 7 writes. Sticks exported by Rekordbox 6 only have the older `export.pdb`, which isn't read. Workaround: plug the stick in while Rekordbox is open so it imports the stick's play history, then open your `master.db` instead.
- Tracks are matched by artist and title, so the same song from two different files counts as one track.
- Rekordbox libraries are encrypted. Both versions use the key published by [pyrekordbox](https://github.com/dylanljones/pyrekordbox), so a future Rekordbox update could break reading until that's updated.

## Development

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m rbstats                # run the Mac app
.venv/bin/python -m unittest               # Python tests
node --test tests/*.mjs                    # JavaScript tests (stats, export format)
```

The web app is the `rbstats/static/` folder. Every push to `main` runs the JS tests and publishes that folder to GitHub Pages (`.github/workflows/pages.yml`). See [docs/GUIDE.md#how-it-works](docs/GUIDE.md#how-it-works) for the code layout.

Built on [pyrekordbox](https://github.com/dylanljones/pyrekordbox) and [sqlcipher-wasm](https://github.com/7mind/sqlcipher-wasm). Not affiliated with AlphaTheta or Pioneer DJ.

## License

[MIT](LICENSE)
