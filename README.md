# ebook-audiobook-converter

Offline German Markdown-to-M4B audiobook converter using Piper Thorsten. Prototype: chapter synthesis and M4B assembly tested on Windows; full acceptance pending.

## Demo (Windows PowerShell, Python 3.13.15)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m piper_tts.download_voices de_DE-thorsten_emotional-medium
.\.venv\Scripts\python.exe main.py
```

Open `hallo_welt.wav`. After setup, synthesis is offline.
Optional CUDA: install a compatible onnxruntime-gpu and its CUDA/cuDNN prerequisites, then run main.py --cuda. CUDA Hello World was retested with Piper 1.9.2 and Thorsten High; the new default voice still needs a listening test.

Default voice: [Thorsten Emotional Medium](https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten_emotional/medium), neutral (`speaker_id=4`). Other models keep their own default speaker; use `--model de_DE-thorsten-high.onnx` to compare with the previous voice. Emotional explicitly uses `noise_scale=0.5` and `noise_w_scale=0.333`; other models retain their own noise defaults.
Engine: https://github.com/OHF-Voice/piper1-gpl

Do not commit downloaded models, generated audio or copyrighted books.
See [DEVELOPMENT.md](DEVELOPMENT.md).

## Inspect prepared Markdown

```powershell
.\.venv\Scripts\python.exe main.py --inspect Knabe_Vorwort.tts.md
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Restricted format: UTF-8, YAML frontmatter with title, author, language and optional cover; ATX headings starting at level 1, no skipped levels, plain prose only. Empty parent sections are retained. No synthesis during inspection. Keep private books outside version control.

## Chapter synthesis

```powershell
.\.venv\Scripts\python.exe main.py --synthesize Knabe_Vorwort.tts.md
```

CUDA is the default for chapter synthesis; use --cpu for CPU. Optional --output selects a new output directory. Chapter headings are spoken once. WAV files and chapters.json (including model filename and synthesis settings) are written to workspace/<input stem> by default. Existing output directories are rejected; resume is not implemented yet.

## M4B assembly

Install FFmpeg and FFprobe on PATH. No additional Python dependencies.

```powershell
.\.venv\Scripts\python.exe main.py --m4b workspace/Knabe_Vorwort.tts
```

Default output: output/Knabe_Vorwort.m4b. Optional --output FILE.m4b and --cover ORIGINAL.jpg (JPEG or PNG). AAC-LC mono 64 kbit/s, native sample rate. All chapter titles and sample-derived timestamps are embedded and checked using FFprobe before publication. MP4 chapter timestamps may be rounded to milliseconds. Existing output is rejected. Temporary raw PCM requires disk space approximately equal to the combined WAV data. German audio stream language is set to deu. Full independent Verify, cover and Voice metadata acceptance remain pending; chapter navigation was accepted with Piper 1.3.0.
