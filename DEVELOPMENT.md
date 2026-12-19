# Development log

## Current continuation checkpoint

- Repository: fantasy2113/ebook-audiobook-converter; working branch dev. Last owner-tested runtime revision: 7a19973bce947a30169cbcbdceed92d0aa793724 (unit tests and CUDA smoke only; full-book baseline remains 8ffb86b0ca15badcbf8a80ef40a20f12dc27db12). Derive live HEAD from Git; Piper 1.9.2 migration implemented; owner CUDA smoke and unit tests passed. Local owner working tree not inspected.
- Owner decision: freeze the current Thorsten Emotional synthesis configuration until explicitly changed by owner; no further parameter tuning for now. This is a fixed test baseline, not acoustic acceptance.
- Owner priority: epub2tts_md.yaml is the central quality-defining component of the project; external AI preparation remains separate from the offline Python runtime.
- Goal: reliable offline German nonfiction audiobook conversion from externally prepared Markdown to one M4B with embedded chapters, original ebook cover and metadata, followed by independent Verify. See [scope](#scope-and-decisions).
- Implemented: sole configured voice is Thorsten Emotional Medium, neutral speaker 4, explicit noise_scale=0.5 and noise_w_scale=0.333 (variant A), for demo and chapters (owner-authorized experiment); owner removed High and alternate model CLI selection. Model filename and explicit settings recorded in chapters.json. Shared Piper synthesis settings (0.3 s additional sentence silence, explicit length_scale=1.0, normalize_audio=False); owner second full-book technical run passed; listening rejected (exact local Git revision not supplied). Markdown inspection, serial chapter WAV synthesis with persistent Piper model (CUDA default, CPU option), sample timeline, FFmpeg M4B writer with pre-publication FFprobe checks, German audio stream language deu. No integrated pipeline, resume or independent Verify yet. External AI rules v0.2.0 target Thorsten Emotional with frozen settings as reference, 15 rules, 53 synthetic text cases, name/identifier protection and private pronunciation review. YAML syntax, duplicate-key checks, rule references and frozen settings match passed; actual external AI text cases and listening not yet executed.
- Full-book evidence: Erebus no-cover, 96228 words, 21 chapters, 32313.90 s audio, 1827.69 s synthesis, 17.68x, 289.53 MB M4B, FFprobe contiguous chapter timeline at 22050 Hz through sample 712521472. Owner confirms Voice playback/navigation; screenshot shows 21 chapters and correct visible Unicode titles. Encoding time not measured.
- Evidence: owner ran five unit tests successfully (0.151 s) and created playable two-chapter M4B, 1481.22 s, 13.34 MB; FFprobe reported deu. Reference GPU RTX 3050 6 GB; real text synthesis 21.19x, synthetic CUDA median 29.47x. No packaged build or release; no full product acceptance. See [evidence](#reconstructed-history-and-evidence).
- Acceptance gaps: original ebook cover practical test and identity verification, Voice Android title/author metadata import (chapter navigation confirmed), independent Verify, resume, end-to-end performance and long-book stability, text fidelity/listening. No claim that technical checks prove speech fidelity.
- Next concrete action: owner pulls dev, downloads de_DE-thorsten_emotional-medium with piper_tts.download_voices, runs unit tests and CUDA two-sentence demo, then a short Knabe preface listening test; use a new output directory and assess naturalness, rhythm and pronunciation. Historical High audio is comparison evidence only. Sentence pauses and noise were acceptable in second Erebus test; many English names are a confounder. Do not repeat a full book until quality improves. GPU dependency installation policy unresolved; 53 external AI synthetic text cases and paired listening still pending; YAML syntax/reference checks passed.
- Pending external operations: none initiated or known running. No merge/release/build-dispatch approval; no outstanding one-time approval. No CI workflow in inspected dev tree; Actions API listing unavailable, so remote event policy not independently confirmed. Enforce log-only exclusion before adding CI.
- Manifest v1.7 reactivated by owner on 2026-12-19. Historical pause ended. Independent cold-start test not run (no fresh reader available); self-review only. See [adoption](#manifest-reactivation).

## Scope and decisions

- Public GPL-licensed repository; own Python implementation, no fork of other audiobook generators. Console only, no GUI/web, no Android converter or live TTS. Windows desktop NVIDIA CUDA preferred, CPU alternative. No cloud/AI dependency at runtime.
- Workflow: original EPUB -> external AI using versioned epub2tts_md.yaml -> UTF-8 .tts.md and extracted original EPUB cover -> Python/Piper -> M4B -> independent Verify. Earlier TXT/TTS EPUB intermediate and EPUB parser proposals superseded. External AI rules v0.2.0 authored; static YAML and references verified, text and acoustic validation pending. Preserve preface, introduction, main text and conclusion, chapter hierarchy/order; omit spoken TOC, footnotes/endnotes, citations, bibliography, index, imprint and ads. No summarization, paraphrase or invented text; speech normalization must preserve meaning. Tables and ambiguous content need explicit policy. Original ebook unchanged. Never use commercial audiobook cover, internet replacement or generated cover.
- Native German voice mandatory; Piper Thorsten chosen by owner. Thorsten High historical tested baseline, removed from active runtime by owner; Thorsten Emotional Medium neutral is now the sole supported voice, not accepted yet; exact model licensing and distribution review pending. VoicedByMe rejected after owner heard American accents. F5-TTS and other engines deferred. QuickPiperAudiobook reference only. Upstream https://github.com/OHF-Voice/piper1-gpl ; model https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten/high .
- Embedded chapter marks highest priority: all included headings, original labels/order and sample-derived offsets; actual Voice Android import/navigation and metadata mandatory. Player https://github.com/PaulWoitaschek/Voice . AAC-LC mono 64 kbit/s target, native rate. 20x speed optimization goal, not final hard gate; quality/fidelity first.
- Current modules main.py, markdown_reader.py, chapter_synthesis.py, m4b_writer.py. YAML frontmatter title/author/language and optional cover; ATX headings start level 1, no skipped levels, plain prose. Empty parents retained; headings spoken once (implementation choice, not separate owner approval). Serial WAVs and chapters.json; existing output rejected. Writer validates WAV timeline, concatenates temporary PCM, encodes, probes chapter names/count/timestamps within 2 ms, audio format/language and attached-picture presence, then publishes. Cover explicitly supplied; identity and full decode not independently verified. Planned source/model/config fingerprints, resume, atomic verified publication, batch CLI/config and independent verification; not implemented. No parallelization or TensorRT optimization currently needed.
- Independent Verify should compare prepared input/ordered segments, completeness/no duplicates, full decode, chapter names/positions, metadata and original cover identity; separate original-to-prepared fidelity and listening checks. Do not publish private test inputs, images or audio.

## Reconstructed history and evidence

All entries below dated 2026-12-19. Git revisions checked against actual dev history. Runtime evidence is owner-reported console output, not a new independent execution. Private fixtures are available from owner, not required to understand this handoff.

### Initial demo and environment
- 7858845e2951d144c4b1a0c2c25f18da8d63e24b: Hello World, Piper 1.3.0, model de_DE-thorsten-high. Owner successfully ran CPU and CUDA WAV synthesis. Python 3.11 unavailable; owner chose Python 3.13.15.
- Windows, RTX 3050 6 GB, driver 621.47, CUDA driver 13.5, runtime 13.5.76, cuDNN 9.29.0.40, ONNX Runtime GPU 1.32.0, NumPy 2.5.5, GPU power limit 70 W. Install requirements in venv, download model via python -m piper.download_voices de_DE-thorsten-high; replace CPU onnxruntime with onnxruntime-gpu[cuda,cudnn]==1.32.0. Preload DLLs before loading voice. Session providers CUDAExecutionProvider and CPUExecutionProvider; 28 memcpy nodes and some CPU nodes warnings nonfatal. Provider presence does not prove all operations on GPU.
- Manifest temporarily suspended by owner during rapid prototyping; now reactivated.

### Performance benchmark
- Same repeated German text, one warmup, five serial runs per provider, in-memory WAV, model load separate. CPU load 0.522 s, speeds 6.56/7.21/6.78/6.70/7.99x, median 6.78x. CUDA load 0.985 s, speeds 29.47/29.28/29.79/30.69/28.64x, median 29.47x; 4.35x CPU speedup. Audio durations vary slightly. No encoding/Verify/thermal or full-book measurements.

### Markdown parser
- 8a71b1dd6ae5cdb91ee4958063882903a4edf39b: restricted Markdown reader, PyYAML, inspection command, tests. Private Knabe preface fixture: 2 chapters, 2969 + 926 = 3895 words, language de-DE. Owner 3/3 tests passed in 0.037 s. Original PDF pages 1–8 included, 9–10 notes excluded; fidelity not independently checked. No cover for this fixture.
- Private Erebus fixture prepared from EPUB with extracted ebook cover, reported 21 chapters and about 96350 words; counts and text fidelity not independently verified.

### Chapter synthesis
- 4494ec62f7415189e67ec082de31f59bb2175327: serial synthesis, sample timeline, CUDA default. Owner Knabe test: chapter 1 1138.81 s audio / 53.54 s wall / 21.27x; chapter 2 342.41 s / 16.35 s / 20.94x. Total 1481.22 s / 69.90 s / 21.19x. Model load excluded. No end-to-end measurement or independent acoustic inspection.

### M4B and language
- 947c88186e07b14d0fba285f9e6abb6678e1a5f2: M4B writer; owner FFmpeg/FFprobe 9.0.2-full_build-www.gyan.dev. Knabe 22050 Hz, total 32660992 samples; chapter boundaries 0, 25110784, 32660992. Owner confirmed file works; 5/5 tests in 0.135 s. Initial audio language needed correction. Prior independent decode claim lacks retained evidence; do not treat as verified.
- 8ffb86b0ca15badcbf8a80ef40a20f12dc27db12: normalize German language to ISO 639-2 deu on audio stream, validate via FFprobe; currently rejects non-German language. Owner generated v2, 2 chapters, 1481.22 s, 13.34 MB; explicit FFprobe stream language deu, playback confirmed, 5/5 tests in 0.151 s. Voice chapter navigation not explicitly confirmed.

## Manifest reactivation

Owner requested setup using project, chat and external memory. Read actual dev HEAD, Git history, tree, AGENTS, old log, README, main.py and writer, current manifest v1.7 (README blob 244f6f29b6747246a19c351f841e4ddc681eb237) and external project record. Reconciled stale historical proposals against implemented code and latest owner evidence. No runtime changes. README stale milestone and assembly statement corrected. No workflow files in dev tree; remote workflow listing request rejected by connector, actual other-branch policy not verified. No build triggered intentionally.
Self-review: repository/revision, scope, implementation/evidence, gaps, next action all recorded; unique checkpoint at top, historical details separated. Independent cold-start five criteria and retrieval efficiency: not run, no independent reader available. Repeat with fresh session using only repo/branch entry point, read-only, before claiming handoff validation. Cadence in AGENTS.md. No pending external operations or action-specific approvals identified.

## Historical initial log (superseded)

### Historical initial checkpoint (superseded)

- Repository: fantasy2113/ebook-audiobook-converter, dev. Initial baseline e5ed6e03e6d880b4c98ce40a1d2ac899bcb58374; derive current head from Git.
- Goal: minimal offline German Piper Thorsten Hello World WAV demo.
- Implementation: main.py, pinned Piper dependency and setup instructions in this batch. CPU default for smoke test, optional CUDA. High voice variant selected for demo, not yet accepted.
- Verification: runtime synthesis, Windows, CUDA, listening and independent cold-start validation not run. No accepted build or release. No CI workflow in initial tree.
- Scope: CLI only; desktop NVIDIA CUDA target, no Android app, no GUI, no live TTS. No EPUB parser in converter. External AI uses epub2tts_md.yaml to produce UTF-8 TTS Markdown and original EPUB cover; Python/Piper converts to M4B with embedded chapters and metadata, followed by independent Verify. Preserve main content and preface, exclude notes/references and ancillary matter. Voice Android chapter navigation is a binding final acceptance criterion. No commercial audiobook cover. 20x speed is an aspirational target, not verified.
- Pending external operations: none initiated. No merge or release authorized.
- Next: install dependencies and voice on Windows, run demo, confirm nonempty playable WAV saying Hallo Welt in Thorsten voice; then test CUDA separately and record timings and environment.

### Initial demo (2026-12-19)

Owner requested Hello World on dev. Initial tree contained README, GPL license and gitignore only. Adopted manifest v1.7 and created minimal Python entry point using PiperVoice. Model is downloaded separately. No copyrighted input committed. Runtime checks and independent handoff test remain outstanding. No CI added; log-only build policy must be enforced if CI is introduced.


## Full-book test preparation (2026-12-19)

Owner requested real full-book conversion without cover. Reused previously prepared private Erebus Markdown, checked 21 corresponding chapter XHTML files in supplied EPUB and removed cover frontmatter field. Counted 96228 body words, 21 headings, 648350 bytes UTF-8. Full text fidelity and speech normalization not independently verified. Private file delivered to owner only, no copyrighted material committed. Commands: main.py --inspect Erebus-ohne-cover.tts.md; main.py --synthesize Erebus-ohne-cover.tts.md; main.py --m4b workspace/Erebus-ohne-cover.tts; ffprobe -v error -show_chapters -of json output/Erebus-ohne-cover.m4b. Owner execution pending, no external job initiated. Cover test deferred by owner for this run. No new runtime evidence.

## Full-book test result (2026-12-19)

Owner console confirms inspection (21 headings, 96228 words), CUDA synthesis of all 21 chapters without reported fatal errors and M4B assembly without cover. Audio 32313.90 s, synthesis 1827.69 s, 17.68x; output 289.53 MB. Per-chapter speed range 15.74–19.85x; 20x goal not reached on full book. FFprobe 21 contiguous chapter intervals, time base 1/22050, final sample 712521472. Unicode mojibake in console likely encoding mismatch; actual player titles need checking. Owner screenshot during run: GPU 75%, dedicated VRAM 2/6 GB, GPU 56 C, CPU 24%, RAM 10.1/31.9 GB; single snapshot only, not thermal profile. Owner requested removal of guillemets U+00BB/U+00AB in TTS preparation; planned rule, not implemented. Full decode, listening, Voice navigation, cover, encoding time and end-to-end performance remain unverified. No new code or tests run by agent. No private artifacts committed. Owner-side playback check pending.

## Voice acceptance and speech defects (2026-12-19)

Owner confirms full-book M4B works in Voice. Screenshot shows chapter 5 of 21 selected, visible chapter titles with correct German umlauts and matching start times. Chapter navigation accepted by owner; title/author import not separately evidenced. Console mojibake does not appear in visible player titles. Owner reports disturbing noise in a quoted sentence and year 1838 read as an ordinary number. Requirements for external AI preparation: remove U+00BB/U+00AB, preserve sentence punctuation and meaning; spell out years contextually (1838: achtzehnhundertachtunddreißig). Noise cause not established; short A/B test pending. No runtime or YAML changes in this batch. Cover and independent Verify pending. No private screenshot or book text committed.

## TTS documentation research (2026-12-19)

References identified for the next normalization batch (not a completed compatibility audit):
- https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/API_PYTHON.md
- https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md
- https://github.com/espeak-ng/espeak-ng/blob/master/docs/dictionary.md
- https://github.com/espeak-ng/espeak-ng/blob/master/dictsource/de_rules
- https://github.com/espeak-ng/espeak-ng/blob/master/dictsource/de_list
- https://www.w3.org/TR/speech-synthesis11/

Proposal: Derive Piper-specific external AI normalization in epub2tts_md.yaml; synthetic regression cases tests/tts_cases.yaml; cover years, ordinals, Roman numerals, abbreviations, units, dates, foreign names, punctuation and pauses. SSML reference only, not assumed supported. Check installed Piper 1.3.0 compatibility and A/B listening.
Owner-reported guillemet noise and year pronunciation motivate this work; no causal test yet. No YAML or runtime changes authorized in this documentation batch. Independent cold-start remains outstanding; no fresh reader available.

## Owner priority: TTS preparation rules (2026-12-19)

Owner explicitly identifies epub2tts_md.yaml as the heart of the application. Treat the versioned external AI rule set as a first-class project component, not incidental configuration. Proposed systematic rule categories and regression cases remain to be designed and tested. Preserve fidelity, chapter structure and original ebook cover policy; Python remains a simple offline converter without AI integration. No YAML implementation authorized or performed in this batch. Independent cold-start validation remains outstanding; no independent reader available.

## Piper upgrade (2026-12-19)

Owner authorized upgrading Piper. Latest stable upstream release v1.9.2 (2026-12-15) provides Windows amd64 cp39-abi3 wheel, native sentence_silence and CUDA arena shrinkage per utterance. Tagged config source confirms sentence_silence default 0.0. Pin 1.9.2, migrate imports and download command to piper_tts; retain model and existing synthesis defaults for isolated upgrade baseline. No explicit pause setting yet; select after listening tests. Static source/readback only; Windows install, dependency compatibility, CPU/CUDA, unit tests and performance not verified. No release or merge. Independent cold-start still outstanding.

## Piper 1.9.2 owner installation evidence (2026-12-19)

Owner pip output confirms successful upgrade 1.3.0 -> 1.9.2, pathvalidate 3.3.1 and CPU onnxruntime 1.32.0 installed. Existing GPU environment may have overlapping onnxruntime files; actual provider state not yet checked. Owner printed SynthesisConfig with sentence_silence=0.0, model-specific length/noise defaults None, normalize_audio=True, volume=1.0. All five unit tests passed in 0.153 s at owner machine (fake voice CPU provider in timeline test, not real Piper inference). Actual CPU/CUDA synthesis and pause listening still pending. No runtime changes in this batch; independent cold-start outstanding.

## CUDA restored after Piper upgrade (2026-12-19)

Owner confirmed CPU-only provider list after pip installed CPU onnxruntime alongside GPU. Uninstalled both distributions, reinstalled onnxruntime-gpu[cuda,cudnn]==1.32.0. Existing CUDA runtime 13.5.76 and cuDNN 9.29.0.40 retained. DLL preload and provider listing succeeded (TensorRT, CUDA, CPU). main.py --cuda produced hallo_welt.wav; code asserts CUDA session provider. Existing 28 Memcpy and CPU node assignment warnings nonfatal. Actual listening, CPU smoke, performance and long-book tests pending. GPU distribution does not satisfy Piper's formal onnxruntime dependency; repeatable installation policy unresolved. No runtime changes, no release. Independent cold-start outstanding.

## Explicit synthesis settings (2026-12-19)

Owner authorized exact SynthesisConfig: volume=1.0, length_scale=1.0, noise_scale=None, noise_w_scale=None, normalize_audio=True, sentence_silence=0.3. Shared factory in synthesis_settings.py used by demo and chapter synthesis; demo extended to two sentences to exercise pause. Record settings in chapters.json and assert forwarding in fake voice test. No TOML yet. Source readback only; Windows runtime and tests pending, no independent cold-start reader. No release or merge.

## Sprechtempo adjustment (2026-12-19)

Owner requested length_scale=0.9, superseding 1.0. Shared synthesis settings and regression expectation updated; all other parameters unchanged. Runtime and listening tests pending. No independent cold-start review available.

## Default narration speed (2026-12-19)

Owner selected length_scale=1.111111 as default (approximately 90% nominal speaking speed, excluding fixed sentence pauses), superseding 0.9. Shared settings and regression expectation updated; other settings unchanged. Owner observed inverse speed relationship; no measured timing or new test results supplied. Runtime verification pending; independent cold-start not run.

## Initial TTS preparation specification (2026-12-19)

Owner authorized starting implementation after source analysis of german_transliterate. Added epub2tts_md.yaml v0.1.0, tests/tts_cases.yaml (27 original synthetic expectations) and docs/tts_normalization.md. Source reference and license attributed; no upstream code copied or runtime dependency added. Conservative ambiguity reporting, separate report and shared heading limitation documented. No private books committed. Static review and remote readback only; YAML parser execution, external AI cases, listening and independent cold-start pending. Owner full-book retest results not supplied. No merge or release.

## Continuation synchronization (2026-12-19)

Owner requested Dev Log and external memory update. YAML baseline 3076a02cbb33b5a7638e736faf8b6a0e9dcf7d3e contains 13 rule IDs and 27 proposed cases; all four files read back exactly. Private Erebus-clean.tts.md prepared by removing 842 U+00BB and 843 U+00AB characters only; 21 headings, 644980 bytes, metadata unchanged. Year normalization deliberately not applied in this fixture. Second full-book test planned with Piper 1.9.2, length_scale=1.111111 and sentence_silence=0.3; no owner results yet. Multiple changed factors prevent causal attribution. Next: syntax/reference validation, external AI text regression, paired listening. No runtime changes or release. No CI workflow in inspected tree; remote event policy remains unverified. Independent cold-start not run. External memory synchronization requested; outcome must be checked separately.

## Second Erebus full-book test (2026-12-19)

Owner console evidence: five unit tests passed in 0.175 s; inspect 21 chapters, 96226 words (two fewer whitespace-delimited tokens after guillemet removal). CUDA and CPU session providers, same nonfatal Memcpy/node assignment warnings. All 21 chapters synthesized: 35267.67 s audio, 1817.15 s synthesis, 19.41x, per-chapter 16.88–21.00x. M4B writer succeeded, 21 chapters, 309.40 MB. Owner confirms technical success but reports listening is not enjoyable; acoustic acceptance failed, specific causes not yet identified. Exact local Git SHA and manifest settings not supplied in console; intended configuration Piper 1.9.2, length_scale=1.111111, sentence_silence=0.3, guillemets removed only. Multiple changes confound comparison with first run (32313.90 s, 1827.69 s, 17.68x, 289.53 MB). No new Voice chapter/metadata evidence, independent decode or encoding time. Next ask owner to characterize listening defects and use short controlled A/B samples before another full book. YAML validation remains pending. No runtime changes, no private artifacts, no release. Independent cold-start and remote CI event policy remain unverified.

## Thorsten Emotional neutral voice experiment (2026-12-19)

Owner clarified second Erebus listening rejection: problems other than disturbing noise and sentence pauses; many English names make Erebus difficult. Owner agreed to use Knabe preface as German control. Research found model-specific inference defaults, retrained Thorsten Medium and Emotional Medium, MLS audiobook-derived data and Piper raw phoneme syntax. Owner authorized Emotional with speaker ID 4. Upstream model/config: https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten_emotional/medium (observed model card requires Piper >=1.5; neutral=4, model noise_scale=0.5 and noise_w=0.333). Previous High defaults 0.667/0.8; effective noise settings change with model because explicit overrides remain None. Shared model selection and synthesis factory set ID 4 only for the canonical Emotional filename (also in other directories); other --model choices retain default speaker behavior. Demo and chapters use same config; manifest records model filename and config. Other explicit settings unchanged. README and regression tests updated. No model binaries committed; download separately. Local Python 3.12 compileall and all six tests passed in 0.352 s with a stand-in SynthesisConfig matching documented Piper fields (actual Piper and ONNX Runtime not installed; fake synthesis, real local FFmpeg/FFprobe); CLI help succeeded. No real voice inference, Windows CUDA or acoustic verification performed; model selection is an experiment, not an accepted baseline. No release, merge, or external build dispatch. Independent cold-start not run; no fresh reader used. Next: pull dev, download model, run owner tests and demo, compare short Knabe excerpt against High and assess listening before another full book.

## Explicit Thorsten Emotional variant A (2026-12-19)

Owner requested variant A: explicitly set noise_scale=0.5 and noise_w_scale=0.333 for Thorsten Emotional Medium (neutral speaker 4) only. These equal the current upstream model JSON defaults: https://huggingface.co/rhasspy/piper-voices/blob/main/de/de_DE/thorsten_emotional/medium/de_DE-thorsten_emotional-medium.onnx.json . Other models retain None for both scales, and other settings unchanged; both demo and chapter synthesis use the shared factory. Tests and README updated. Local compileall passed, six tests passed in 0.240 s with stand-in Piper SynthesisConfig, fake voice and real local FFmpeg/FFprobe; actual Piper/ONNX/CUDA and listening not tested. No model binaries committed; no merge, release or external job initiated. Next owner pulls dev and performs the planned short Knabe listening comparison. Independent cold-start remains outstanding.

## Remove Thorsten High from active runtime (2026-12-19)

Owner requested removal of High. Simplified the converter to one fixed VOICE_MODEL (de_DE-thorsten_emotional-medium.onnx) and shared neutral variant A settings (speaker_id=4, noise_scale=0.5, noise_w_scale=0.333). Removed alternate --model CLI selection, model parameter on chapter synthesis, and conditional config; chapter manifest still identifies the model. README and tests updated; earlier High evidence preserved as history. Owner's local downloaded model files not touched. Initial local check failed due to stale DEFAULT_MODEL references during edit; corrected before commit. Local Python compileall passed, six tests passed in 0.189 s with stand-in SynthesisConfig, fake voice and real FFmpeg/FFprobe; CLI help has no --model and old option rejected with exit 2. Source grep found no High/model-selection references in Python files or README. Real Piper/CUDA and listening remain untested. No merge, release or external job initiated. Next owner pulls dev and performs CUDA demo and short Knabe listening test. Independent cold-start remains outstanding.

## Restore nominal model speaking speed (2026-12-19)

Owner requested length_scale=1.0 for Thorsten Emotional, superseding 1.111111 (approximately 90% nominal speed). The shared synthesis config, timeline test expectation and README updated; all other variant A settings unchanged. Local Python compileall passed and all six tests passed in 0.330 s with stand-in SynthesisConfig, fake voice and real FFmpeg/FFprobe. Actual Piper, CUDA and listening remain untested. No merge, release or external job. Next owner pulls dev and performs CUDA demo and short Knabe listening test. Independent cold-start remains outstanding.

## Disable per-sentence audio normalization (2026-12-19)

Owner selected normalize_audio=False to test preservation of natural dynamics. Shared config, regression expectation and README updated, all other settings unchanged. No additional FFmpeg loudness processing implemented or authorized. Local Python compileall passed and all six tests passed in 0.317 s with stand-in SynthesisConfig, fake voice and real FFmpeg/FFprobe. Actual Piper, CUDA, loudness and listening remain untested. No merge, release or external job. Next owner pulls dev and performs CUDA demo and short Knabe listening test including volume and dynamics. Independent cold-start remains outstanding.

## Freeze synthesis settings for now (2026-12-19)

Owner requested that current configuration remain fixed for now. Runtime baseline c8726be9e5519b6bc66673707e85b8db2f44290f, sole voice de_DE-thorsten_emotional-medium.onnx, speaker_id=4, volume=1.0, length_scale=1.0, noise_scale=0.5, noise_w_scale=0.333, normalize_audio=False, sentence_silence=0.3. Verified settings by reading source; no new tests or runtime changes. No further parameter changes without owner instruction. This is the fixed listening-test baseline, not acoustic acceptance. Next: owner CUDA demo and short Knabe test; subsequent text preparation work should retain these settings. No build, merge or release; independent cold-start remains outstanding.

## External AI preparation specification v0.2.0 (2026-12-19)

Owner requested the YAML after freezing the synthesis settings; interpreted as the existing central epub2tts_md.yaml, not a new runtime configuration. Updated target to Piper 1.9.2 / Thorsten Emotional Medium and recorded the exact frozen settings as non-runtime reference. Expanded ordered context-sensitive rules, identifier protection, punctuation fidelity, source inventory and separate preparation report; preserved existing rule IDs and added PUNCT_001 and ID_001 (15 total). Book-specific pronunciation entries require evidence, owner approval and short listening verification; list initially empty, source spelling preserved where uncertain. Do not insert raw phonemes, SSML, or artificial pause markers; separately approve and verify before introducing them. Because headings are both navigation and spoken labels, keep original labels except approved guillemet removal and report conflicts. Expanded original 27 synthetic expectations with 26 original cases (53 total), context or review flags where needed; documentation updated. Local PyYAML parse with duplicate-key guard passed, all IDs unique, order and all test references valid, every rule covered, exact frozen model and all seven parameters matched unchanged Python AST. No external AI generated text or real Piper audio evaluated; tests are proposed expectations, not executed normalization checks. No private inputs, runtime code or settings changed; no build, release or merge. Independent cold-start remains outstanding. Next: use the frozen voice for the Knabe control; run 53 text cases separately and verify a short original/normalized listening comparison before processing another full book.
