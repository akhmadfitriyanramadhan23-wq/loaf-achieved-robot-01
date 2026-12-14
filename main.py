#!/usr/bin/env python3
"""Loaf Achieved — entry for make.fun bounty
u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.

Writes the bundled entry.png (a tiny flour-dusted kitchen robot in a teal
apron hoisting its first lopsided, sagging sourdough overhead like a trophy,
one amber eye squinting with pride, a flour handprint on its cheek) to
/output/entry.png, falling back to ./output/entry.png when /output is not
writable. Standard library only; the copy is byte-identical every run.

Revision: image resized to exactly 1024x1024 px (the kit's square gate) and
palette-quantized to 463,121 bytes, well under the 1 MiB (1,048,576-byte)
size gate enforced below, while keeping the flour cloud and crust detail.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576  # 1 MiB kit gate


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the {MAX_BYTES}-byte gate", file=sys.stderr)
        return 1

    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dst = os.path.join(out_dir, "entry.png")
            shutil.copyfile(src, dst)
        except OSError:
            continue
        print(f"wrote {dst} ({size} bytes)")
        return 0

    print("could not write entry.png to /output or ./output", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
