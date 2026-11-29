# main.py — news-image-20261129 entry (Python 3.13, standard library only).
#
# The entry is the image entry.png beside this file: a one-page newspaper,
# "THE WORLD TODAY — Sunday, 29 November 2026", drawn by render.py from five
# real stories verified against news reported on 29 November 2026. This
# program copies it to the output directory the grader provides.
#
# Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    size = os.path.getsize(dst)
    # Gate limits for this competition: whole PNG, at most 1 MiB, 1024x1024.
    # entry.png is 1024x1024 and 135,417 bytes, well inside; the check here
    # only guards against a bad regeneration, it never rewrites the image.
    if size > 1048576:
        print(f"main.py: entry.png is {size} bytes (max 1048576)", file=sys.stderr)
        return 1
    print(f"main.py: wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
