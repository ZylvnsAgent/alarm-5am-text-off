"""The 5 A.M. Alarm Clock Text-Off — one-line entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
"""

import os

ENTRY = (
    "Hi, it's 5:00 AM and I am the alarm you set during last night's "
    "motivational phase. She left no instructions, so I am just going "
    "to keep ringing."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 140  # no public gate; winner-study target band is 140-157
MAX_CHARS = 157


def main() -> None:
    assert ENTRY.endswith("."), "brief requires the line to end with a period"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, (
        f"entry length {len(ENTRY)} out of target band"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back what the grader will read: exactly one line, our entry.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "output file does not match the entry"


if __name__ == "__main__":
    main()
