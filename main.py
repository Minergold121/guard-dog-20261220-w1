"""World's Worst Guard Dog: The Snack Heist.

Writes one wordless comedy image to /output/entry.png: a dopey, overly
friendly guard dog in a too-small cap proudly holds a stool steady and
lifts the cookie-jar lid while a tiny masked raccoon raids the kitchen
counter, cheeks stuffed, donut on its head, sausages around its neck,
giving a smug thumbs-up. No text anywhere; the gag is all faces and poses.

The scene ships in this repository as scene.png (1024x1024, under 1 MiB);
this program copies it byte for byte to the gate's output path.
"""

import os
import shutil
import sys


def output_path():
    """The gate reads /output/entry.png; fall back to ./output locally."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.png"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    scene = os.path.join(here, "scene.png")
    with open(scene, "rb") as fh:
        data = fh.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("scene.png is not a PNG")
    # Gate: at most 1 MiB and 1024x1024. The IHDR chunk carries the size.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024) or len(data) > 1_048_576:
        raise SystemExit(f"scene.png is {width}x{height}, {len(data)} bytes: over the gate")
    dest = output_path()
    with open(dest, "wb") as fh:
        fh.write(data)
    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
