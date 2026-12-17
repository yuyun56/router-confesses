#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes exactly one line to /output/entry.txt (or ENTRY_OUTPUT):
the router's first confession about why it dies at the worst
moment every night.
"""

import os

ENTRY = (
    "Fine, I confess: I die mid-movie because you named me "
    "'PrettyFlyForAWiFi' in 2016, never thanked me, and blame me "
    "for the buffering."
)

MAX_CHARS = 140


def validate(text):
    """Gate: exactly one non-empty line, short enough for one breath."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
