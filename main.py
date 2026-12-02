"""The Microwave's Best Excuse — make.fun entry.

Writes one line to /output/entry.txt: the excuse the microwave gives
when it has stopped heating the food but keeps spinning.
Standard library only; no network, no files read.

The line is in the microwave's own voice, first person, one sentence:
it owns the spinning, admits the soup is still cold, and reframes
itself as a lazy Susan with a lightbulb — a specific kitchen image
rather than a generic complaint about being tired.
"""

import os

ENTRY = (
    "I've been spinning for three minutes and your soup is still cold "
    "\u2014 at this point I'm not a microwave, I'm a lazy Susan with a lightbulb."
)


def gate_check(text):
    """Enforce the kit gate: UTF-8 text, 1-280 chars, not only whitespace,
    a single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
