import tempfile
import unittest
from pathlib import Path
from chapter_synthesis import synthesize_book
from synthesis_settings import DEFAULT_MODEL, synthesis_config

class FakeVoice:
    class session:
        @staticmethod
        def get_providers():
            return ["CPUExecutionProvider"]

    def synthesize_wav(self, text, wav, syn_config):
        self.config = syn_config
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(22050)
        wav.writeframes(b"\x00\x00" * 100)

class SynthesisTests(unittest.TestCase):
    def test_speaker_selection(self):
        self.assertEqual(synthesis_config().speaker_id, 4)
        self.assertEqual(synthesis_config(Path("models") / DEFAULT_MODEL).speaker_id, 4)
        high = synthesis_config(Path("de_DE-thorsten-high.onnx"))
        self.assertIsNone(high.speaker_id)
        self.assertIsNone(high.noise_scale)
        self.assertIsNone(high.noise_w_scale)
        self.assertEqual(synthesis_config().noise_scale, 0.5)
        self.assertEqual(synthesis_config().noise_w_scale, 0.333)

    def test_timeline(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "test.md"
            source.write_text("---\ntitle: Test\nauthor: Test\nlanguage: de-DE\n---\n# A\nText.\n## B\nMore.", encoding="utf-8")
            output = root / "out"
            voice = FakeVoice()
            result = synthesize_book(source, output, DEFAULT_MODEL, cuda=False, voice=voice)
            self.assertEqual(vars(voice.config), dict(speaker_id=4, volume=1.0, length_scale=1.111111, noise_scale=0.5, noise_w_scale=0.333, normalize_audio=True, sentence_silence=0.3))
            self.assertEqual(result["synthesis_config"], vars(voice.config))
            self.assertEqual(result["model"], DEFAULT_MODEL.name)
            self.assertEqual(result["total_samples"], 200)
            self.assertEqual(result["chapters"][1]["start_sample"], 100)
            self.assertTrue((output / "chapters.json").is_file())
            with self.assertRaises(ValueError):
                synthesize_book(source, output, Path("unused"), cuda=False, voice=FakeVoice())
