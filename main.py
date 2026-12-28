"""Emit a single one-star restaurant review as the competition entry.

The review is kept as plain data here so the writing step stays tiny
and completely deterministic: no clocks, no randomness, no network.
"""

import os
from pathlib import Path

REVIEW_TEXT = (
    "One star: I screamed through a lasagne turned black brick while "
    "the chef fanned me with a tea towel, flung open the windows, "
    "and called it 'extra crispy'."
)


def choose_destination() -> Path:
    """Return the entry file path inside the configured output folder."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    return folder / "entry.txt"


def sanity_check(text: str) -> None:
    """Guard the one-line, 180-character format limits before writing."""
    assert 1 <= len(text) <= 180, f"length out of range: {len(text)}"
    assert "\n" not in text and "\r" not in text, "must be one line"


def publish(text: str, target: Path) -> None:
    """Write the review with a trailing newline and readable permissions."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


def main() -> None:
    os.umask(0o022)
    sanity_check(REVIEW_TEXT)
    publish(REVIEW_TEXT, choose_destination())


if __name__ == "__main__":
    main()
