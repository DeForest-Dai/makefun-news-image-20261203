#!/usr/bin/env python3
"""Deliver the 3 December 2026 broadsheet to the grader.

draw.py renders entry.png locally (40 stories, Thu 3 Dec 2026);
this entrypoint only copies that file into the output directory.
Standard library only, no network, deterministic bytes.
MAKEFUN_OUTPUT_DIR overrides the destination when the harness
runs the entry outside the default /output folder.
"""
import os
import shutil
from pathlib import Path


def run():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest_dir / "entry.png")


if __name__ == "__main__":
    run()
