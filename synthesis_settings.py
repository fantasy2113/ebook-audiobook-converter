"""Shared Piper voice and synthesis settings."""
from pathlib import Path

VOICE_MODEL = Path("de_DE-thorsten_emotional-medium.onnx")


def synthesis_config():
    from piper_tts import SynthesisConfig

    return SynthesisConfig(
        speaker_id=4,
        volume=1.0,
        length_scale=1.111111,
        noise_scale=0.5,
        noise_w_scale=0.333,
        normalize_audio=True,
        sentence_silence=0.3,
    )
