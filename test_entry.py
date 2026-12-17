#!/usr/bin/env python3
"""Local checks for the alarm-clock-vs-cat image entry (stdlib only).

- main.py runs cleanly and writes /output/entry.png
- output is byte-identical across 3 runs (determinism)
- output exists, is a valid JPEG, 1024x1024, at most 1 MiB
- output sha256 matches the bundled image.jpg
"""

import hashlib
import os
import struct
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = "/output/entry.png"
EXPECTED_SHA256 = "1b792524dff16e813c9c9222d2939d9ee5fc10bc16d3376ab06f268182f94245"
MAX_BYTES = 1_048_576


def jpeg_dimensions(data: bytes) -> tuple:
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
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("no SOF marker found in JPEG")


def run_main():
    result = subprocess.run(
        [sys.executable, os.path.join(HERE, "main.py")],
        capture_output=True, text=True, timeout=60,
    )
    assert result.returncode == 0, f"main.py failed: {result.stderr}"
    with open(OUTPUT, "rb") as f:
        return f.read()


class TestEntry(unittest.TestCase):
    def test_output_exists_and_matches_source(self):
        data = run_main()
        self.assertTrue(os.path.exists(OUTPUT))
        self.assertEqual(
            hashlib.sha256(data).hexdigest(), EXPECTED_SHA256,
            "output sha256 does not match bundled image.jpg",
        )

    def test_determinism_three_runs(self):
        digests = []
        for _ in range(3):
            digests.append(hashlib.sha256(run_main()).hexdigest())
        self.assertEqual(len(set(digests)), 1,
                         f"output differs across runs: {digests}")

    def test_valid_jpeg_dimensions_and_size(self):
        data = run_main()
        self.assertLessEqual(len(data), MAX_BYTES,
                             f"output {len(data)} bytes exceeds 1 MiB gate")
        width, height = jpeg_dimensions(data)
        self.assertEqual((width, height), (1024, 1024),
                         f"output is {width}x{height}, gate needs 1024x1024")
        self.assertTrue(data.endswith(b"\xff\xd9"),
                        "JPEG missing EOI marker (truncated file)")


if __name__ == "__main__":
    unittest.main(verbosity=2)
