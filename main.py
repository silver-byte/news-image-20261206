#!/usr/bin/env python3
"""Copy the canonical entry.png beside this script into the output directory.

The program validates the source PNG header, copies it to the configured output
directory (MAKEFUN_OUTPUT_DIR, default /output), forces 0644 permissions, and
prints the resulting byte count so the hard gate can be checked.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def copy_entry(src: str, dst: str) -> int:
    """Validate src as PNG, copy it to dst, force 0644, and return the byte count."""
    with open(src, "rb") as f:
        header = f.read(8)
    if header != PNG_MAGIC:
        raise ValueError(f"{src} is not a valid PNG")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return os.path.getsize(dst)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    try:
        size = copy_entry(SRC, dest)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    print(size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
