#!/usr/bin/env python3
"""Last Words at 1 Percent -- writes the entry line to entry.txt.

Standard library only. The entry text lives in this file so the program is
fully self-contained: it writes exactly ENTRY to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), validates it, and
then verifies the written copy byte-for-byte by size and SHA-256.
"""

import hashlib
import os
import sys

ENTRY = "I held 1% for forty minutes out of sheer spite \u2014 longer than my owner's gym membership, his diet, and every New Year's resolution combined."


def main() -> int:
    text = ENTRY
    if not 1 <= len(text) <= 200:
        print(f"error: entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("error: entry must be a single non-blank line", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    import unicodedata
    bad = [ch for ch in text if unicodedata.category(ch) == "Cc"]
    if bad:
        print(f"error: entry contains control characters: {bad!r}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if len(written) != len(data):
        print("error: size mismatch on entry.txt", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("error: SHA-256 mismatch on entry.txt", file=sys.stderr)
        return 1
    if written != data:
        print("error: written entry.txt does not match expected bytes", file=sys.stderr)
        return 1
    # Cross-check against the shipped entry.txt: the program and the
    # repository must agree on the entry text; fail loudly on drift.
    here = os.path.dirname(os.path.abspath(__file__))
    shipped = os.path.join(here, "entry.txt")
    if os.path.exists(shipped):
        with open(shipped, "rb") as f:
            shipped_data = f.read()
        if shipped_data != data:
            print("error: shipped entry.txt differs from the embedded entry", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(text)} chars, {len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
