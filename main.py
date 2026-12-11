"""One Line: The Moon's Review of Earth entry.

Writes exactly one line to /output/entry.txt when run: the Moon,
after four billion years of pulling Earth's tides, reviews the
species that stared back, visited once, and then outshone its nights.

Self-contained: no network, no input files, no secrets, no arguments.
The output directory defaults to /output (the grader sandbox) and can
be overridden with the OUTPUT_DIR environment variable for local testing.
"""

import os
from pathlib import Path

LINE = (
    "Four billion years pulling your tides; you stared back, visited "
    "once, left footprints, then outshone my nights with your own lights."
)


def validate_line(text: str) -> None:
    """Check the line meets the bounty gate before writing it.

    The gate requires /output/entry.txt to be UTF-8 text of 1-140
    characters, not only whitespace, and the brief requires exactly
    one line. Fail loudly instead of writing an invalid entry.
    """
    if not text.strip():
        raise ValueError("line must not be empty or only whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be exactly one line")


def main() -> None:
    validate_line(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out = output_dir / "entry.txt"
    # Write exactly the line, no trailing newline, so the file holds
    # 1-140 UTF-8 characters and is not only whitespace.
    out.write_text(LINE, encoding="utf-8")
    # The grader reads /output as another user: keep the file readable.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
