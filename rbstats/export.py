"""Write each history to its own .txt file (the original export feature)."""

from __future__ import annotations

import re
from pathlib import Path

from .sources import History

DEFAULT_OUT = Path.home() / "Desktop" / "Rekordbox_Histories"


def _safe(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|]+', "_", name).strip(" .") or "History"


def history_text(h: History) -> str:
    lines = [h.name, ""]
    for i, t in enumerate(h.tracks, 1):
        lines.append(f"{i:03d}. {t.artist} - {t.title}" if t.artist else f"{i:03d}. {t.title}")
    if not h.tracks:
        lines.append("(no tracks)")
    return "\n".join(lines) + "\n"


def export_txt(histories: list[History], out_dir: Path) -> list[Path]:
    """Write one .txt per history into out_dir. Re-runs overwrite the same files."""
    out_dir.mkdir(parents=True, exist_ok=True)
    used: set[str] = set()
    written = []
    for h in histories:
        base = _safe(h.name)
        name, n = base, 2
        while name.casefold() in used:
            name, n = f"{base} ({n})", n + 1
        used.add(name.casefold())
        path = out_dir / f"{name}.txt"
        path.write_text(history_text(h), encoding="utf-8")
        written.append(path)
    return written
