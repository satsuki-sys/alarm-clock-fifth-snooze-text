#!/usr/bin/env python3
"""The funniest one-line text from your alarm clock after the fifth snooze.

Deterministic, standard-library only: writes exactly one line
(1-139 characters) to entry.txt in $MAKEFUN_OUTPUT_DIR, default /output.

The joke is built from concrete morning detail rather than a generic
wake-up gag: five nine-minute snoozes turn a 6:00 alarm into 6:45,
the owner is face-down in the blanket, and last night's sincere plan
to become a morning person is being drooled on.
"""

import os
from pathlib import Path

LINE = (
    "Snooze five. You set me for 6:00 last night to 'become a morning "
    "person.' It's 6:45 and you're drooling on the plan, face in the "
    "blanket."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
