# TTS normalization

The external AI follows [epub2tts_md.yaml](../epub2tts_md.yaml). The Python runtime does not consume this file. [Synthetic cases](../tests/tts_cases.yaml) are proposed text expectations, not an automated or acoustic test suite. JSON syntax is valid YAML 1.2.

## References and evidence

- Thorsten Müller, [Freie und lokale KI-Sprachausgabe mit Thorsten-Voice](https://entwickler.de/machine-learning/freie-und-lokale-ki-sprachausgabe-mit-thorsten-voice): text cleaning, abbreviations, dates and units.
- repodiac, [german_transliterate core.py](https://github.com/repodiac/german_transliterate/blob/4e01beba5f19adb9ccd72d0607a81f4ed7f6ee87/german_transliterate/core.py), CC BY 4.0, copyright 2020: static inspection of source blob 8091bb19a9f081f0370a700b703c17223d571f19. Date-specific year conversion, generic cardinal conversion, ordered passes, word splitting, whitespace collapse and float conversion motivate context-sensitive rules. No code or dictionaries copied, no dependency added.
- Owner observed noise near guillemets and cardinal reading of a historical year in first Erebus run. Causation not established.

## Test procedure

1. Give external AI the rule file and synthetic cases; compare generated text to expected text and investigate legitimate alternatives separately.
2. Synthesize short paired original/normalized examples using the same model and settings; listen for meaning, pronunciation, pauses and noise. Record revision, model, settings and outcome.
3. Prepare a private book and independently compare source inventory, chapters, text and metadata; inspect Markdown and then synthesize. Do not commit copyrighted material.

Open decisions: tables and other ambiguous sections, missing cover acceptance, distinction between original navigation labels and spoken headings (currently shared), verified name pronunciations. No automatic test runner or listening evidence yet.
