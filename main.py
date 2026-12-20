#!/usr/bin/env python3
"""Write one funny sentence about a complete Wi-Fi outage.

The entry is deterministic: every run writes exactly the same
single sentence, followed by one trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR.
"""

import os
import sys
from pathlib import Path


SENTENCE = (
    "When the Wi-Fi dies completely, I will promote the router to "
    "modern sculpture, dust off a paperback, and bravely rediscover "
    "boredom like it is a vintage hobby."
)

MAX_CHARS = 240
MIN_CHARS = 1


def validate(sentence: str) -> None:
    """Enforce the one-line, 1-240 character gate before writing."""
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        raise ValueError(
            f"sentence must be {MIN_CHARS}-{MAX_CHARS} chars, "
            f"got {len(sentence)}"
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if sentence.strip() != sentence:
        raise ValueError("sentence must not have surrounding whitespace")
    # Exactly one sentence: a single terminal full stop, and no
    # other sentence-ending punctuation anywhere in the text.
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a full stop")
    body = sentence[:-1]
    for mark in (".", "!", "?"):
        if mark in body:
            raise ValueError("sentence must be exactly one sentence")


def output_dir() -> Path:
    """Return the output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    validate(SENTENCE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    payload = SENTENCE + "\n"
    target.write_text(payload, encoding="utf-8")

    # Read back and verify byte-for-byte so a silent short write
    # or encoding surprise cannot pass unnoticed.
    written = target.read_text(encoding="utf-8")
    if written != payload:
        raise RuntimeError("read-back mismatch for entry.txt")
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != SENTENCE:
        raise RuntimeError("entry.txt must contain exactly one line")

    # Final sanity check on the exact bytes on disk: one line,
    # one trailing newline, nothing else.
    raw = target.read_bytes()
    if raw != payload.encode("utf-8") or not raw.endswith(b"\n"):
        raise RuntimeError("entry.txt bytes do not match the payload")

    print(f"wrote {target} ({len(SENTENCE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
