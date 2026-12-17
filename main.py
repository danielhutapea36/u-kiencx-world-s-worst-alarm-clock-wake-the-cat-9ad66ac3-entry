#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

Deterministic entry program for make.fun bounty
u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.

The gate requires /output/entry.png to be a whole PNG or JPEG, at most
1 MiB (1,048,576 bytes) and 1024 by 1024 pixels. This program copies the
bundled image byte-identically to that path, so every run produces the
exact same output file.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.jpg")
OUTPUT = "/output/entry.png"

EXPECTED_SHA256 = "1b792524dff16e813c9c9222d2939d9ee5fc10bc16d3376ab06f268182f94245"
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def jpeg_dimensions(data: bytes) -> tuple:
    """Parse width/height from a JPEG's SOF marker using only stdlib."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (missing SOI marker)")
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG marker stream")
        marker = data[pos + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/SOF1/SOF2
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("no SOF marker found in JPEG")


def main() -> int:
    with open(SOURCE, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"ERROR: source image sha256 mismatch: {digest}", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"ERROR: image is {len(data)} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    try:
        width, height = jpeg_dimensions(data)
    except ValueError as exc:
        print(f"ERROR: invalid JPEG: {exc}", file=sys.stderr)
        return 1
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"ERROR: image is {width}x{height}, gate requires 1024x1024",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "wb") as f:
        f.write(data)
    print(f"wrote {OUTPUT}: {len(data)} bytes, {width}x{height} "
          f"sha256={digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
