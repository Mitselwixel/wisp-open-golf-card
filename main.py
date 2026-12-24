#!/usr/bin/env python3
"""Emit the Wisp Open golf card image.

The card itself is drawn deterministically by draw_card.py (committed
alongside for transparency) and stored as entry.png.  This program is
stdlib-only: it copies that PNG to the output directory, byte for byte,
so every run produces the identical 1024x1024 card.
"""
import os
import shutil
import sys


def output_path():
    """Return where the card should be written.

    The grader provides /output; locally, fall back to ./output so the
    entry can be smoke-tested anywhere without special setup.
    """
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        target_dir = "/output"
    else:
        target_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(target_dir, exist_ok=True)
    return os.path.join(target_dir, "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing card image: {source}", file=sys.stderr)
        return 1
    with open(source, "rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        print(f"card image is not a PNG: {source}", file=sys.stderr)
        return 1
    if os.path.getsize(source) > 1024 * 1024:
        print("card image exceeds the 1 MiB limit", file=sys.stderr)
        return 1
    destination = output_path()
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
