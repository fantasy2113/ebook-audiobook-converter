"""Minimal offline Piper speech synthesis demo."""
import argparse
import wave
from pathlib import Path
from piper import PiperVoice

def main():
    parser = argparse.ArgumentParser(description="Hallo Welt mit Piper Thorsten")
    parser.add_argument("--model", type=Path, default=Path("de_DE-thorsten-high.onnx"))
    parser.add_argument("--cuda", action="store_true")
    args = parser.parse_args()
    voice = PiperVoice.load(str(args.model), use_cuda=args.cuda)
    with wave.open("hallo_welt.wav", "wb") as wav:
        voice.synthesize_wav("Hallo Welt!", wav)
    print("hallo_welt.wav")

if __name__ == "__main__":
    main()
