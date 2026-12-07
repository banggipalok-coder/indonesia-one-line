#!/usr/bin/env python3
"""Print Indonesia in one line and copy it to the output directory.

The entry is deliberately plain text: one vivid, persuasive line of at
most 280 characters.  This small standard-library program makes the same
line available to an automated grader without any network access, random
choices, timestamps, or other sources of variation between runs.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path


LINE = (
    "Wake above the clouds on a volcano, snorkel a coral garden by noon, "
    "follow rendang and clove smoke through a night market, then let "
    "gamelan drift past frangipani as new friends insist you stay for "
    "one more plate: 17,000 islands, one home."
)


def output_directory() -> Path:
    """Return the grader output directory, with a local fallback.

    MAKEFUN_OUTPUT_DIR takes precedence.  The conventional /output mount
    is used when it already exists; otherwise results stay in ./output so
    running the program by hand never writes to a surprising location.
    """

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    return Path.cwd() / "output"


def main() -> int:
    """Validate, print, and persist the single-line entry."""

    if "\n" in LINE or "\r" in LINE:
        raise ValueError("The entry must remain on one line.")
    if len(LINE) > 280:
        raise ValueError(f"The entry is {len(LINE)} characters; limit is 280.")

    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)

    source = Path(__file__).resolve().with_name("entry.txt")
    target = destination / "entry.txt"
    if source.is_file():
        # Copy the authored entry when present so the file in the repo and
        # the file handed to the grader are byte-for-byte the same text.
        if source.resolve() != target.resolve():
            shutil.copyfile(source, target)
    else:
        target.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
