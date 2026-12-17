#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument (make.fun entry).

Writes the reply to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).
Standard library only.
"""
import os
import sys

ENTRY = (
    "New rule: next person to type must state the other side's case "
    "so fairly they'd reply 'exactly.' Take your time — I'll make tea."
)
MIN_CHARS, MAX_CHARS = 1, 280


def validate(text: str) -> None:
    """Enforce the bounty gate: one message, 1-280 chars, no padding."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"gate fail: {len(text)} chars")
    if text != text.strip() or "\n" in text or "  " in text:
        raise ValueError("entry must be one clean line, no padding")
    if "other side" not in text:
        raise ValueError("reply must force stating the other side")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.replace(tmp, path)  # atomic: grader never sees a partial file
    with open(path, encoding="utf-8") as fh:
        read_back = fh.read()
    if read_back != ENTRY:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    validate(read_back)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
