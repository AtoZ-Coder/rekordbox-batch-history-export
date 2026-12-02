"""Run: python -m unittest  (no Rekordbox or USB needed)"""
import tempfile
import unittest
from pathlib import Path

from rbstats import export, stats
from rbstats.sources import History, Track, natural_key


class Basic(unittest.TestCase):
    def test_stats(self):
        a, b = Track("Song", "Artist", "DnB", 174.0, "Am", 120), Track("Other", "X")
        hs = [History("s1", "2026-11-28", [a, b]), History("s2", "2026-12-02", [Track("song", "artist")]), History("empty", "", [])]
        r = stats.compute(hs)
        self.assertEqual(r["summary"]["sets"], 2)
        self.assertEqual(r["summary"]["plays"], 3)
        self.assertEqual(r["summary"]["unique_tracks"], 2)  # case-insensitive match
        self.assertEqual(r["top_tracks"][0]["count"], 2)
        self.assertEqual(r["top_tracks"][0]["last_played"], "2026-12-02")
        self.assertEqual(r["bpm"], [{"name": "170-174", "count": 1}])

    def test_natural_sort(self):
        names = ["H (10)", "H (9)", "H"]
        self.assertEqual(sorted(names, key=natural_key), ["H", "H (9)", "H (10)"])

    def test_export_dedupes_names(self):
        with tempfile.TemporaryDirectory() as d:
            paths = export.export_txt([History("a/b", "", []), History("a/b", "", [Track("T", "")])], Path(d))
            self.assertEqual([p.name for p in paths], ["a_b.txt", "a_b (2).txt"])
            self.assertIn("(no tracks)", paths[0].read_text())
            self.assertIn("001. T", paths[1].read_text())


if __name__ == "__main__":
    unittest.main()
