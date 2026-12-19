"""Offline Piper demo and TTS Markdown inspection."""
import argparse
import wave
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Piper Thorsten audiobook converter")
    parser.add_argument("--model", type=Path, default=Path("de_DE-thorsten-high.onnx"))
    parser.add_argument("--cuda", action="store_true")
    parser.add_argument("--inspect", type=Path, metavar="FILE")
    args = parser.parse_args()
    if args.inspect:
        from markdown_reader import read_markdown
        try:
            book = read_markdown(args.inspect)
        except (ValueError, OSError) as exc:
            parser.error(str(exc))
        for key in ("title", "author", "language"):
            print(f"{key}: {book.metadata[key]}")
        for i, chapter in enumerate(book.chapters, 1):
            print(f"{i:03d} {'#' * chapter.level} {chapter.title} | {len(chapter.text.split())} words")
        print(f"Chapters: {len(book.chapters)}")
        print(f"Words: {sum(len(c.text.split()) for c in book.chapters)}")
        return
    if args.cuda:
        import onnxruntime as ort
        ort.preload_dlls()
    from piper import PiperVoice
    voice = PiperVoice.load(str(args.model), use_cuda=args.cuda)
    if args.cuda and "CUDAExecutionProvider" not in voice.session.get_providers():
        raise RuntimeError("CUDA provider not active")
    with wave.open("hallo_welt.wav", "wb") as wav:
        voice.synthesize_wav("Hallo Welt!", wav)
    print("hallo_welt.wav")

if __name__ == "__main__":
    main()
