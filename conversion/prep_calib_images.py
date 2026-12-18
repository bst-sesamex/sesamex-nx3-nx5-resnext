#!/usr/bin/env python3
# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""Build the calibration image folder that bstnnx_run reads without resizing.

Each image listed in calibration_list.txt goes through runtime/python/cls_process.py
preprocess() (short side 224 + center crop) and is written as a 224x224 BGR PNG. With
`source_image_format: BGR` in the compile YAML the compiler then sees the pixels the board sees.

    python3 prep_calib_images.py --list calibration_list.txt --images /path/to/imagenet/val \
        --out calibration_images/resnext50_32x4d_v2

Only PNG files are written to --out; keep the list file out of that folder, because the
compiler's image reader tries to decode every file in it.
"""
import argparse
import sys
from pathlib import Path

import cv2

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "runtime" / "python"))
from cls_process import preprocess  # noqa: E402

EXTS = (".JPEG", ".jpeg", ".jpg", ".png")


def find_image(root: Path, stem: str) -> Path:
    for ext in EXTS:
        for p in [root / f"{stem}{ext}", *root.glob(f"*/{stem}{ext}")]:
            if p.is_file():
                return p
    raise FileNotFoundError(f"{stem}.* not found under {root}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", type=Path, required=True, help="one image stem per line")
    ap.add_argument("--images", type=Path, required=True, help="ImageNet val directory")
    ap.add_argument("--out", type=Path, required=True, help="output PNG directory")
    args = ap.parse_args()
    stems = [s.strip() for s in args.list.read_text().splitlines() if s.strip()]
    args.out.mkdir(parents=True, exist_ok=True)
    for stem in stems:
        chw = preprocess(cv2.imread(str(find_image(args.images, stem)), cv2.IMREAD_COLOR))
        cv2.imwrite(str(args.out / f"{stem}.png"), chw.transpose(1, 2, 0))  # planar BGR -> HWC BGR
    print(f"wrote {len(stems)} images (224x224) to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
