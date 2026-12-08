#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam -- a four-line game pitch, written by a program.

The pitch is an original game idea ("The Understudy"): every night a
different actor quits and the understudy who never rehearsed must save the
show by improvising the lead role live. Each run deals a new play, a new
role and a new audience, and the player's best lines join a permanent
repertoire -- so no two performances ever play the same.

The program writes exactly four lines to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output) and validates the gate before writing: UTF-8 text,
1 to 800 characters, at most 120 words, four non-empty lines.
Python 3.13 standard library only. Deterministic: no clock, no random,
no network, no input files.
"""

import os
import sys

PITCH_LINES = [
    "Name: The Understudy",
    "Hook: Every night a different actor quits, and you -- the understudy who never rehearsed -- must save the show by improvising the lead role live.",
    "Core loop: The curtain rises, you draw your role card and your first line appears; you pick each next line from three risky options while the audience mood meter swings with every choice.",
    "Why replay: Every run deals a new play, a new role, and a new audience -- a heckling crowd, a weeping widow, a talent scout -- so no two performances ever play the same, and your best lines join your permanent repertoire.",
]

MAX_CHARS = 800
MAX_WORDS = 120


LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def build_entry() -> str:
    """Assemble the four-line pitch and check it against the gate."""
    text = "\n".join(PITCH_LINES) + "\n"
    lines = [line for line in text.split("\n") if line.strip()]
    if len(lines) != 4:
        raise ValueError(f"expected exactly 4 non-empty lines, got {len(lines)}")
    for line, label in zip(lines, LABELS):
        if not line.startswith(label):
            raise ValueError(f"line {label!r} missing: {line[:40]!r}")
    chars = len(text.rstrip("\n"))
    words = len(text.split())
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, gate needs 1-{MAX_CHARS}")
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, gate allows at most {MAX_WORDS}")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = build_entry()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {path}: {len(text.rstrip())} characters, "
          f"{len(text.split())} words, 4 lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
