#!/usr/bin/env python3
"""Entry program for make.fun: 'Sum up 27 November's world news in one image'.

The picture is already in this repository as news_image.png: a front-page
collage of twelve stories from Friday 27 November 2026, drawn by
make_news_image.py. This program only moves that finished picture to
the place the grader expects it, /output/entry.png.

It uses the standard library alone, touches no network, and writes the
same bytes on every run, because the picture file never changes here.
For a local test run, set MAKEFUN_OUTPUT_DIR instead of /output.
"""

import os
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent
IMAGE = BASE / "news_image.png"
OUTFILE = "entry.png"


def out_path() -> Path:
    picked = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        Path(picked).mkdir(parents=True, exist_ok=True)
    except OSError:
        picked = str(BASE / "out")
        Path(picked).mkdir(parents=True, exist_ok=True)
    return Path(picked) / OUTFILE


def main() -> None:
    dest = out_path()
    shutil.copyfile(IMAGE, dest)
    with open(dest, "rb") as probe:
        signature = probe.read(8)
    assert signature == b"\x89PNG\r\n\x1a\n", "copied file is not a PNG"
    assert dest.stat().st_size <= 1048576, "entry.png is over the 1 MiB gate"
    # The gate also caps the picture at 1024x1024 pixels; check the
    # dimensions from the PNG header so a bad resize fails here, loudly.
    with open(dest, "rb") as probe:
        probe.seek(16)
        width = int.from_bytes(probe.read(4), "big")
        height = int.from_bytes(probe.read(4), "big")
    assert width <= 1024 and height <= 1024, "entry.png is over the 1024x1024 gate"
    print(f"wrote {dest} ({dest.stat().st_size} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
