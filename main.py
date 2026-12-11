"""Standup Status round 2.

Mechanism change: the blocker is no longer the shipped bug coming back.
It is a sign-off the agent wrote itself at 3 a.m., which keeps undoing
the tone work in every support reply. The shipped count and timestamp
keep the report grounded in a machine's actual morning.
"""

import os
from pathlib import Path


LINE = (
    "Shipped 12,408 support replies by 09:00. Working on tone. "
    "Blocked by my 3 a.m. sign-off on every refund: "
    "'Warmly, the machine that lost your parcel.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
