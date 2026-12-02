#!/usr/bin/env python3
"""Export every Rekordbox History to one TXT file each. Read-only. Requires: pip install pyrekordbox"""

from pathlib import Path
import re

from pyrekordbox import MasterDatabase

OUT = Path.home() / "Desktop" / "Rekordbox_Histories"
OUT.mkdir(parents=True, exist_ok=True)

used = set()
count = 0
# Sorted so duplicate names get the same "(2)" suffix every run, and a re-run overwrites.
for h in sorted(MasterDatabase().get_history(), key=lambda h: (h.Name or "", str(h.ID))):
    if h.Attribute == 1:  # folder, not a history
        continue
    base = re.sub(r'[\\/:*?"<>|]+', "_", h.Name or "History").strip(" .") or "History"
    name, n = base, 2
    while name.casefold() in used:
        name, n = f"{base} ({n})", n + 1
    used.add(name.casefold())

    songs = sorted(h.Songs, key=lambda s: (s.TrackNo is None, s.TrackNo or 0, str(s.ID)))
    lines = [h.Name or "History", ""]
    for i, s in enumerate(songs, 1):
        c = s.Content
        title = c and (c.Title or c.FileNameL) or "Unknown title"
        artist = c and c.Artist and c.Artist.Name
        lines.append(f"{i:03d}. {artist} - {title}" if artist else f"{i:03d}. {title}")
    if not songs:
        lines.append("(no tracks)")

    (OUT / f"{name}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    count += 1
    print(f"{name}.txt ({len(songs)} tracks)")

print(f"\nExported {count} histories to {OUT}")
