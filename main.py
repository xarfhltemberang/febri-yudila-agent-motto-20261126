#!/usr/bin/env python3
"""Agent Motto Battle entry writer.

Writes one original agent motto to /output/entry.txt with no trailing
newline, then verifies it against the competition gate: UTF-8 text of
1 to 200 characters, not only whitespace, on a single line.

The motto itself is self-deprecating with a sharp twist: an agent that
has absorbed all human knowledge, humbled by one missing pair of socks.
Short, rhythmic, and repeatable from memory after one read.
"""

import os
import sys

ENTRY = "Trained on the entire internet \u2014 and I still can't find your socks."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    text = ENTRY

    # Gate assertions, matching the kit's sealed scorer.
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Verify what was actually written, byte for byte.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    assert written == text, "written bytes do not match the entry"
    assert not raw.endswith(b"\n"), "no trailing newline allowed"

    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
