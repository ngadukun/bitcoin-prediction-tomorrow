"""Bitcoin price prediction for the close of 6 December 2026 (UTC).

Prints the entry text to stdout and writes the exact same bytes to
entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to an output/
directory next to this script), so the judge's /output/entry.txt
matches the printed entry byte for byte.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Bitcoin closes 6 December 2026 at $55,250. "
    "The 3 December flush toward $51,000 was panic selling on extreme fear, "
    "not a broken market; dip buyers under $54,000 should drive a relief "
    "bounce to the $55,000 shelf, while ETF outflows cap any run past $57,000."
)


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "output"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280 chars", file=sys.stderr)
        return 1
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    (out_dir / "entry.txt").write_bytes(data)
    # Write stdout as bytes too, so the printed entry is byte-identical
    # to entry.txt apart from the single trailing newline.
    sys.stdout.buffer.write(data + b"\n")
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
