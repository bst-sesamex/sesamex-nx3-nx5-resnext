# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""Pre/post-processing for ImageNet-1k classification models exported by conversion/export_onnx_cls.py.

Model contract
  board input : uint8 1x3x224x224, BGR planar; the NPU input stage converts to RGB and
                scales by 1/256 (export_onnx_cls.py folds 256/255 and ImageNet mean/std
                into the ONNX).
  ONNX input  : RGB, float = uint8 / 256.
  output      : 1000 logits (no softmax).

Preprocessing: resize the short side to 224 (cv2 INTER_LINEAR, floor(x + 0.5) rounding),
center-crop 224x224. runtime/cpp/src/cls_process.cpp does exactly the same.
"""
import cv2
import numpy as np

INPUT_SIZE = 224
MEAN = (0.0, 0.0, 0.0)
SCALE = (1 / 256.0,) * 3


def preprocess(bgr, size=INPUT_SIZE):
    """BGR HxWx3 uint8 -> resized + center-cropped BGR planar uint8 CHW."""
    h, w = bgr.shape[:2]
    r = size / min(h, w)
    nw, nh = max(size, int(np.floor(w * r + 0.5))), max(size, int(np.floor(h * r + 0.5)))
    img = cv2.resize(bgr, (nw, nh), interpolation=cv2.INTER_LINEAR)
    top, left = (nh - size) // 2, (nw - size) // 2
    img = img[top:top + size, left:left + size]
    return np.ascontiguousarray(img.transpose(2, 0, 1))


def to_float_input(chw):
    """Board input (uint8 BGR planar) -> ONNX input (float32 RGB NCHW)."""
    x = chw[::-1].astype(np.float32)
    mean = np.asarray(MEAN, np.float32).reshape(3, 1, 1)
    scale = np.asarray(SCALE, np.float32).reshape(3, 1, 1)
    return ((x - mean) * scale)[None]


def postprocess(logits, topk=5):
    """logits (any shape with 1000 elements) -> (top-k class ids, top-k probabilities)."""
    z = np.asarray(logits, np.float64).reshape(-1)
    p = np.exp(z - z.max())
    p /= p.sum()
    idx = np.argsort(-p, kind="stable")[:topk]
    return idx, p[idx]
