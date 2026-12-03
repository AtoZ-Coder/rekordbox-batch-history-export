// Statistics, set ordering, merging and .txt formatting. Shared by the Mac app and the GitHub Pages version.

const trackKey = t => `${t.artist.trim().toLowerCase()}\0${t.title.trim().toLowerCase()}`;
const naturalKey = s => (s || "").split(/(\d+)/).map((p, i) => (i % 2 ? p.padStart(12, "0") : p.toLowerCase())).join("");

/** Oldest first; "HISTORY (10)" after "HISTORY (9)". */
export const sortSets = hs =>
  [...hs].sort((a, b) => (a.date || "9999").localeCompare(b.date || "9999") || naturalKey(a.name).localeCompare(naturalKey(b.name)));

/** Merge libraries: a set on both the computer and a USB (same date, same tracks) counts once. */
export function combine(libraries) {
  const seen = new Set(), out = [];
  for (const lib of libraries) for (const h of lib.histories) {
    const sig = h.date + "\n" + h.tracks.map(trackKey).join("\n");
    if (h.tracks.length && seen.has(sig)) continue;
    seen.add(sig);
    out.push({ ...h, name: `${h.name} · ${lib.label}` });
  }
  return sortSets(out);
}

export function historyText(h) {
  const lines = [h.name, ""];
  h.tracks.forEach((t, i) => lines.push(`${String(i + 1).padStart(3, "0")}. ${t.artist ? t.artist + " - " : ""}${t.title}`));
  if (!h.tracks.length) lines.push("(no tracks)");
  return lines.join("\n") + "\n";
}

const DATE_RE = /(\d{4})[-./](\d{2})[-./](\d{2})/;
/** "HISTORY 2024-05-01" -> "2024-05-01"; otherwise the fallback's date part. */
export const dateOf = (name, fallback) => {
  const m = DATE_RE.exec(name || "");
  return m ? `${m[1]}-${m[2]}-${m[3]}` : (fallback || "").slice(0, 10);
};

/** Reverse of historyText. A .txt only has artist and title, so BPM, key, genre and length stay empty. */
export function parseHistoryText(text, fallbackName) {
  const lines = text.replace(/^\uFEFF/, "").split(/\r?\n/);
  const name = lines[0].trim() || fallbackName || "History";
  const tracks = [];
  for (const line of lines.slice(1)) {
    const m = /^\s*\d+\.\s+(.*\S)/.exec(line);
    if (!m) continue;
    // shortcut: splits on the first " - ", so an artist name containing " - " ends up partly in the title
    const i = m[1].indexOf(" - ");
    tracks.push({ title: i < 0 ? m[1] : m[1].slice(i + 3), artist: i < 0 ? "" : m[1].slice(0, i),
                  genre: "", bpm: null, key: "", length: null });
  }
  return { name, date: dateOf(name), tracks };
}

export const safeName = n => (n || "").replace(/[\\/:*?"<>|]+/g, "_").replace(/^[ .]+|[ .]+$/g, "") || "History";

export function compute(histories) {
  const plays = new Map(), count = (m, k) => k && m.set(k, (m.get(k) || 0) + 1);
  const artists = new Map(), genres = new Map(), keys = new Map(), bpm = new Map(), months = new Map();
  let seconds = 0, total = 0;
  const sets = histories.filter(h => h.tracks.length);
  for (const h of sets) {
    for (const t of h.tracks) {
      total++;
      const k = trackKey(t);
      const p = plays.get(k) || { title: t.title, artist: t.artist, genre: t.genre, bpm: t.bpm, count: 0, last_played: "" };
      p.count++;
      if (h.date > p.last_played) p.last_played = h.date;
      plays.set(k, p);
      count(artists, t.artist); count(genres, t.genre); count(keys, t.key);
      count(months, h.date ? h.date.slice(0, 7) : "unknown");
      if (t.bpm) { const lo = Math.floor(t.bpm / 5) * 5; count(bpm, `${lo}-${lo + 4}`); }
      seconds += t.length || 0;
    }
  }
  const ranked = m => [...m].map(([name, count]) => ({ name, count })).sort((a, b) => b.count - a.count);
  const dates = sets.map(h => h.date).filter(Boolean).sort();
  return {
    summary: {
      sets: sets.length, plays: total, unique_tracks: plays.size, unique_artists: artists.size,
      hours: Math.round(seconds / 360) / 10,
      avg_tracks_per_set: sets.length ? Math.round(10 * total / sets.length) / 10 : 0,
      first_set: dates[0] || "", last_set: dates.at(-1) || "",
      repeat_rate: total ? Math.round(1000 * (1 - plays.size / total)) / 10 : 0,
    },
    top_tracks: [...plays.values()].sort((a, b) => b.count - a.count || a.title.localeCompare(b.title)),
    top_artists: ranked(artists).slice(0, 25),
    top_genres: ranked(genres).slice(0, 12),
    keys: ranked(keys).slice(0, 12),
    bpm: ranked(bpm).sort((a, b) => parseInt(a.name) - parseInt(b.name)),
    per_month: ranked(months).sort((a, b) => a.name.localeCompare(b.name)),
  };
}
