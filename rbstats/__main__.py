"""Command line entry point.

    python -m rbstats            # start the app in your browser
    python -m rbstats list       # show detected libraries
    python -m rbstats export     # write .txt files for every library to ~/Desktop/Rekordbox_Histories/
"""

from __future__ import annotations

import argparse
from pathlib import Path

from . import export
from .server import serve
from .sources import find_sources, load_histories


def main() -> None:
    ap = argparse.ArgumentParser(prog="rbstats", description="Rekordbox history export + stats")
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("serve", help="start the web app (default)")
    s.add_argument("--port", type=int, default=8765)
    s.add_argument("--no-browser", action="store_true")
    sub.add_parser("list", help="list detected libraries")
    e = sub.add_parser("export", help="export histories to .txt")
    e.add_argument("--out", type=Path, default=export.DEFAULT_OUT)
    args = ap.parse_args()

    if args.cmd == "list":
        srcs = find_sources()
        for s in srcs:
            print(f"[{s.kind}] {s.label}\n        {s.path}")
        if not srcs:
            print("No Rekordbox libraries found.")
    elif args.cmd == "export":
        for src in find_sources():
            folder = args.out / export._safe(src.label)
            written = export.export_txt(load_histories(src), folder)
            print(f"{src.label}: {len(written)} histories -> {folder}")
    else:
        serve(getattr(args, "port", 8765), not getattr(args, "no_browser", False))


if __name__ == "__main__":
    main()
