import os
from pathlib import Path


ENTRY = (
    "Day 3 of my 5-minute fix: "
    "I have rewritten the auth layer, migrated the database, "
    "and taught the cache humility. "
    "The original bug? A typo. It's still there. It's load-bearing now."
)

assert 1 <= len(ENTRY) <= 280, "Entry must contain 1–280 characters"
assert not any(
    separator in ENTRY for separator in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"
), "Entry must be a single line"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
# Write exact UTF-8 bytes, including one LF, without newline translation.
(output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))
