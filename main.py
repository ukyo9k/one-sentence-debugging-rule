#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The rule targets the silent-failure trap: a call that reports success while
changing nothing. The move it hands over is to verify the observable change
the call promised, instead of trusting its return value.
"""

import os
import sys

RULE = (
    "When a call reports success, prove it: check the thing it was "
    "supposed to change actually changed before you move on."
)

MAX_CHARS = 200


def validate_entry(text):
    """Check the rule is a single sentence of 1-200 characters.

    Returns an error string, or None when the text is valid.
    """
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the 200 limit" % len(text)
    if text.count(".") != 1 or not text.endswith("."):
        return "entry must be exactly one sentence ending with a period"
    return None


def main():
    error = validate_entry(RULE)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RULE)
    print("wrote %d characters to %s" % (len(RULE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
