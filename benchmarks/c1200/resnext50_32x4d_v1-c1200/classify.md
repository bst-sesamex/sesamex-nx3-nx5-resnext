# ResNeXt · `resnext50_32x4d_v1-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `resnext50_32x4d_v1`

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **2.525 ms** (rounds: 2.525, 2.520, 2.526 ms, 50 inferences per round) |
| Equivalent rate | **396.06 FPS** |
| Probe latency | 2.526 ms |
| NPU memory | 28.2 MiB (weights 24.3 MiB, internal 3.7 MiB, I/O 0.2 MiB) |
| Stability | 1962 inferences in 5.00 s, 0 failures |
| Model UID | `0x8504ea70` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 68.0 / 90.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 67.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/resnext50_32x4d_v1-c1200/`, compiled from [`conversion/configs/c1200/resnext50_32x4d_v1-c1200/classify.yaml`](../../../conversion/configs/c1200/resnext50_32x4d_v1-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `resnext50_32x4d_v1.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `resnext50_32x4d_v1.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `resnext50_32x4d_v1.meta` | 1,554 | `c82c4e4d0007043f3148c5f1261867ee7a4403ee1cec330d96e9b6142efac991` |
| `resnext50_32x4d_v1.sdag.bin` | 11,520 | `b44204abc49c1c45401aeb5f13d90276d0ae1e6ccb5e85cd48d7f36929d32e40` |
| `weights.bin` | 25,519,360 | `0d697e6628f9698a4bdea75ff0016e033d021c691a2dbfd618b0f028cc279041` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 resnext50_32x4d_v1
sh tools/benchmark.sh resnext50_32x4d_v1 --chip c1200
```
