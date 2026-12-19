"""Shared Piper voice and synthesis settings."""
from pathlib import Path

DEFAULT_MODEL = Path("de_DE-thorsten_emotional-medium.onnx")


def synthesis_config(model=DEFAULT_MODEL):
    from piper_tts import SynthesisConfig

    emotional = Path(model).name == DEFAULT_MODEL.name
    return SynthesisConfig(
        speaker_id=4 if emotional else None,
        volume=1.0,
        length_scale=1.111111,
        noise_scale=0.5 if emotional else None,
        noise_w_scale=0.333 if emotional else None,
        normalize_audio=True,
        sentence_silence=0.3,
    )
