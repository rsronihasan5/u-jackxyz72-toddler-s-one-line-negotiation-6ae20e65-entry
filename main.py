"""Entry for make.fun bounty: Toddler's One-Line Negotiation.

Writes one line of text to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only. The output directory is created if needed and is
never removed; only entry.txt inside it is written.
"""

import os
import sys

ENTRY_TEXT = "I can't eat the peas, Mama — they keep rolling away 'cause they don't want to be eated either."
MAX_CHARS = 120


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= MAX_CHARS) or chr(10) in text or not text.strip():
        print("entry text fails the character gate", file=sys.stderr)
        return 1
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline=chr(10)) as fh:
        fh.write(text + chr(10))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
