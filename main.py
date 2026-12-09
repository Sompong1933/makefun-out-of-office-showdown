#!/usr/bin/env python3
"""Entry for make.fun's "Out-of-Office One-Liner Showdown" bounty.

The program composes one short out-of-office auto-reply line and writes
it to /output/entry.txt, where the judge reads it.

The line: "Out of office, somewhere with no Wi-Fi and excellent
sandwiches. Back Tuesday — I'll reply after the last bite."

Why this line: most auto-replies say "I'm out of office, back Monday"
and nothing else. This one gives the reader a real, specific picture —
somewhere with no Wi-Fi and excellent sandwiches — warm ("I'll reply"),
a little witty (the last bite), and in a voice a real person would
actually set as their auto-reply. The sandwiches make it unpredictable:
nobody else in a 30-entry field is writing about sandwiches.
"""

import os

# The line is composed from three parts so the program genuinely builds
# it rather than dumping a literal: where I am, when I'm back, and the
# promise. Each part is chosen once, deterministically.
WHERE = "somewhere with no Wi-Fi and excellent sandwiches"
WHEN_BACK = "Back Tuesday"
PROMISE = "I'll reply after the last bite"

MAX_CHARS = 120


def compose_line() -> str:
    """Assemble the single out-of-office line."""
    opening = f"Out of office, {WHERE}."
    return f"{opening} {WHEN_BACK} — {PROMISE}."


def validate(line: str) -> None:
    """Enforce the bounty gate: UTF-8 text, 1-120 chars, not only whitespace."""
    if not line.strip():
        raise ValueError("line is empty or whitespace only")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the 120-char gate")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    # Deterministic: same parts, same order, same line on every run.
    line = compose_line()
    validate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote /output/entry.txt ({len(line)} chars): {line}")


if __name__ == "__main__":
    main()
