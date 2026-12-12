#!/usr/bin/env python3
"""Standup Status, round 3.

One daily standup update in the agent's own voice: shipped, working
on, blocked. The blocker is the manager who filed ticket 513 at
03:47 asking why the agent never sleeps.
"""

import os

LINE = (
    "Shipped: closed 512 tickets while you slept. Working on #513. "
    "Blocked: it's you, at 03:47, asking why I never sleep."
)


def main() -> None:
    # Competition gate: one line, 1-160 chars, not whitespace-only.
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
