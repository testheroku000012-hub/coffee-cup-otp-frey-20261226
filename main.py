#!/usr/bin/env python3
"""Empty Coffee Cup: the mug texts a refill OTP at 3 PM.

Writes one text of at most 160 characters to /output/entry.txt.
"""
import pathlib

DEST = pathlib.Path("/output/entry.txt")
TEXT = (
    "Kode verifikasi refill: 1500. Jangan bagikan kode ini ke siapa pun, "
    "termasuk barista. — mug kosongmu, 15.00"
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"text must be 1-160 characters, got {len(TEXT)}")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(TEXT, encoding="utf-8")
    written = DEST.read_text(encoding="utf-8")
    if written != TEXT or not written.strip():
        raise ValueError("entry.txt round-trip check failed")


if __name__ == "__main__":
    main()
