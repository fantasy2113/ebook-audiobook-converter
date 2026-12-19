"""Offline Piper demo and TTS Markdown inspection."""
import argparse
import wave
from pathlib import Path
from synthesis_settings import DEFAULT_MODEL, synthesis_config

def main():
    parser = argparse.ArgumentParser(description="Piper Thorsten audiobook converter")
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL)
    parser.add_argument("--cuda", action="store_true")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--inspect", type=Path, metavar="FILE")
    mode.add_argument("--synthesize", type=Path, metavar="FILE")
    mode.add_argument("--m4b", type=Path, metavar="WORKSPACE")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cover", type=Path)
    parser.add_argument("--cpu", action="store_true")
    args = parser.parse_args()
    if args.cpu and args.cuda:
        parser.error("--cpu and --cuda are mutually exclusive")
    if args.m4b:
        from m4b_writer import write_m4b
        output = args.output or Path("output") / (args.m4b.name.removesuffix(".tts") + ".m4b")
        write_m4b(args.m4b, output, args.cover)
        return
    if args.synthesize:
        from chapter_synthesis import synthesize_book
        destination = args.output or Path("workspace") / args.synthesize.stem
        synthesize_book(args.synthesize, destination, args.model, cuda=not args.cpu)
        return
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
    from piper_tts import PiperVoice
    voice = PiperVoice.load(str(args.model), use_cuda=args.cuda)
    if args.cuda and "CUDAExecutionProvider" not in voice.session.get_providers():
        raise RuntimeError("CUDA provider not active")
    with wave.open("hallo_welt.wav", "wb") as wav:
        voice.synthesize_wav("Hallo Welt! Das ist ein Test.", wav, syn_config=synthesis_config(args.model))
    print("hallo_welt.wav")

if __name__ == "__main__":
    main()
