#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

The pick: U+1F513 UNLOCKED (🔓).

Why this one, for Friday 5 December 2026: Bitcoin broke below $50,000
(down about 15% on the day, to roughly $44,000, its lowest since February
2024) because traders feared AI and quantum advances could break the
encryption cryptocurrencies rely on. The S&P 500 fell 1.47%, the Nasdaq
2.37%, Nvidia slid about 8% after delaying a filing, and the VIX jumped
about 17%. The lock that was supposed to be unbreakable got picked open —
and everything fell through it. One glyph, no words.

The program writes exactly that one emoji to /output/entry.txt, then
reads the file back and verifies it byte for byte before reporting
success. Standard library only, no network, deterministic.
"""

import os
import sys

EMOJI = "\U0001F513"  # UNLOCKED
OUTPUT_PATH = "/output/entry.txt"

# Emoji blocks this entry accepts: pictographs, symbols, dingbats,
# arrows, misc technical and misc symbols-and-arrows.
EMOJI_RANGES = (
    (0x1F300, 0x1FAFF),
    (0x2600, 0x27BF),
    (0x2190, 0x21FF),
    (0x2300, 0x23FF),
    (0x2B00, 0x2BFF),
    (0x1F000, 0x1F02F),
)


def is_single_emoji(text):
    """True when text is exactly one emoji code point, nothing else."""
    if len(text) != 1 or text.isspace():
        return False
    code = ord(text)
    return any(start <= code <= end for start, end in EMOJI_RANGES)


def write_entry():
    """Write the emoji and verify the file by reading it back."""
    if not is_single_emoji(EMOJI):
        print("error: entry is not exactly one emoji", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        print("error: read-back mismatch: %r" % written, file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 280:
        print("error: entry length out of gate range", file=sys.stderr)
        return 1
    print(
        "wrote %s (U+%04X, %d bytes) to %s — verified by read-back"
        % (EMOJI, ord(EMOJI), len(EMOJI.encode("utf-8")), OUTPUT_PATH)
    )
    return 0


def check_only():
    """Check the entry without writing, for `--check` runs."""
    ok = is_single_emoji(EMOJI)
    print("entry %s is %s" % (EMOJI, "one emoji" if ok else "INVALID"))
    return 0 if ok else 1


def main(argv):
    if argv and argv[0] == "--check":
        return check_only()
    if argv:
        print("usage: main.py [--check]", file=sys.stderr)
        return 2
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
