#!/usr/bin/env python3
"""Best Excuse Wins — make.fun one-line bounty.

Writes one line, at most 140 characters, in a single sentence:
the funniest excuse for missing a deadline.
Writes it to /output/entry.txt (and prints it to stdout).
Deterministic: no randomness, no network, no LLM call, so the
sandbox grading sees the same line every run.
"""

import os

LINE = "My alarm saw my calendar, filed for sick leave, and left me to face Monday unarmed."


def main() -> None:
    assert len(LINE) <= 140, f"line is {len(LINE)} chars, limit is 140"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
