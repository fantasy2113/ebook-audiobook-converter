# TTS normalization

The external AI follows [epub2tts_md.yaml](../epub2tts_md.yaml). The Python runtime does not consume this file. Version 0.2.0 targets Piper 1.9.2 with Thorsten Emotional Medium (neutral, speaker 4) and records the owner-frozen reference settings without changing runtime configuration. [Synthetic cases](../tests/tts_cases.yaml) are proposed text expectations, not an automated or acoustic test suite. JSON syntax is valid YAML 1.2. Cases may include source context required to disambiguate a span, and expected_review=true means the AI must preserve uncertain source wording (or apply only a specifically authorized change) and report the remaining issue. Tests are isolated prose fragments, not chapter headings.

## References and evidence

- Thorsten Müller, [Freie und lokale KI-Sprachausgabe mit Thorsten-Voice](https://entwickler.de/machine-learning/freie-und-lokale-ki-sprachausgabe-mit-thorsten-voice): text cleaning, abbreviations, dates and units.
- repodiac, [german_transliterate core.py](https://github.com/repodiac/german_transliterate/blob/4e01beba5f19adb9ccd72d0607a81f4ed7f6ee87/german_transliterate/core.py), CC BY 4.0, copyright 2020: static inspection of source blob 8091bb19a9f081f0370a700b703c17223d571f19. Date-specific year conversion, generic cardinal conversion, ordered passes, word splitting, whitespace collapse and float conversion motivate context-sensitive rules. No code or dictionaries copied, no dependency added.
- Owner observed noise near guillemets and cardinal reading of a historical year in first Erebus run. Causation not established. The second Erebus test had acceptable sentence pauses and no objection to disturbing noise, but listening quality was rejected; the owner identified English names as a confounding factor. No further punctuation removal or prosody-driven rewriting is authorized.

## Test procedure

1. Give external AI the rule file and synthetic cases; compare generated text to expected text and investigate legitimate alternatives separately.
2. Synthesize short paired original/normalized examples using the owner-frozen model and settings; listen for meaning, pronunciation, pauses and noise. Record revision, model, settings and outcome.
3. Prepare a private book and independently compare source inventory, chapters, text and metadata; inspect Markdown and then synthesize. Do not commit copyrighted material.

Open decisions: tables and other ambiguous sections, missing cover acceptance, distinction between original navigation labels and spoken headings (currently shared), verified name pronunciations. Model-specific pronunciation candidates need evidence, a short listening check and explicit owner approval; the base list starts empty. Preserve headings except authorized quote removal and report conflicts. Raw phoneme blocks are deferred until separately approved and tested. No automatic test runner or listening evidence yet.

## Preparation output

Produce the `.tts.md` using the restricted Markdown contract, the original extracted cover if supplied, and a private report accounting for all source sections, changed spans, and unresolved cases. No report content is spoken. Treat rule matching order as precedence, not permission to normalize a protected name or identifier a second time. Text completeness and numerical fidelity are checked separately from listening. The fixed voice parameters are a reference only; the rule file neither controls the runtime nor changes the audio writer.
