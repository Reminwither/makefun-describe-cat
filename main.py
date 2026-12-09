"""Write the bounty entry, which has a 200-character limit.

Create the output directory if needed and write entry.txt without a trailing
newline. Use MAKEFUN_OUTPUT_DIR if set, or /output otherwise.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "She is a four-kilogram landlord who collects rent in chin scratches and "
    "evicts me from my own pillow at 3 a.m. for non-payment."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
