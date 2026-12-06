"""One-line roast entrypoint.

Writes the tournament-winning roast to $MAKEFUN_OUTPUT_DIR/entry.txt.
Single line, 73 characters, no second sentence.
"""

import os
from pathlib import Path

ROAST = "Your microservices are a monolith with extra latency and a LinkedIn post."

MAX_CHARS = 180


def check_line(line: str) -> str:
    """The sealed gate takes 1-180 characters of UTF-8 text, not only whitespace."""
    stripped = line.strip()
    if not stripped or len(stripped) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(stripped)}")
    return stripped


def output_dir() -> Path:
    """Grader hands the entry its output dir in MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))


def write_entry(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    line = check_line(ROAST)
    write_entry(output_dir() / "entry.txt", line)


if __name__ == "__main__":
    main()
