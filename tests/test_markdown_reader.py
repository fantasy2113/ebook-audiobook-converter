import tempfile
import unittest
from pathlib import Path
from markdown_reader import read_markdown

HEADER = "---\ntitle: Test\nauthor: Testautor\nlanguage: de-DE\n---\n"

class ReaderTests(unittest.TestCase):
    def read(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.md"
            path.write_text(text, encoding="utf-8")
            return read_markdown(path)

    def test_order_and_text(self):
        book = self.read(HEADER + "# Anfang\nGrüße.\n\nZweiter Absatz.\n## Teil\nText.\n# Ende\nSchluss.")
        self.assertEqual([c.level for c in book.chapters], [1, 2, 1])
        self.assertEqual([c.title for c in book.chapters], ["Anfang", "Teil", "Ende"])
        self.assertEqual(book.chapters[0].text, "Grüße.\n\nZweiter Absatz.")
        self.assertEqual(book.metadata["language"], "de-DE")

    def test_empty_parent(self):
        book = self.read(HEADER + "# Anfang\n## Teil\nText.")
        self.assertEqual(book.chapters[0].text, "")

    def test_invalid(self):
        for value in ("# Text", HEADER + "Lost text\n# A\nText", HEADER + "# A\n### B\nText", HEADER + "# A"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.read(value)

if __name__ == "__main__":
    unittest.main()
