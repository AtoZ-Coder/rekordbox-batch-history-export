"""Turn a list of histories into play statistics."""

from __future__ import annotations

from collections import Counter

from .sources import History


def _track_key(artist: str, title: str) -> str:
    return f"{artist.strip().casefold()}\x00{title.strip().casefold()}"


def compute(histories: list[History], top: int | None = 25) -> dict:
    plays = Counter()
    display: dict[str, dict] = {}
    last_played: dict[str, str] = {}
    artists = Counter()
    genres = Counter()
    keys = Counter()
    bpm_buckets = Counter()
    per_month = Counter()
    seconds = 0
    total = 0

    sets = [h for h in histories if h.tracks]
    for h in sets:
        month = h.date[:7] if h.date else "unknown"
        per_month[month] += len(h.tracks)
        for t in h.tracks:
            total += 1
            k = _track_key(t.artist, t.title)
            plays[k] += 1
            display.setdefault(k, {"title": t.title, "artist": t.artist, "genre": t.genre, "bpm": t.bpm})
            if h.date and h.date > last_played.get(k, ""):
                last_played[k] = h.date
            if t.artist:
                artists[t.artist] += 1
            if t.genre:
                genres[t.genre] += 1
            if t.key:
                keys[t.key] += 1
            if t.bpm:
                lo = int(t.bpm // 5 * 5)
                bpm_buckets[f"{lo}-{lo + 4}"] += 1
            seconds += t.length or 0

    def ranked(counter: Counter, n: int | None = 25):
        return [{"name": k, "count": v} for k, v in counter.most_common(n)]

    top_tracks = [
        {**display[k], "count": v, "last_played": last_played.get(k, "")}
        for k, v in plays.most_common(top)
    ]
    dates = sorted(h.date for h in sets if h.date)
    return {
        "summary": {
            "sets": len(sets),
            "plays": total,
            "unique_tracks": len(plays),
            "unique_artists": len(artists),
            "hours": round(seconds / 3600, 1),
            "avg_tracks_per_set": round(total / len(sets), 1) if sets else 0,
            "first_set": dates[0] if dates else "",
            "last_set": dates[-1] if dates else "",
            "repeat_rate": round(100 * (1 - len(plays) / total), 1) if total else 0,
        },
        "top_tracks": top_tracks,
        "top_artists": ranked(artists),
        "top_genres": ranked(genres, 12),
        "keys": ranked(keys, 24),
        "bpm": sorted(
            ({"name": k, "count": v} for k, v in bpm_buckets.items()),
            key=lambda d: int(d["name"].split("-")[0]),
        ),
        "per_month": [{"name": k, "count": per_month[k]} for k in sorted(per_month)],
    }
