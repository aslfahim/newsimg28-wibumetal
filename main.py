#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261128 (@wibumetal).

Stdlib only: the grader runs `python3 -P -s /bot/main.py` in a bare
python3.13 image with no third-party packages, so this file imports nothing
beyond the standard library. It copies the pre-rendered entry.png (produced
by gen_image.py, a PIL renderer that the grader never runs) into
$MAKEFUN_OUTPUT_DIR, after verifying the PNG magic bytes, the exact
1024x1024 dimensions from the IHDR chunk, and the <=1 MiB size limit.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(src):
        return fail("entry.png not found next to main.py")

    with open(src, "rb") as fh:
        data = fh.read()

    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if not data.startswith(PNG_MAGIC):
        return fail("entry.png does not start with PNG magic bytes")
    if len(data) < 33:
        return fail("entry.png is too short to hold an IHDR chunk")
    if not data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82"):
        return fail("entry.png is missing its IEND trailer chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return fail(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes, %dx%d)" % (dst, len(data), width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
