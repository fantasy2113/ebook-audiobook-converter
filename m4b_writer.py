"""Encode chapter WAVs into one M4B with embedded chapter marks."""
import json
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path

def escape(value):
    return str(value).replace("\\", "\\\\").replace("\n", "\\\n").replace("=", "\\=").replace(";", "\\;").replace("#", "\\#")

def write_m4b(workspace, output, cover=None):
    workspace = workspace.resolve()
    output = output.resolve()
    if output.suffix.lower() != ".m4b":
        raise ValueError("Output must end in .m4b")
    if output.exists():
        raise FileExistsError(output)
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        raise RuntimeError("FFmpeg and FFprobe must be on PATH")
    manifest = json.loads((workspace / "chapters.json").read_text(encoding="utf-8"))
    rate = manifest["sample_rate"]
    chapters = manifest["chapters"]
    metadata = manifest["metadata"]
    if not chapters or not isinstance(rate, int) or rate <= 0:
        raise ValueError("Invalid chapter manifest")
    language = metadata["language"].replace("_", "-").split("-")[0].lower()
    if language not in ("de", "deu", "ger"):
        raise ValueError("Only German audio language is supported currently")
    audio_language = "deu"
    lines = [";FFMETADATA1", "title=" + escape(metadata["title"]),
             "artist=" + escape(metadata["author"]), "album=" + escape(metadata["title"]),
             "language=" + escape(metadata["language"]), "genre=Audiobook"]
    offset = 0
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as folder:
        root = Path(folder)
        pcm = root / "audio.pcm"
        with pcm.open("wb") as stream:
            for index, chapter in enumerate(chapters, 1):
                name = f"{index:04d}.wav"
                if chapter["index"] != index or chapter["file"] != name or chapter["start_sample"] != offset:
                    raise ValueError("Invalid chapter sequence")
                with wave.open(str(workspace / name), "rb") as wav:
                    count = wav.getnframes()
                    if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) != (rate, 1, 2):
                        raise ValueError("Incompatible WAV format")
                    if count <= 0 or count != chapter["samples"] or offset + count != chapter["end_sample"]:
                        raise ValueError("Invalid chapter sample count")
                    remaining = count
                    while remaining:
                        data = wav.readframes(min(remaining, 65536))
                        if not data or len(data) % 2:
                            raise ValueError("Truncated WAV")
                        stream.write(data)
                        remaining -= len(data) // 2
                lines.extend(["[CHAPTER]", f"TIMEBASE=1/{rate}", f"START={offset}",
                              f"END={offset + count}", "title=" + escape(chapter["title"])])
                offset += count
        if offset != manifest["total_samples"]:
            raise ValueError("Invalid total sample count")
        tags = root / "chapters.ffmeta"
        tags.write_text("\n".join(lines) + "\n", encoding="utf-8")
        temporary = root / "book.m4b"
        cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin",
               "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", str(pcm),
               "-f", "ffmetadata", "-i", str(tags)]
        if cover is not None:
            if not cover.is_file():
                raise FileNotFoundError(cover)
            cmd += ["-i", str(cover.resolve())]
        elif metadata.get("cover"):
            raise ValueError("Cover declared in metadata: supply --cover with the original image")
        cmd += ["-map", "0:a", "-map_metadata", "1", "-map_chapters", "1",
                "-c:a", "aac", "-profile:a", "aac_low", "-b:a", "64k",
                "-metadata:s:a:0", "language=" + audio_language]
        if cover is not None:
            cmd += ["-map", "2:v:0", "-c:v", "copy", "-disposition:v:0", "attached_pic"]
        cmd += ["-movflags", "+faststart", "-f", "mp4", str(temporary)]
        subprocess.run(cmd, check=True)
        probe = json.loads(subprocess.check_output([ffprobe, "-v", "error", "-show_chapters",
                           "-show_streams", "-show_format", "-of", "json", str(temporary)], encoding="utf-8"))
        actual = probe.get("chapters", [])
        if len(actual) != len(chapters):
            raise ValueError("Embedded chapter count mismatch")
        for expected, found in zip(chapters, actual):
            if found.get("tags", {}).get("title") != expected["title"]:
                raise ValueError("Embedded chapter title mismatch")
            for key in ("start", "end"):
                if abs(float(found[key + "_time"]) - expected[key + "_sample"] / rate) > 0.002:
                    raise ValueError("Embedded chapter timestamp mismatch")
        audio = [s for s in probe["streams"] if s["codec_type"] == "audio"]
        if len(audio) != 1 or audio[0]["codec_name"] != "aac" or int(audio[0]["sample_rate"]) != rate or audio[0]["channels"] != 1:
            raise ValueError("Unexpected output audio format")
        if audio[0].get("tags", {}).get("language") != audio_language:
            raise ValueError("Incorrect embedded audio language")
        if cover is not None and not any(s.get("disposition", {}).get("attached_pic") for s in probe["streams"]):
            raise ValueError("Missing embedded cover")
        if output.exists():
            raise FileExistsError(output)
        temporary.rename(output)
    print(f"M4B: {output}")
    print(f"Chapters: {len(chapters)} | Audio: {offset/rate:.2f} s | Size: {output.stat().st_size/1e6:.2f} MB")
    return output
