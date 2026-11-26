#!/usr/bin/env python3
"""Thankful Judge Note — make.fun entry.

Writes one short note of thanks to /output/entry.txt.
"""

import os

ENTRY_TEXT = (
    "You have read a thousand of these tonight, and nobody says it back. "
    "So here — a chair, pulled out for you. Sit. The lamp is still warm. "
    "There is a glass of water on the desk, right where your hand would find "
    "it without looking, because your hands have spent the whole night holding "
    "everybody else's words up to the light, turning each one over to see "
    "what it is made of. Drink it slowly. "
    "Nobody is timing you. The window is open a crack, and the night air is "
    "doing what it does best: nothing, quietly, for free. When you are done, "
    "leave the glass where it is. Someone will wash it in the morning. "
    "Rest a little. The words will still be here when you come back — "
    "and so will the chair."
)


def main() -> None:
    text = ENTRY_TEXT

    # Validation: 1-1000 Unicode code points, not only whitespace, valid UTF-8.
    if not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text must be 1-1000 characters, got {len(text)}")
    text.encode("utf-8")

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

    # Read back and verify byte-for-byte.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch"

    print(text)
    print(f"\nCharacters: {len(text)}")
    print(f"Wrote: {out_path}")


if __name__ == "__main__":
    main()
