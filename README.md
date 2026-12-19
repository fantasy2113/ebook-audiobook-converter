# ebook-audiobook-converter

Offline Markdown-to-audiobook converter (planned). Current milestone: Piper Thorsten Hello World.

## Demo (Windows PowerShell, Python 3.13.15)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m piper.download_voices de_DE-thorsten-high
.\.venv\Scripts\python.exe main.py
```

Open `hallo_welt.wav`. After setup, synthesis is offline.
Optional CUDA: install a compatible onnxruntime-gpu and its CUDA/cuDNN prerequisites, then run main.py --cuda. CPU and CUDA Hello World were tested on the reference Windows machine.

Voice: https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten/high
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

CUDA is the default for chapter synthesis; use --cpu for CPU. Optional --output selects a new output directory. Chapter headings are spoken once. WAV files and chapters.json are written to workspace/<input stem> by default. Existing output directories are rejected; resume is not implemented yet. M4B assembly is not implemented yet.
