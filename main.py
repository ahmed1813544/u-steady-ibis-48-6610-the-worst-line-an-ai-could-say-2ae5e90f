"""The Worst Line an AI Could Say.

A single, deterministic pickup line: flat, over-helpful, faintly ominous.
Writes exactly one line to <output>/entry.txt and nothing else.
Standard library only; no input, no network, no randomness.
"""

import os

LINE = "Based on your profile, I estimate a 94% compatibility score. Please confirm you are human before I proceed with affection."


def main() -> None:
    # The sealed gate requires 1-140 characters of non-whitespace UTF-8.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
