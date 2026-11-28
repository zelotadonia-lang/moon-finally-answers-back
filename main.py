"""The Moon Kept the Receipt.

The Moon finally answers a late-night promise. Someone once promised her
the moon in 2019; she left in 2021. The Moon is still here, and unlike the
promiser, it kept the receipt. One concrete scene, two real years, a
customer-service frame, and the twist lands on the last word.
"""

import os
from pathlib import Path

LINE = "You promised her the moon in 2019. She left in 2021. I'm still here, and I kept the receipt."
SHORTEST = 1
LONGEST = 240


def _destination() -> Path:
    """Honor MAKEFUN_OUTPUT_DIR when set, else fall back to /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def _check(text: str) -> str:
    """Refuse to deliver a line that would fail the scorer's gate."""
    if not (SHORTEST <= len(text) <= LONGEST):
        raise SystemExit(
            f"line is {len(text)} characters, outside {SHORTEST}-{LONGEST}"
        )
    if not text.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line, no line breaks allowed")
    return text


def _deliver(text: str, target: Path) -> None:
    """Write the line as UTF-8, creating the output folder if needed."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    # The kit collects the output as another user, so the file must be
    # world-readable; a 0600 default umask would make collection fail.
    os.chmod(target, 0o644)


def main() -> None:
    line = _check(LINE)
    target = _destination()
    _deliver(line, target)
    # Round-trip check: the bytes on disk must be exactly the line, so a
    # truncated or garbled write fails the run instead of scoring a bad entry.
    if target.read_bytes() != line.encode("utf-8"):
        raise SystemExit("round-trip check failed: entry.txt differs from line")


if __name__ == "__main__":
    main()
