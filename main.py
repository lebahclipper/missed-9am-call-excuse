"""One-line excuse for missing the 9 AM call.

Writes a single believable, funny line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, falling back to /output).
"""

import os

# Candidates considered (all <= 120 chars); the winner is the most
# relatable sting: present, prepared, and talking to nobody.
CANDIDATES = [
    "My toddler hid my phone in the freezer; I found it at 9:12, "
    "beautifully preserved and still ringing.",
    "Sorry, my cat sat on my laptop at 8:59 and joined a different "
    "meeting, where she is now in charge.",
    "Sorry — I was on the 9am call, muted, giving my full update "
    "to a frozen screen for nine full minutes.",
]

# Tightened winner: "nine full minutes" lands the punch harder and
# the line stays comfortably inside the 120-character gate.
ENTRY = CANDIDATES[-1].strip()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
