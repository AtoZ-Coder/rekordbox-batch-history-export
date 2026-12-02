# Rekordbox Stats

See every DJ set you've played in Rekordbox, export the tracklists as text, and find out what you actually play most.

Works with **your Rekordbox library on your Mac** and **any USB stick exported from Rekordbox 7**. Plug in a stick, press *Rescan* and its play history appears. Everything runs locally in your browser. Nothing is uploaded, and your library and USB are never modified.

## Features

| | |
|---|---|
| **Stats** | Sets played, total plays, unique tracks and artists, hours of music, repeat rate, most played tracks, top artists, genres, BPM ranges, keys, plays per month |
| **Sets** | Every set (Rekordbox *History*) with BPM, key and length per track; download any set as `.txt` |
| **All tracks** | Searchable list of everything you've played, with play counts and last played date |
| **Export TXT** | One `.txt` tracklist per set, written to `~/Desktop/Rekordbox_Histories/` |
| **All libraries** | View your Mac and USB sticks together; a set that exists in both is counted once |

## Requirements

- macOS
- Python **3.11 or newer**. Check with `python3 --version`. If it's older, install it from [python.org](https://www.python.org/downloads/) or with `brew install python`.
- Rekordbox 6 or 7 on the Mac, and/or a USB stick exported from Rekordbox 7

## Setup

**1. Download**

```bash
git clone https://github.com/AtoZ-Coder/rekordbox-batch-history-export.git
cd rekordbox-batch-history-export
```

Or, without git: click **Code → Download ZIP** on GitHub and unzip it.

**2. Start it**

Double-click **`start.command`** in Finder, or from a terminal:

```bash
./start.command
```

The first run creates a private Python environment in `.venv/` and installs [pyrekordbox](https://github.com/dylanljones/pyrekordbox). This takes about a minute and needs internet once. Then your browser opens at <http://127.0.0.1:8765>.

To stop it, close the Terminal window or press `Ctrl+C`.

> **macOS says the file "can't be opened"?** Right-click `start.command` → **Open** → **Open**. You only have to do this once. If it says the file isn't executable, run `chmod +x start.command`.

## Using it

1. **Close Rekordbox** so its latest histories are saved to disk.
2. Pick a library in the drop-down at the top: *This computer*, a USB stick, or *All libraries*.
3. Plugged in a USB after starting? Press **↻ Rescan**.
4. Press **Export TXT** to write every set's tracklist to `~/Desktop/Rekordbox_Histories/<library>/`.

From the terminal:

```bash
./start.command list      # show which libraries were found
./start.command export    # export every library to ~/Desktop/Rekordbox_Histories/
```

The full guide, with troubleshooting, is in **[docs/GUIDE.md](docs/GUIDE.md)**.

## Is it safe for my library?

Yes. The app never opens your real database files. It copies each one to a temporary folder, reads the copy and then deletes it. Your Rekordbox collection, playlists, cues and USB sticks are never changed. The web page is only reachable from your own computer (`127.0.0.1`).

## Limitations

- macOS only.
- USB sticks need the `PIONEER/rekordbox/exportLibrary.db` file that Rekordbox 7 writes. Sticks that only have the older `export.pdb` aren't read yet.
- Tracks are matched by artist and title, so the same song from two different files counts as one track.

## Development

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m rbstats              # run
.venv/bin/python -m unittest             # tests (no Rekordbox needed)
```

See [docs/GUIDE.md#how-it-works](docs/GUIDE.md#how-it-works) for the code layout and API.

Built on [pyrekordbox](https://github.com/dylanljones/pyrekordbox). Not affiliated with AlphaTheta or Pioneer DJ.

## License

[MIT](LICENSE)
