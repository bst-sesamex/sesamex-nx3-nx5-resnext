English | [简体中文](./README_cn.md)

# ResNeXt

Supported platforms: **NX-3000-D008-M** and **NX-5000-D016-M**.

ImageNet-1k image classification with ResNeXt-50 (32x4d, v1 and v2 weights), ResNeXt-101 32x8d and ResNeXt-101 64x4d. The models are compiled with BSTNNX 8.3.1 for both platforms. This repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: Image classification
- **Paper**: https://arxiv.org/abs/1611.05431
- **Upstream**: [pytorch/vision](https://github.com/pytorch/vision)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0
Training code is not part of this repository.

### Deployment notes

- Input: short side resized to 224, center crop 224x224, BGR planar uint8. The NPU input stage converts BGR to RGB and applies the ImageNet normalization, so the runtime does no color conversion.
- Output: 1000 INT8 logits; softmax and Top-K run on the CPU.

### Upstream pretrained weights

- PyTorch `torchvision` official weights: `resnext50_32x4d` V1 (https://download.pytorch.org/models/resnext50_32x4d-7cdf4587.pth), V2 (https://download.pytorch.org/models/resnext50_32x4d-1a0047aa.pth), `resnext101_32x8d` (https://download.pytorch.org/models/resnext101_32x8d-110c445d.pth), `resnext101_64x4d` (https://download.pytorch.org/models/resnext101_64x4d-173b62eb.pth).

## Supported models

| Model | Task | Input | Parts | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `resnext101_32x8d` | Image classification | 1x3x224x224 | 1 | [80.15](benchmarks/a1000/resnext101_32x8d-a1000/classify.md) | [142.26](benchmarks/c1200/resnext101_32x8d-c1200/classify.md) |
| `resnext101_64x4d` | Image classification | 1x3x224x224 | 1 | [82.70](benchmarks/a1000/resnext101_64x4d-a1000/classify.md) | [147.16](benchmarks/c1200/resnext101_64x4d-c1200/classify.md) |
| `resnext50_32x4d_v1` | Image classification | 1x3x224x224 | 1 | [253.21](benchmarks/a1000/resnext50_32x4d_v1-a1000/classify.md) | [396.06](benchmarks/c1200/resnext50_32x4d_v1-c1200/classify.md) |
| `resnext50_32x4d_v2` | Image classification | 1x3x224x224 | 1 | [253.04](benchmarks/a1000/resnext50_32x4d_v2-a1000/classify.md) | [396.57](benchmarks/c1200/resnext50_32x4d_v2-c1200/classify.md) |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. [Method](./evaluator/README.md)

## Accuracy

| Model | Dataset | Metric | FP32 (ONNX Runtime) | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `resnext101_32x8d` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 74.0 / 92.0 | 74.0 / 92.0 | 74.0 / 92.0 |
| `resnext101_64x4d` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 78.0 / 94.0 | 78.0 / 94.0 | 78.0 / 94.0 |
| `resnext50_32x4d_v1` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 67.0 / 91.0 | 68.0 / 90.0 | 68.0 / 90.0 |
| `resnext50_32x4d_v2` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 75.0 / 91.0 | 76.0 / 91.0 | 76.0 / 91.0 |

INT8 results are measured on the boards; the FP32 reference runs the float ONNX model in ONNX Runtime on the same images. Where the dataset column names a subset, the figures compare INT8 with FP32 and are not comparable with full-set results published upstream. Image lists and commands are in [evaluator/README.md](./evaluator/README.md).

## Model packages

| Platform | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `resnext101_32x8d` | `resnext101_32x8d-a1000` | 85.5 MiB | [1](conversion/configs/a1000/resnext101_32x8d-a1000/classify.yaml) | [1](benchmarks/a1000/resnext101_32x8d-a1000/classify.md) |
| NX-5000-D016-M | `resnext101_32x8d` | `resnext101_32x8d-c1200` | 85.5 MiB | [1](conversion/configs/c1200/resnext101_32x8d-c1200/classify.yaml) | [1](benchmarks/c1200/resnext101_32x8d-c1200/classify.md) |
| NX-3000-D008-M | `resnext101_64x4d` | `resnext101_64x4d-a1000` | 80.6 MiB | [1](conversion/configs/a1000/resnext101_64x4d-a1000/classify.yaml) | [1](benchmarks/a1000/resnext101_64x4d-a1000/classify.md) |
| NX-5000-D016-M | `resnext101_64x4d` | `resnext101_64x4d-c1200` | 80.6 MiB | [1](conversion/configs/c1200/resnext101_64x4d-c1200/classify.yaml) | [1](benchmarks/c1200/resnext101_64x4d-c1200/classify.md) |
| NX-3000-D008-M | `resnext50_32x4d_v1` | `resnext50_32x4d_v1-a1000` | 24.4 MiB | [1](conversion/configs/a1000/resnext50_32x4d_v1-a1000/classify.yaml) | [1](benchmarks/a1000/resnext50_32x4d_v1-a1000/classify.md) |
| NX-5000-D016-M | `resnext50_32x4d_v1` | `resnext50_32x4d_v1-c1200` | 24.4 MiB | [1](conversion/configs/c1200/resnext50_32x4d_v1-c1200/classify.yaml) | [1](benchmarks/c1200/resnext50_32x4d_v1-c1200/classify.md) |
| NX-3000-D008-M | `resnext50_32x4d_v2` | `resnext50_32x4d_v2-a1000` | 24.4 MiB | [1](conversion/configs/a1000/resnext50_32x4d_v2-a1000/classify.yaml) | [1](benchmarks/a1000/resnext50_32x4d_v2-a1000/classify.md) |
| NX-5000-D016-M | `resnext50_32x4d_v2` | `resnext50_32x4d_v2-c1200` | 24.4 MiB | [1](conversion/configs/c1200/resnext50_32x4d_v2-c1200/classify.yaml) | [1](benchmarks/c1200/resnext50_32x4d_v2-c1200/classify.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export scripts and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp,python}/           # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
├── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

Requirements on the board: libbsnnrt 0.13.0 with PyBSNN, Python 3 with numpy, opencv-python and PyYAML, and g++ / CMake for the C++ sample.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# On the board, from the repository root (use --chip a1000 on NX-3000-D008-M)
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 resnext101_32x8d
sh tools/run.sh resnext101_32x8d --chip c1200
sh tools/benchmark.sh resnext101_32x8d --chip c1200

# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_demo.py)

# C++ sample (native build on the board)
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code and weights | [pytorch/vision (torchvision)](https://github.com/pytorch/vision) | BSD-3-Clause |
| Training data | [ImageNet-1k (non-commercial research use)](https://image-net.org/download) | Non-commercial research |
