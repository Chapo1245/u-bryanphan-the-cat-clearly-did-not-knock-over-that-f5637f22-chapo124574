#!/usr/bin/env python3
"""Copy the bundled entry image to the grader output path.

The picture itself is the entry: a calm orange cat sitting beside a
freshly tipped coffee mug, one paw still raised, coffee paw prints
leading through the spill. This program only delivers that image,
using nothing beyond the standard library so it runs anywhere.
"""

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    # Byte-for-byte copy: the image must reach the judge untouched.
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
