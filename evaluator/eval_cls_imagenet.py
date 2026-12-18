#!/usr/bin/env python3
# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""ImageNet Top-1/Top-5 accuracy for the ResNeXt models (board INT8 or float ONNX on a PC).

  board : --backend pybsnn --model ../model/c1200/resnext50_32x4d_v2-c1200
  PC    : --backend onnx   --model resnext50_32x4d_v2.onnx   (conversion/export_onnx_cls.py)
Images are taken in file-name order; the first 100 of val_mini200 are the calibration set,
so --offset 100 --limit 100 (the defaults) evaluates the 100 images not used for calibration.
"""
import argparse
import os
import sys
import time
from pathlib import Path

import cv2

# pre/post-processing is shared with the runtime demos
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runtime", "python"))
from cls_process import postprocess, preprocess, to_float_input  # noqa: E402

EXTS = {".jpg", ".jpeg", ".png", ".bmp"}


def load_synsets(classes_path: Path):
    synsets = []
    for line in classes_path.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        synsets.append(line.split()[0])
    return {s: i for i, s in enumerate(synsets)}


def make_runner(backend, model):
    if backend == "onnx":
        import onnxruntime as ort
        so = ort.SessionOptions()
        so.intra_op_num_threads = int(os.environ.get("ORT_THREADS", "8"))
        sess = ort.InferenceSession(model, so, providers=["CPUExecutionProvider"])
        name = sess.get_inputs()[0].name
        return lambda chw: sess.run(None, {name: to_float_input(chw)})[0]
    from pybsnn import BSNNLite
    net = BSNNLite(model)
    return lambda chw: net.inference([chw])[0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--backend", choices=("onnx", "pybsnn"), required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--classes", type=Path, required=True, help="imagenet_classes.txt")
    ap.add_argument("--offset", type=int, default=100, help="skip first N sorted images (calibration split)")
    ap.add_argument("--limit", type=int, default=100, help="evaluate at most N images after offset (0 = all)")
    args = ap.parse_args()

    sid = load_synsets(args.classes)
    files = sorted(p for p in args.images.rglob("*") if p.suffix.lower() in EXTS)
    items = []
    for p in files:
        y = sid.get(p.parent.name) or sid.get(p.name.split("_")[0])
        if y is not None:
            items.append((p, y))
    if args.offset:
        items = items[args.offset:]
    if args.limit:
        items = items[:args.limit]
    if not items:
        raise SystemExit(f"No labeled images under {args.images}")

    run = make_runner(args.backend, args.model)
    top1 = top5 = 0
    t0 = time.time()
    for p, y in items:
        bgr = cv2.imread(str(p), cv2.IMREAD_COLOR)
        logits = run(preprocess(bgr))
        idx, _ = postprocess(logits, topk=5)
        if int(idx[0]) == y:
            top1 += 1
        if y in idx.tolist():
            top5 += 1
    n = len(items)
    print(f"RESULT images={n} top1={top1 / n:.4f} top5={top5 / n:.4f} elapsed={time.time() - t0:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
