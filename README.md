# ebook-audiobook-converter

Offline Markdown-to-audiobook converter (planned). Current milestone: Piper Thorsten Hello World.

## Demo (Windows PowerShell, Python 3.11)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m piper.download_voices de_DE-thorsten-high
.\.venv\Scripts\python.exe main.py
```

Open `hallo_welt.wav`. After setup, synthesis is offline.
Optional CUDA: install a compatible onnxruntime-gpu and its CUDA/cuDNN prerequisites, then run main.py --cuda. GPU setup is not yet validated.

Voice: https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten/high
Engine: https://github.com/OHF-Voice/piper1-gpl

Do not commit downloaded models, generated audio or copyrighted books.
See [DEVELOPMENT.md](DEVELOPMENT.md).
