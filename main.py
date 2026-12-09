#!/usr/bin/env python3
"""make.fun entrypoint: hand in the still sheet of the Astral Age pilot.

The video itself is made on our own machine by make_video.py (Pillow +
numpy + ffmpeg, everything generated from code). This entrypoint only
copies the sheet, keyframes.jpg, to the output path make.fun expects.
Standard library only.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "keyframes.jpg"), out)
    print(out)


if __name__ == "__main__":
    main()
