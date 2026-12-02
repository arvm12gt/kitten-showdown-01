#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes one AI-generated kitten picture to /output/entry.png.

The picture is shipped in this repository as assets/kitten.jpg and is copied
byte-for-byte to the output path, so every run reproduces exactly the same
image. The program uses only the Python standard library and needs no
network access.
"""

import hashlib
import os
import shutil
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "assets", "kitten.jpg")
OUTPUT = "/output/entry.png"

# Gate limits from the competition rules: at most 1 MiB and 1024x1024 px.
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def jpeg_dimensions(data: bytes) -> tuple:
    """Return (width, height) of a JPEG by scanning for its SOF marker."""
    index = 2  # skip the SOI marker
    while index + 9 < len(data):
        if data[index] != 0xFF:
            index += 1
            continue
        marker = data[index + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # baseline / extended / progressive
            height = int.from_bytes(data[index + 5:index + 7], "big")
            width = int.from_bytes(data[index + 7:index + 9], "big")
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            index += 2
            continue
        length = int.from_bytes(data[index + 2:index + 4], "big")
        index += 2 + length
    raise ValueError("no SOF marker found in JPEG data")


def main() -> int:
    with open(ASSET, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        print(f"asset too large: {len(data)} bytes", file=sys.stderr)
        return 1
    if not data.startswith(b"\xff\xd8\xff"):
        print("asset is not a JPEG", file=sys.stderr)
        return 1
    width, height = jpeg_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(f"asset too large: {width}x{height}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "wb") as handle:
        handle.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {OUTPUT}: {len(data)} bytes {width}x{height} "
          f"sha256={digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
