"""Run: python -m unittest  (no Rekordbox or USB needed)"""
import tempfile
import unittest
from pathlib import Path

from rbstats import export
from rbstats.sources import History, Track, natural_key


class Basic(unittest.TestCase):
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
