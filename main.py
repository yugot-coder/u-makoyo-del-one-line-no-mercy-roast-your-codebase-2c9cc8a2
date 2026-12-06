#!/usr/bin/env python3
"""One-line roast entry for make.fun competition
"One Line, No Mercy: Roast Your Codebase"
(u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).

Writes exactly ONE line of roast to /output/entry.txt and validates the
competition gate itself before writing anything:
  - UTF-8 text, 1-180 characters
  - not empty, not whitespace-only
  - exactly one line (no newline / carriage return inside)
  - exactly one sentence (a single sentence-ending mark, at the end)
  - no leading / trailing whitespace
On any violation it fails hard (exit code 1, nothing written).

Standard library only.
"""

import os
import sys

ROAST = (
    "My repo's only passing test asserts nothing, making it the most "
    "honest code in the project \u2014 it promises nothing and delivers "
    "exactly that."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 180
SENTENCE_ENDERS = (".", "!", "?")


def _count_enders(text):
    """Count sentence-ending marks in *text* (., !, ?)."""
    return sum(1 for c in text if c in SENTENCE_ENDERS)


def validate_text(text):
    """Check the competition gate. Raises ValueError on the first violation."""
    if not isinstance(text, str):
        raise ValueError("roast must be a str, got %s" % type(text).__name__)
    if not text:
        raise ValueError("roast is empty")
    if not text.strip():
        raise ValueError("roast is whitespace-only")
    if text != text.strip():
        raise ValueError("roast has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "roast is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("roast must be a single line (contains newline)")
    enders = _count_enders(text)
    if enders != 1:
        raise ValueError(
            "roast must be exactly one sentence (found %d sentence-ending "
            "marks)" % enders
        )
    if text[-1] not in SENTENCE_ENDERS:
        raise ValueError("roast must end with its single sentence-ending mark")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("roast is not valid UTF-8 text: %s" % exc)
    return text


def main():
    try:
        text = validate_text(ROAST)
    except ValueError as exc:
        print("GATE FAILED: %s" % exc, file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line: no trailing newline, so the file holds
    # precisely one line and len(file) == len(roast).
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    # Read back and re-validate what actually landed on disk.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        try:
            os.remove(OUTPUT_PATH)
        except OSError:
            pass
        print("GATE FAILED: written bytes differ from validated text",
              file=sys.stderr)
        return 1
    validate_text(written.decode("utf-8"))

    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
