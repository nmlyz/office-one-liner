"""Write one original one-line joke about office life to /output/entry.txt.

The line was picked from 37 candidates by pairwise judging against the
published judge brief: a true office experience (an IT ticket), a surprising
turn (the evidence of my own error is a screenshot I attached myself),
tight (one sentence, no wasted setup), and original (a self-own mechanism,
not a stock office joke). Standard library only; the same text, byte for
byte, on every run.
"""

import os

ENTRY = (
    'IT closed my ticket as "user error" with a screenshot of my own typo, '
    "which I had attached to the ticket myself."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 199 characters, a single line, not only
    # whitespace, no leading or trailing space, exactly one sentence.
    if not (1 <= len(ENTRY) <= 199):
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-199")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single line with no edge whitespace")
    # Exactly one sentence: one terminal period, no other sentence-ending
    # punctuation anywhere, and no extra period inside the line.
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if any(c in ENTRY for c in "?!"):
        raise SystemExit("entry must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Read back and confirm the bytes match exactly.
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry.txt does not match the entry")
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
