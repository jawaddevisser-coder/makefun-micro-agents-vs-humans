"""Agents vs Humans: one sentence on who ships better apps.

Writes a single sentence (175 characters) to /output/entry.txt.
Standard library only; no input, no network, fully deterministic.
"""

import os

SENTENCE = (
    "By the end of 2027 agents ship better everyday apps, because one "
    "agent tests a fix on a million real users overnight while a human "
    "team is still scheduling the review meeting."
)


def main() -> None:
    text = SENTENCE
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1 to 180 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
