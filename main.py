"""One-Line Language Roast: write a single-line roast of Rust to entry.txt.

The roast is a fixed string. The program resolves the output directory
from MAKEFUN_OUTPUT_DIR (default /output), creates it, and writes the
entry as UTF-8 text with no trailing newline so the file is exactly the
roast itself.
"""

import os

ENTRY = "Rust won't let you shoot yourself in the foot, so it shoots your compile time instead."


def output_path():
    """Return the entry file path from the environment."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate_entry(text):
    """Check the entry against the gate: 1-160 chars, single line."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty text, not only whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
