// Reads Rekordbox databases entirely in the browser (GitHub Pages mode). Nothing is uploaded:
// the file's bytes go into an in-memory SQLCipher (WebAssembly) and are queried there.

const SQLCIPHER = "https://cdn.jsdelivr.net/npm/@7mind.io/sqlcipher-wasm@1.4.0/lib/sqlite-api.mjs";

// The same obfuscated keys pyrekordbox ships (base85 + XOR + zlib), so the plain key isn't in the source.
const BLOBS = {
  master: "PN_Pq^*N>(JYe*u^8;Yg76HuZ<mR13S?=>)b9;DpoTXV(6ItkU`}8*m6tx_I{Solh_N#dfe{v=",
  usb: "PN_1dH8$oLJY)16j_RvM6qphWw`476>;C1cWmI#se(PG`j}~xAjlufj?`#0i{;=glh(SkW)y0>n?YEiD`l%t(",
};
const B85 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&()*+-;<=>?@^_`{|}~";
const XOR = new TextEncoder().encode("657f48f84c437cc1");

export function b85decode(s) {
  const out = [];
  for (let i = 0; i < s.length; i += 5) {
    let v = 0;
    for (const ch of s.slice(i, i + 5).padEnd(5, "~")) v = v * 85 + B85.indexOf(ch);
    const bytes = [Math.floor(v / 16777216) & 255, (v >>> 16) & 255, (v >>> 8) & 255, v & 255];
    out.push(...bytes.slice(0, Math.min(4, s.length - i - 1)));
  }
  return new Uint8Array(out);
}

async function deobfuscate(blob) {
  const data = b85decode(blob).map((b, i) => b ^ XOR[i % XOR.length]);
  const stream = new Blob([data]).stream().pipeThrough(new DecompressionStream("deflate"));
  return await new Response(stream).text();
}

let sqlitePromise;
const sqlite = () => (sqlitePromise ??= import(SQLCIPHER).then(m => m.init()));

const DATE_RE = /(\d{4})[-./](\d{2})[-./](\d{2})/;
const dateOf = (name, fallback) => {
  const m = DATE_RE.exec(name || "");
  return m ? `${m[1]}-${m[2]}-${m[3]}` : (fallback || "").slice(0, 10);
};
const num = v => (v === null || v === "" ? null : Number(v));

const MASTER_SQL = `
  SELECT h.ID hid, h.Name name, h.DateCreated created, c.Title title, c.FileNameL file,
         a.Name artist, g.Name genre, k.ScaleName key, c.BPM bpm, c.Length secs, s.ID sid
  FROM djmdHistory h
  LEFT JOIN djmdSongHistory s ON s.HistoryID = h.ID
  LEFT JOIN djmdContent c ON c.ID = s.ContentID
  LEFT JOIN djmdArtist a ON a.ID = c.ArtistID
  LEFT JOIN djmdGenre g ON g.ID = c.GenreID
  LEFT JOIN djmdKey k ON k.ID = c.KeyID
  WHERE h.Attribute != 1
  ORDER BY h.ID, s.TrackNo IS NULL, s.TrackNo, s.ID`;

const USB_SQL = `
  SELECT h.history_id hid, h.name name, NULL created, c.title title, c.fileName file,
         a.name artist, g.name genre, k.name key, c.bpmx100 bpm, c.length / 1000 secs, hc.content_id sid
  FROM history h
  LEFT JOIN history_content hc ON hc.history_id = h.history_id
  LEFT JOIN content c ON c.content_id = hc.content_id
  LEFT JOIN artist a ON a.artist_id = c.artist_id_artist
  LEFT JOIN genre g ON g.genre_id = c.genre_id
  LEFT JOIN "key" k ON k.key_id = c.key_id
  WHERE NOT EXISTS (SELECT 1 FROM history ch WHERE ch.history_id_parent = h.history_id)
    AND NOT (h.attribute = '1' AND hc.content_id IS NULL)
  ORDER BY h.history_id, hc.sequenceNo IS NULL, hc.sequenceNo`;

/** File (from an <input type=file>) -> {kind, histories:[{name, date, tracks:[...]}]} */
export async function readLibrary(file) {
  const kind = /exportLibrary/i.test(file.name) ? "usb" : "master";
  const api = await sqlite();
  const path = `/lib-${Date.now()}.db`;
  api.module.FS.writeFile(path, new Uint8Array(await file.arrayBuffer()));
  let db;
  try {
    db = api.open(path, await deobfuscate(BLOBS[kind]));
    let rows;
    try {
      rows = db.query(kind === "usb" ? USB_SQL : MASTER_SQL);
    } catch {
      throw new Error(`"${file.name}" isn't a Rekordbox ${kind === "usb" ? "USB (exportLibrary.db)" : "master.db"} database, or it's from an unsupported version.`);
    }
    const byId = new Map();
    for (const r of rows) {
      let h = byId.get(r.hid);
      if (!h) byId.set(r.hid, (h = { name: r.name || "History", date: dateOf(r.name, r.created), tracks: [] }));
      if (r.sid === null) continue;
      h.tracks.push({
        title: r.title || r.file || "Unknown title",
        artist: r.artist || "",
        genre: r.genre || "",
        bpm: r.bpm ? num(r.bpm) / 100 : null,
        key: r.key || "",
        length: num(r.secs) ? Math.round(num(r.secs)) : null,
      });
    }
    return { kind, histories: [...byId.values()] };
  } finally {
    db?.close();
    api.module.FS.unlink(path);
  }
}
