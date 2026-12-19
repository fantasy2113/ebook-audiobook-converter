# Development log

## Current continuation checkpoint

- Repository: fantasy2113/ebook-audiobook-converter, dev. Initial baseline e5ed6e03e6d880b4c98ce40a1d2ac899bcb58374; derive current head from Git.
- Goal: minimal offline German Piper Thorsten Hello World WAV demo.
- Implementation: main.py, pinned Piper dependency and setup instructions in this batch. CPU default for smoke test, optional CUDA. High voice variant selected for demo, not yet accepted.
- Verification: runtime synthesis, Windows, CUDA, listening and independent cold-start validation not run. No accepted build or release. No CI workflow in initial tree.
- Scope: CLI only; desktop NVIDIA CUDA target, no Android app, no GUI, no live TTS. No EPUB parser in converter. External AI uses epub2tts_md.yaml to produce UTF-8 TTS Markdown and original EPUB cover; Python/Piper converts to M4B with embedded chapters and metadata, followed by independent Verify. Preserve main content and preface, exclude notes/references and ancillary matter. Voice Android chapter navigation is a binding final acceptance criterion. No commercial audiobook cover. 20x speed is an aspirational target, not verified.
- Pending external operations: none initiated. No merge or release authorized.
- Next: install dependencies and voice on Windows, run demo, confirm nonempty playable WAV saying Hallo Welt in Thorsten voice; then test CUDA separately and record timings and environment.

## Initial demo (2026-12-19)

Owner requested Hello World on dev. Initial tree contained README, GPL license and gitignore only. Adopted manifest v1.7 and created minimal Python entry point using PiperVoice. Model is downloaded separately. No copyrighted input committed. Runtime checks and independent handoff test remain outstanding. No CI added; log-only build policy must be enforced if CI is introduced.
