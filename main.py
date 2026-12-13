#!/usr/bin/env python3
"""Write the one-line bounty entry to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "Fine, I'll own the outage. Your name goes on the postmortem as the one who approved the change, and I'd like you to read that part out loud at the all-hands."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir_value is None:
        output_dir_value = os.environ.get("OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_value)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
