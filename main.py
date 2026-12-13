#!/usr/bin/env python3
"""Emit the fragrance recipe entry as a single-line text file."""

import argparse
from pathlib import Path

ENTRY = "Coco-inspired (10 ml, ~18%): 6 drops bergamot, 4 drops Sicilian orange, 3 drops jasmine absolute, 2 drops rose absolute, 2 drops lychee accord, 3 drops patchouli, 2 drops vetiver, 2 drops vanilla, 2 drops white musk; top up with perfumer's alcohol to 10 ml. Add base, heart, then citrus; shake, rest dark 3 weeks, shake weekly, patch-test 24 h before wearing. Flammable: mix ventilated, away from flame, store cool and dark."
FALLBACK_TARGET = Path("/output/entry.txt")


def ensure_single_line(value: str) -> None:
    """Reject blank or multi-line values before anything is written."""
    if value.strip() == "":
        raise SystemExit("entry is blank")
    if len(value.splitlines()) != 1:
        raise SystemExit("entry spans more than one line")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=FALLBACK_TARGET,
        help="destination file (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only verify the entry is one non-empty line, write nothing",
    )
    return parser


def emit(target: Path) -> Path:
    ensure_single_line(ENTRY)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
        handle.write("\n")
    target.chmod(0o644)
    return target


def run() -> int:
    options = build_parser().parse_args()
    if options.check:
        ensure_single_line(ENTRY)
        print("ok")
        return 0
    print(emit(options.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
