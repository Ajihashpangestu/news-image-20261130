#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261130.

Copies the prepared broadsheet image (entry.png) to /output/entry.png.
Standard library only, no network. The PNG is validated against the
competition limits (whole PNG, at most 1024x1024 px, at most 1 MiB)
before copying, so both grader runs write identical bytes.
"""
import hashlib
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_DIMENSION = 1024


def validate_png(path):
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        return False
    with open(path, "rb") as fh:
        header = fh.read(24)
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        return False
    if header[12:16] != b"IHDR" or tail[4:8] != b"IEND":
        return False
    width, height = struct.unpack(">II", header[16:24])
    return 0 < width <= MAX_DIMENSION and 0 < height <= MAX_DIMENSION


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not validate_png(src):
        return 1
    os.makedirs("/output", exist_ok=True)
    dst = os.path.join("/output", "entry.png")
    shutil.copyfile(src, dst)
    if sha256_of(dst) != sha256_of(src):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
