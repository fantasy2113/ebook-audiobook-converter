"""Shared Piper synthesis settings."""
from piper_tts import SynthesisConfig


def synthesis_config():
    return SynthesisConfig(
        volume=1.0,
        length_scale=1.111111,
        noise_scale=None,
        noise_w_scale=None,
        normalize_audio=True,
        sentence_silence=0.3,
    )
