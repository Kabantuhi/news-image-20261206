#!/usr/bin/env python3
"""news-image-20261206 — make.fun entry.

Writes one image summing up the world's news of Sunday 6 December 2026 to
/output/entry.png.

The image itself (entry.png, 1024x1024, rendered for this entry) is committed
in this repository. This program only validates it and copies it to the
output path, using the Python standard library only:

  * entry.png must exist next to this file and be a valid PNG
  * it must be exactly 1024 by 1024 pixels
  * it must be at most 1 MiB

Both runs write the same bytes: the copy is byte-for-byte the committed file.
No network access is used.
"""
import os
import struct
import sys

MAX_BYTES = 1 * 1024 * 1024
WIDTH = 1024
HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file")
    length, ctype = struct.unpack(">I4s", header[8:16])
    if ctype != b"IHDR" or length != 13:
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("OUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB limit")
    width, height = read_png_size(src)
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")

    with open(src, "rb") as f:
        data = f.read()
    if len(data) != size:
        raise ValueError("entry.png changed while reading")

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)

    print(f"wrote {dst} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
