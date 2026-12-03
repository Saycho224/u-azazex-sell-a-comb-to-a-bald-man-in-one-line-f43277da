#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Reads the single sales line from entry.txt next to this file and writes it
unchanged to /output/entry.txt (or the directory given as argv[1]).
The gate requires 1-199 UTF-8 characters, so the line is validated and its
SHA-256 is checked after the copy to prove the output is byte-identical.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / ENTRY_NAME
    text = source.read_text(encoding="utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        os.environ.get("OUTPUT_DIR", "/output")
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / ENTRY_NAME
    target.write_text(text, encoding="utf-8")
    written = target.read_bytes()
    if hashlib.sha256(written).hexdigest() != digest:
        print("sha256 mismatch after copy", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
