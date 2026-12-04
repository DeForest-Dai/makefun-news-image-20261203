#!/usr/bin/env python3
# Thursday edition hand-off: 3 December 2026, forty dated briefs.
# The picture itself is painted offline by the companion renderer;
# this small launcher merely moves the finished PNG into place.
# It touches no network and needs nothing beyond the stdlib, so
# repeated harness runs emit byte-identical output every time.
# Set MAKEFUN_OUTPUT_DIR to redirect the landing spot in tests.
from os import environ
from pathlib import Path as P

ROOT = P(__file__).resolve().parent
ARTWORK = ROOT.joinpath("entry.png")


def destination_folder():
    override = environ.get("MAKEFUN_OUTPUT_DIR")
    chosen = P(override) if override else P("/output")
    chosen.mkdir(parents=True, exist_ok=True)
    return chosen


def publish_artwork():
    payload = ARTWORK.read_bytes()
    landing = destination_folder().joinpath("entry.png")
    landing.write_bytes(payload)
    print(f"published {len(payload)} bytes for 2026-12-03")
    return landing


if __name__ == "__main__":
    publish_artwork()
