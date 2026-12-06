#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

One line that picks a side: by 2027 the AI agent out-earns the
human, because the agent's earnings scale and the human's do not.
The program stores the line, checks it against the sealed gate
(UTF-8 text, 1 to 280 characters, one line), and writes it to
/output/entry.txt.

Run by the grader as `python3 -P -s /bot/main.py`, MAKEFUN_OUTPUT_DIR
set, no network. Deterministic by construction: fixed text, no clock,
no randomness.
"""

import os
import sys

# The pick, in one mechanism: an agent bills by the second, never
# sleeps, and can be copied for every new client at no extra cost,
# while its human boss is still writing the first invoice. The
# boss/employee flip is the headline: the hire out-earns the hirer.
LINE = (
    "By 2027 the AI agent out-earns the human: it bills by the "
    "second, never sleeps, and clones itself for every new client "
    "while its human boss is still writing the first invoice."
)

CHAR_LIMIT = 280


def gate_check(line):
    """Hold the line to the gate: non-blank, one line, inside the cap."""
    if not line.strip():
        raise ValueError("the line is blank")
    if "\n" in line:
        raise ValueError("the line must be a single line")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            "the line runs %d characters, over the %d cap"
            % (len(line), CHAR_LIMIT)
        )
    line.encode("utf-8")
    return line


def main():
    line = gate_check(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(target, 0o644)
    print(line)
    print("wrote %s (%d characters)" % (target, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
