// Run: node --test tests/
import { test } from "node:test";
import assert from "node:assert/strict";
import { compute, combine, sortSets, historyText, safeName, parseHistoryText } from "../rbstats/static/stats.js";
import { b85decode } from "../rbstats/static/reader.js";

const T = (title, artist, extra = {}) => ({ title, artist, genre: "", bpm: null, key: "", length: null, ...extra });

test("stats", () => {
  const hs = [
    { name: "s1", date: "2026-11-28", tracks: [T("Song", "Artist", { genre: "DnB", bpm: 174, key: "Am", length: 120 }), T("Other", "X")] },
    { name: "s2", date: "2026-12-02", tracks: [T("song", "artist")] },
    { name: "empty", date: "", tracks: [] },
  ];
  const r = compute(hs);
  assert.equal(r.summary.sets, 2);
  assert.equal(r.summary.plays, 3);
  assert.equal(r.summary.unique_tracks, 2); // case-insensitive match
  assert.equal(r.top_tracks[0].count, 2);
  assert.equal(r.top_tracks[0].last_played, "2026-12-02");
  assert.deepEqual(r.bpm, [{ name: "170-174", count: 1 }]);
});

test("natural sort and merge", () => {
  const sets = [{ name: "H (10)", date: "2026-01-01", tracks: [] }, { name: "H (9)", date: "2026-01-01", tracks: [] }, { name: "H", date: "2026-01-01", tracks: [] }];
  assert.deepEqual(sortSets(sets).map(h => h.name), ["H", "H (9)", "H (10)"]);
  const set = { name: "A", date: "2026-01-01", tracks: [T("t", "a")] };
  assert.equal(combine([{ label: "Mac", histories: [set] }, { label: "USB", histories: [set] }]).length, 1);
});

test("txt and names", () => {
  assert.equal(historyText({ name: "S", tracks: [T("T", "A"), T("U", "")] }), "S\n\n001. A - T\n002. U\n");
  assert.match(historyText({ name: "S", tracks: [] }), /\(no tracks\)/);
  assert.equal(safeName('a/b:c'), "a_b_c");
});

test("txt reads back", () => {
  const h = parseHistoryText("\uFEFFHISTORY 2026-02-03\r\n\r\n001. A - T - Extended Mix\r\n002. U\r\n", "file");
  assert.equal(h.date, "2026-02-03");
  assert.deepEqual(h.tracks.map(t => [t.artist, t.title]), [["A", "T - Extended Mix"], ["", "U"]]);
  assert.equal(parseHistoryText(historyText({ name: "S", tracks: [] })).tracks.length, 0);
  assert.equal(parseHistoryText("", "fallback").name, "fallback");
});

test("base85 matches Python's b85decode", () => {
  // python3 -c "import base64;print(base64.b85encode(b'hello world!'))" -> Xk~0{Zy<MXa%^NF
  assert.equal(new TextDecoder().decode(b85decode("Xk~0{Zy<MXa%^NF")), "hello world!");
  assert.equal(new TextDecoder().decode(b85decode("XlV")), "hi"); // partial last chunk
});
