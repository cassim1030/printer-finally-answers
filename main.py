"""The Printer Finally Answers — u-mang-the-printer-finally-answers-8fbf0907.

Writes one line, in the office printer's own voice, to /output/entry.txt.
Deterministic, no network, no environment secrets.
"""

import os
from pathlib import Path

ENTRY = (
    "I've printed 41,208 sheets for you, including every 4:58pm Friday "
    "'urgent' report — thump me again and HR gets a copy."
)


def main() -> None:
    # Fail loudly here rather than submitting an invalid entry.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, must be 1-240"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, no trailing newline, so the gate counts 118 chars.
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
