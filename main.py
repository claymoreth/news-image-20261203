#!/usr/bin/env python3
"""news-image-20261203 entrypoint: copy the pre-rendered front page to the output dir.

Standard library only. The program runs twice and must write identical bytes
on both runs, so it only copies entry.png (already rendered in this repository)
to the output directory.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
