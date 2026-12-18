#!/usr/bin/env python3
# Copyright (c) 2026, Black Sesame Technologies Inc.
# SPDX-License-Identifier: MIT
"""Export torchvision (googlenet, resnet18/34, resnext*) and timm (repvit*) ImageNet models to static ONNX.

Usage: python3 export_onnx_cls.py --weights <torchvision .pth | timm model dir> --out assets/<variant>/<variant>.onnx

Wraps ImageNet mean/std normalization and (256/255) input scaling into the ONNX
entry so the exported ONNX consumes RGB float = uint8 / 256 (matching BSTNNX
scale 0.00390625 = 1/256, an exact multiple of 2^-12).
"""
import argparse
import json
from pathlib import Path

import numpy as np
import onnx
import onnxruntime as ort
import torch
import torch.nn as nn


class NormalizedClsWrapper(nn.Module):
    def __init__(self, backbone: nn.Module, mean=(0.485, 0.456, 0.406),
                 std=(0.229, 0.224, 0.225), input_scale=1.0 / 256.0):
        super().__init__()
        self.backbone = backbone
        # input x is uint8 * input_scale; true [0,1] float is x * (1/255 / input_scale)
        factor = (1.0 / 255.0) / input_scale
        scale = torch.tensor([factor / s for s in std], dtype=torch.float32).view(1, 3, 1, 1)
        bias = torch.tensor([-m / s for m, s in zip(mean, std)], dtype=torch.float32).view(1, 3, 1, 1)
        self.register_buffer("scale", scale)
        self.register_buffer("bias", bias)

    def forward(self, x):
        return self.backbone(x * self.scale + self.bias)


def load_backbone(weights_path: Path):
    name = weights_path.name
    parent = weights_path.parent.name
    mean, std = (0.485, 0.456, 0.406), (0.229, 0.224, 0.225)
    imgsz = 224

    if weights_path.suffix == ".safetensors" or (weights_path.is_dir() and (weights_path / "model.safetensors").exists()):
        import timm
        import safetensors.torch as st
        d = weights_path if weights_path.is_dir() else weights_path.parent
        cfg = json.loads((d / "config.json").read_text())
        arch = cfg["architecture"]
        pc = cfg.get("pretrained_cfg", {})
        imgsz = int(pc.get("input_size", [3, 224, 224])[-1])
        mean = tuple(pc.get("mean", mean))
        std = tuple(pc.get("std", std))
        m = timm.create_model(arch, pretrained=False)
        st.load_model(m, str(d / "model.safetensors"))
        m.eval()
        if "repvit" in arch:
            m = timm.utils.reparameterize_model(m)
        if "edgenext" in arch:
            # BSTNNX BstReduceL2 does not support axis=-1; rewrite XCA normalize with positive axis dim=3.
            from timm.models.edgenext import CrossCovarianceAttn
            def xca_forward_pos_axis(self, x):
                B, N, C = x.shape
                qkv = self.qkv(x).reshape(B, N, 3, self.num_heads, -1).permute(2, 0, 3, 4, 1)
                q, k, v = qkv.unbind(0)
                qn = q / torch.sqrt((q * q).sum(dim=3, keepdim=True) + 1e-12)
                kn = k / torch.sqrt((k * k).sum(dim=3, keepdim=True) + 1e-12)
                attn = (qn @ kn.transpose(2, 3)) * self.temperature
                attn = attn.softmax(dim=3)
                x = (attn @ v).permute(0, 3, 1, 2).reshape(B, N, C)
                return self.proj_drop(self.proj(x))
            for mod in m.modules():
                if isinstance(mod, CrossCovarianceAttn):
                    mod.forward = xca_forward_pos_axis.__get__(mod, CrossCovarianceAttn)
        return m, imgsz, mean, std

    import torchvision.models as tvm
    sd = torch.load(str(weights_path), map_location="cpu", weights_only=True)
    if "googlenet" in name:
        m = tvm.googlenet(weights=None, aux_logits=False, init_weights=False, transform_input=False)
        m.load_state_dict(sd, strict=False)
    elif name.startswith("resnet18"):
        m = tvm.resnet18(weights=None)
        m.load_state_dict(sd)
    elif name.startswith("resnet34"):
        m = tvm.resnet34(weights=None)
        m.load_state_dict(sd)
    elif "resnext50_32x4d" in name:
        m = tvm.resnext50_32x4d(weights=None)
        m.load_state_dict(sd)
    elif "resnext101_32x8d" in name:
        m = tvm.resnext101_32x8d(weights=None)
        m.load_state_dict(sd)
    elif "resnext101_64x4d" in name:
        m = tvm.resnext101_64x4d(weights=None)
        m.load_state_dict(sd)
    else:
        raise SystemExit(f"unsupported weights: {weights_path}")
    m.eval()
    return m, imgsz, mean, std


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--imgsz", type=int, default=0)
    ap.add_argument("--opset", type=int, default=17)
    ap.add_argument("--input-scale", type=float, default=1.0 / 256.0)
    args = ap.parse_args()

    backbone, default_sz, mean, std = load_backbone(args.weights)
    imgsz = args.imgsz or default_sz
    model = NormalizedClsWrapper(backbone, mean=mean, std=std, input_scale=args.input_scale).eval()

    x = torch.randint(0, 256, (1, 3, imgsz, imgsz)).float() * args.input_scale
    with torch.no_grad():
        ref = model(x).numpy()
        args.out.parent.mkdir(parents=True, exist_ok=True)
        torch.onnx.export(model, (x,), str(args.out), dynamo=False, opset_version=args.opset,
                          input_names=["images"], output_names=["logits"], do_constant_folding=True)

    import onnxslim
    onnx.save(onnxslim.slim(onnx.load(str(args.out))), str(args.out))
    onnx.checker.check_model(str(args.out))

    sess = ort.InferenceSession(str(args.out), providers=["CPUExecutionProvider"])
    out = sess.run(None, {"images": x.numpy()})[0]
    print(f"cls input 1x3x{imgsz}x{imgsz}, logits {list(out.shape)}, max|torch-ort| {np.abs(ref - out).max():.2e}")
    print(f"saved {args.out}")


if __name__ == "__main__":
    main()
