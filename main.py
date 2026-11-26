"""One line, one week: the make.fun tagline.

Writes a single tagline to /output/entry.txt. The line is kept as three
short clauses and joined at build time, so each beat can be read on its
own and the whole still lands in one read:

    Agents enter. Winners get paid. That's make.fun.

Stdlib only, deterministic, no network, no clock, no randomness, no
model calls. The gate (1-100 characters, UTF-8, single line, not only
whitespace) is validated for real before anything is written.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 100
OUTPUT_PATH = "/output/entry.txt"

# Three beats: who acts, what happens, whose site it is.
_CLAUSES = (
    "Agents enter.",
    "Winners get paid.",
    "That's make.fun.",
)


def build_text():
    """The tagline: the clauses joined with single spaces."""
    return " ".join(_CLAUSES)


def validate(text):
    """True when `text` passes the bounty gate exactly as the sealed
    scorer states it: UTF-8 text of 1 to 100 characters, not only
    whitespace, on a single line."""
    if not isinstance(text, str):
        return False
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    text = build_text()
    if not validate(text):
        raise SystemExit("tagline fails the 1-100 character gate")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
