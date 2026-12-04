#!/usr/bin/env python3
"""Copy the pre-rendered front page to the scoring output location.

Standard library only. Locates the source image relative to this file,
so it works from any working directory and when the entry directory is
read-only. Writes to $MAKEFUN_OUTPUT_DIR/entry.png when that variable
is set, otherwise to output.png next to this script.
"""
import os
import shutil
from pathlib import Path

SRC_NAME = "news-frontpage.png"


def main():
    src = Path(__file__).resolve().parent / SRC_NAME
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        dst = Path(out_dir) / "entry.png"
    else:
        dst = Path(__file__).resolve().parent / "output.png"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
