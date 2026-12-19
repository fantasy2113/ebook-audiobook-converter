"""Serial chapter synthesis with sample-accurate timeline."""
import json
import time
import wave
from pathlib import Path
from markdown_reader import read_markdown
from synthesis_settings import synthesis_config

def synthesize_book(source, destination, model, cuda=True, voice=None):
    book = read_markdown(source)
    if destination.exists():
        raise ValueError(f"Output directory already exists: {destination}")
    if voice is None:
        if cuda:
            import onnxruntime as ort
            ort.preload_dlls()
        from piper_tts import PiperVoice
        voice = PiperVoice.load(str(model), use_cuda=cuda)
    providers = voice.session.get_providers()
    if cuda and "CUDAExecutionProvider" not in providers:
        raise RuntimeError("CUDA provider not active")
    print("Providers:", providers, flush=True)
    destination.mkdir(parents=True)
    config = synthesis_config(model)
    entries = []
    offset = 0
    sample_rate = None
    started = time.perf_counter()
    for i, chapter in enumerate(book.chapters, 1):
        print(f"{i}/{len(book.chapters)} {chapter.title}", flush=True)
        filename = f"{i:04d}.wav"
        target = destination / filename
        temporary = target.with_suffix(".wav.part")
        # Speak the heading once, including headings of empty parent sections.
        text = chapter.title + "\n\n" + chapter.text
        begin = time.perf_counter()
        with wave.open(str(temporary), "wb") as wav:
            voice.synthesize_wav(text, wav, syn_config=config)
        with wave.open(str(temporary), "rb") as wav:
            frames = wav.getnframes()
            rate = wav.getframerate()
            if frames <= 0 or wav.getnchannels() != 1 or wav.getsampwidth() != 2:
                raise ValueError("Expected nonempty mono PCM16 audio")
            if sample_rate is not None and rate != sample_rate:
                raise ValueError("Inconsistent sample rate")
            sample_rate = rate
        temporary.replace(target)
        elapsed = time.perf_counter() - begin
        entries.append(dict(index=i, level=chapter.level, title=chapter.title,
                            file=filename, start_sample=offset,
                            end_sample=offset + frames, samples=frames))
        offset += frames
        print(f"  Audio: {frames/rate:.2f} s | Time: {elapsed:.2f} s | Speed: {frames/rate/elapsed:.2f}x", flush=True)
    elapsed = time.perf_counter() - started
    manifest = dict(metadata=book.metadata, sample_rate=sample_rate,
                    total_samples=offset, chapters=entries, providers=providers,
                    model=Path(model).name, synthesis_config=vars(config))
    temporary = destination / "chapters.json.part"
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(destination / "chapters.json")
    print(f"Total: {offset/sample_rate:.2f} s audio | {elapsed:.2f} s | {offset/sample_rate/elapsed:.2f}x")
    return manifest
