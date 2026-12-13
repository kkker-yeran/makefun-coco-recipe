#!/usr/bin/env python3
"""Write the Coco-inspired perfume recipe entry to /output/entry.txt."""

import argparse
import os
import sys

ENTRY = "Coco-inspired (10 ml, ~18%): 6 drops bergamot, 4 drops Sicilian orange, 3 drops jasmine absolute, 2 drops rose absolute, 2 drops lychee accord, 3 drops patchouli, 2 drops vetiver, 2 drops vanilla, 2 drops white musk; top up with perfumer's alcohol to 10 ml. Add base, heart, then citrus; shake, rest dark 3 weeks, shake weekly, patch-test 24 h before wearing. Flammable: mix ventilated, away from flame, store cool and dark."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > 2000:
        raise ValueError("entry must be at most 2000 characters")
    return text


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry to a text file.")
    parser.add_argument("--output", default=DEFAULT_OUTPUT_PATH,
                        help="output path (default: %(default)s)")
    args = parser.parse_args(argv)
    try:
        entry = validate_entry(ENTRY)
        write_entry(args.output, entry)
    except (ValueError, OSError) as exc:
        print(f"error: failed to produce entry: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(entry)} characters ({len(entry.encode('utf-8'))} bytes) to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
