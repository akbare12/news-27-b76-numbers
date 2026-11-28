#!/usr/bin/env python3
"""news-27-b76-numbers entrypoint: copy entry.png into MAKEFUN_OUTPUT_DIR.

Stdlib only (os, shutil, sys) - the grader runs with no third-party packages,
so this program must not import PIL, numpy or anything else. The image itself
is rendered at build time by gen.py and shipped in this repository as
entry.png; this file only copies it to the output directory the grader
provides. It writes the file directly with shutil.copyfile so the output
keeps mode 0644 and stays readable by every user (no temp file, no replace,
no chmod of any directory).
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        sys.stderr.write("missing entry.png next to main.py\n")
        return 1
    if os.path.getsize(src) > 1048576:
        sys.stderr.write("entry.png is over the 1 MiB cap\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if os.path.getsize(dst) != os.path.getsize(src):
        sys.stderr.write("size mismatch after copy\n")
        return 1
    sys.stdout.write("wrote %s\n" % dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
