#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261125.

The bounty asks for one image that sums up a whole day of
world news, and the image itself is the entry: entry.png,
committed in the root of this repository next to this file.
What this program does is deliver it. It copies entry.png to
/output/entry.png, byte for byte, so the judges receive
exactly the picture that was composed for 25 November 2026.

Two small safeguards are built in. Before copying, the
program checks that the source really is a PNG of the
expected size, so a truncated or swapped file fails loudly
instead of being submitted silently. After copying, it
prints the destination and the byte count, and verifies the
copy's size matches the source. The standard library is all
it uses; there is no network access and no randomness, so
every run produces the identical output file.

If /output cannot be created, for example on a developer
machine without permission, the program falls back to
./output/entry.png under the current directory. The
ENTRY_OUTPUT_PATH environment variable overrides the
destination for local testing, and the printed sha256
prefix lets a human confirm at a glance that the delivered
file is the composed image and not a placeholder.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "entry.png")
EXPECTED_BYTES = 1_113_337
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def looks_like_the_entry(path: str) -> bool:
    """Check the source is a PNG of exactly the expected size."""
    if os.path.getsize(path) != EXPECTED_BYTES:
        return False
    with open(path, "rb") as handle:
        return handle.read(8) == PNG_SIGNATURE


def choose_destination() -> str:
    """Return the output path, falling back if /output is unusable."""
    wanted = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.png")
    try:
        os.makedirs(os.path.dirname(wanted), exist_ok=True)
        return wanted
    except PermissionError:
        fallback = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        return fallback


def deliver_image() -> str:
    """Copy the entry image to the destination and verify the copy."""
    if not looks_like_the_entry(SOURCE_PATH):
        raise SystemExit("entry.png is missing or is not the expected image")
    dest = choose_destination()
    shutil.copyfile(SOURCE_PATH, dest)
    if os.path.getsize(dest) != EXPECTED_BYTES:
        raise SystemExit("the copy does not match the source size")
    return dest


def main() -> int:
    dest = deliver_image()
    digest = hashlib.sha256(open(dest, "rb").read()).hexdigest()
    print(f"Wrote {dest} ({EXPECTED_BYTES} bytes, sha256 {digest[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
