import tempfile
import unittest
from pathlib import Path
from chapter_synthesis import synthesize_book

class FakeVoice:
    class session:
        @staticmethod
        def get_providers():
            return ["CPUExecutionProvider"]

    def synthesize_wav(self, text, wav):
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(22050)
        wav.writeframes(b"\x00\x00" * 100)

class SynthesisTests(unittest.TestCase):
    def test_timeline(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "test.md"
            source.write_text("---\ntitle: Test\nauthor: Test\nlanguage: de-DE\n---\n# A\nText.\n## B\nMore.", encoding="utf-8")
            output = root / "out"
            result = synthesize_book(source, output, Path("unused"), cuda=False, voice=FakeVoice())
            self.assertEqual(result["total_samples"], 200)
            self.assertEqual(result["chapters"][1]["start_sample"], 100)
            self.assertTrue((output / "chapters.json").is_file())
            with self.assertRaises(ValueError):
                synthesize_book(source, output, Path("unused"), cuda=False, voice=FakeVoice())
