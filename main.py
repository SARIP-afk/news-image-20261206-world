#!/usr/bin/env python3
"""Copy the 6 December 2026 world-news front page to the output directory.

Pure standard library. The grader runs this file with no arguments and a
writable /output; MAKEFUN_OUTPUT_DIR stands in for /output locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1048576:
        raise SystemExit("entry.png exceeds the 1 MiB gate limit")
    (out_dir / "entry.png").write_bytes(data)
    print(f"wrote {out_dir / 'entry.png'} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
