import json
import shutil
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path
from m4b_writer import write_m4b

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
class M4BTests(unittest.TestCase):
    def test_two_chapters(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            chapters = []
            for i, title in enumerate(["Grüße #1", "Ende; ="], 1):
                name = f"{i:04d}.wav"
                with wave.open(str(root / name), "wb") as wav:
                    wav.setparams((1, 2, 22050, 0, "NONE", "not compressed"))
                    wav.writeframes(b"\x00\x00" * 22050)
                chapters.append(dict(index=i, title=title, file=name, samples=22050,
                                     start_sample=(i-1)*22050, end_sample=i*22050))
            (root / "chapters.json").write_text(json.dumps(dict(metadata=dict(title="Test", author="Autor", language="de-DE"), sample_rate=22050, total_samples=44100, chapters=chapters)), encoding="utf-8")
            output = root / "test.m4b"
            write_m4b(root, output)
            self.assertTrue(output.is_file())
            probe = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream_tags=language", "-of", "json", str(output)], encoding="utf-8"))
            self.assertEqual(probe["streams"][0]["tags"]["language"], "deu")
            with self.assertRaises(FileExistsError):
                write_m4b(root, output)
