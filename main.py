#!/usr/bin/env python3
"""The funniest one-line thing a laptop said before dying.

Writes one line (1-120 characters) to /output/entry.txt, falling back
to ./output/entry.txt when /output is not writable. Python 3 stdlib only.
"""

import os

LINE = "I survived 47 tabs and your unsaved thesis at 1% — killed by a charger in the next room."


def output_path():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-test"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 120, f"entry must be 1-120 chars, got {len(LINE)}"
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
