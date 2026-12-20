"""Caught Red-Handed: The Guilty Cat — make.fun entry.

Writes one image to the output directory: an orange tabby frozen mid-crime
beside a knocked-over coffee mug, one paw still on the rim, eyes darting
sideways in a maximally unconvincing display of innocence.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
# 1024x1024 JPEG, well under the 1 MiB gate; the judge reads PNG or JPEG.
ASSET = os.path.join(HERE, "guilty-cat.jpg")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(ASSET, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
