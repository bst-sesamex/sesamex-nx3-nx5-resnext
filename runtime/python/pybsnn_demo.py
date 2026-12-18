# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""PyBSNN demo for the ResNeXt ImageNet-1k classification models."""
import argparse
import os
import sys
import time

import cv2
from pybsnn import BSNNLite

from cls_process import postprocess, preprocess


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.normpath(os.path.join(base_dir, "../common")))
    from pybsnn_paths import resolve_model_dir, resolve_prebuild_asset

    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=None)
    ap.add_argument("--image", default=None)
    ap.add_argument("--topk", type=int, default=5)
    ap.add_argument("--classes", default=os.path.join(base_dir, "../common/imagenet_classes.txt"),
                    help="ImageNet class list (<synset>\\t<names> per line); class ids only if missing")
    args = ap.parse_args()

    model_dir = args.model or resolve_model_dir(base_dir, "resnext50_32x4d_v2")
    image_path = args.image or resolve_prebuild_asset(base_dir, "bus.jpg")
    img = cv2.imread(image_path, cv2.IMREAD_COLOR)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        return 1

    net = BSNNLite(model_dir)
    chw = preprocess(img)
    _ = net.inference([chw])
    t0 = time.perf_counter()
    logits = net.inference([chw])[0]
    infer_ms = (time.perf_counter() - t0) * 1000.0
    print(f"-> bsnn model inference time : {infer_ms:.3f} ms")

    idx, probs = postprocess(logits, topk=args.topk)
    names = []
    if args.classes and os.path.isfile(args.classes):
        names = [line.rstrip("\n").split("\t")[-1].split(",")[0] for line in open(args.classes, encoding="utf-8")]
    for rank, (cid, p) in enumerate(zip(idx.tolist(), probs.tolist()), 1):
        name = f" {names[cid]}" if cid < len(names) else ""
        print(f"Top-{rank}: class {cid}{name} ({p * 100:.2f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
