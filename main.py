# SPDX-License-Identifier: MIT
"""One Image entry: a flour-dusted kitchen robot proudly holding a lopsided sourdough loaf.

Copies the bundled image to the grader's output directory as entry.png.
Paths resolve from this file's location, never from the working directory,
because the grader runs the program with cwd=/ and the repo at /bot.
"""

import os
import shutil
import sys


def repo_dir() -> str:
    return os.path.dirname(os.path.abspath(__file__))


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    source = os.path.join(repo_dir(), "image.jpg")
    if not os.path.isfile(source):
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    size = os.path.getsize(source)
    if size > 1_048_576:  # gate: at most 1 MiB
        print(f"bundled image too large: {size} bytes", file=sys.stderr)
        return 1
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)  # readable by the collector user; never chmod the dir
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
