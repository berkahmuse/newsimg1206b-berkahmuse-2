#!/usr/bin/env python3
"""Write the Sunday 6 December 2026 news page to the output directory.

The page itself is drawn by build_image.py (Pillow, build time) and shipped
as entry.png so the grader needs nothing beyond the standard library.
"""
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576


def main() -> None:
    data = SOURCE.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    # IHDR width/height sit at bytes 16..24 of every PNG.
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit(f"entry.png is {width}x{height}, over the 1024 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out_dir / "entry.png")
    print(f"wrote {out_dir / 'entry.png'} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
