"""Find Rekordbox libraries (local master.db and USB sticks) and load their histories.

Everything is read-only: each database is copied to a temp folder first and the
copy is opened, so nothing ever writes to your library or your USB.
"""

from __future__ import annotations

import hashlib
import re
import shutil
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

DATE_RE = re.compile(r"(\d{4})[-./](\d{2})[-./](\d{2})")


@dataclass
class Track:
    title: str
    artist: str
    genre: str = ""
    bpm: float | None = None
    key: str = ""
    length: int | None = None  # seconds


@dataclass
class History:
    name: str
    date: str  # YYYY-MM-DD or ""
    tracks: list[Track] = field(default_factory=list)


@dataclass
class Source:
    id: str
    label: str
    kind: str  # "local" | "usb"
    path: Path


# --------------------------------------------------------------------- discovery


LOCAL_DB = Path.home() / "Library/Pioneer/rekordbox/master.db"  # shortcut: macOS only, add %APPDATA% path if Windows is ever needed


def _sid(path: Path) -> str:
    return hashlib.sha1(str(path).encode()).hexdigest()[:10]


def find_sources() -> list[Source]:
    """Return every library we can see right now. Call again after plugging in a USB."""
    found: list[Source] = []
    if LOCAL_DB.exists():
        found.append(Source(_sid(LOCAL_DB), "This computer (Rekordbox)", "local", LOCAL_DB))
    for vol in Path("/Volumes").glob("*"):
        db = vol / "PIONEER" / "rekordbox" / "exportLibrary.db"
        try:
            if db.exists():
                found.append(Source(_sid(db), f"USB: {vol.name or vol}", "usb", db))
        except OSError:
            continue
    return found


# --------------------------------------------------------------------- loading


def _snapshot(db: Path) -> Path:
    """Copy the database (plus any -wal/-shm journal) to a temp dir and return the copy."""
    tmp = Path(tempfile.mkdtemp(prefix="rbstats-"))
    for suffix in ("", "-wal", "-shm"):
        src = Path(str(db) + suffix)
        if src.exists():
            shutil.copy2(src, tmp / (db.name + suffix))
    return tmp / db.name


def _date_of(name: str, fallback) -> str:
    m = DATE_RE.search(name or "")
    if m:
        return "-".join(m.groups())
    if fallback:
        return str(fallback)[:10]
    return ""


def _load_local(path: Path) -> list[History]:
    from pyrekordbox import MasterDatabase

    copy = _snapshot(path)
    db = MasterDatabase(path=copy, db_dir=path.parent)
    try:
        out = []
        for h in db.get_history():
            if h.Attribute == 1:  # folder
                continue
            songs = sorted(h.Songs, key=lambda s: (s.TrackNo is None, s.TrackNo or 0, str(s.ID)))
            tracks = []
            for s in songs:
                c = s.Content
                if c is None:
                    tracks.append(Track("Unknown title", ""))
                    continue
                tracks.append(
                    Track(
                        title=c.Title or c.FileNameL or "Unknown title",
                        artist=(c.Artist.Name if c.Artist else "") or "",
                        genre=(c.Genre.Name if c.Genre else "") or "",
                        bpm=(c.BPM / 100) if c.BPM else None,
                        key=(c.Key.ScaleName if c.Key else "") or "",
                        length=c.Length or None,
                    )
                )
            out.append(History(h.Name or "History", _date_of(h.Name, h.DateCreated), tracks))
        return out
    finally:
        db.close()
        shutil.rmtree(copy.parent, ignore_errors=True)


def _load_usb(path: Path) -> list[History]:
    from pyrekordbox.onelibrary import OneLibrary

    copy = _snapshot(path)
    db = OneLibrary(copy)
    try:
        out = []
        for h in db.get_history():
            if h.children or (not h.songs and str(h.attribute or "") == "1"):  # folder
                continue
            songs = sorted(h.songs, key=lambda s: (s.sequenceNo is None, s.sequenceNo or 0))
            tracks = []
            for s in songs:
                c = s.content
                if c is None:
                    tracks.append(Track("Unknown title", ""))
                    continue
                tracks.append(
                    Track(
                        title=c.title or c.fileName or "Unknown title",
                        artist=(c.artist.name if c.artist else "") or "",
                        genre=(c.genre.name if c.genre else "") or "",
                        bpm=(c.bpmx100 / 100) if c.bpmx100 else None,
                        key=(c.key.name if c.key else "") or "",
                        length=round(c.length / 1000) if c.length else None,
                    )
                )
            out.append(History(h.name or "History", _date_of(h.name, None), tracks))
        return out
    finally:
        db.close()
        shutil.rmtree(copy.parent, ignore_errors=True)


def load_histories(source: Source) -> list[History]:
    loader = _load_local if source.kind == "local" else _load_usb
    hs = loader(source.path)
    hs.sort(key=lambda h: (h.date or "9999", natural_key(h.name)))
    return hs


def natural_key(name: str):
    """'HISTORY (10)' sorts after 'HISTORY (9)'."""
    return [int(p) if p.isdigit() else p.casefold() for p in re.split(r"(\d+)", name or "")]
