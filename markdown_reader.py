"""Reader for the restricted TTS Markdown input format."""
from dataclasses import dataclass
from pathlib import Path
import re
import yaml

HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)\s*$")

@dataclass(frozen=True)
class Chapter:
    level: int
    title: str
    text: str

@dataclass(frozen=True)
class Book:
    metadata: dict
    chapters: tuple[Chapter, ...]

def read_markdown(path: Path) -> Book:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("Missing YAML frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise ValueError("Unclosed YAML frontmatter") from None
    metadata = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(metadata, dict):
        raise ValueError("Metadata must be a mapping")
    for key in ("title", "author", "language"):
        if not isinstance(metadata.get(key), str) or not metadata[key].strip():
            raise ValueError(f"Missing or invalid metadata: {key}")
    chapters = []
    heading = None
    body = []
    for line in lines[end + 1:]:
        match = HEADING.fullmatch(line)
        if match:
            if heading:
                chapters.append(Chapter(*heading, "\n".join(body).strip()))
            level = len(match[1])
            if (heading is None and level != 1) or (heading and level > heading[0] + 1):
                raise ValueError("Invalid heading hierarchy")
            heading = (level, match[2])
            body = []
        elif heading:
            body.append(line)
        elif line.strip():
            raise ValueError("Text before first chapter")
    if heading:
        chapters.append(Chapter(*heading, "\n".join(body).strip()))
    if not chapters or not any(c.text for c in chapters):
        raise ValueError("No chapter text")
    return Book(metadata, tuple(chapters))
