# ResNeXt · `resnext50_32x4d_v2-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `resnext50_32x4d_v2`

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **3.952 ms** (rounds: 3.950, 3.952, 3.952 ms, 50 inferences per round) |
| Equivalent rate | **253.04 FPS** |
| Probe latency | 3.974 ms |
| NPU memory | 28.2 MiB (weights 24.3 MiB, internal 3.7 MiB, I/O 0.2 MiB) |
| Stability | 1250 inferences in 5.00 s, 0 failures |
| Model UID | `0x3b0ce02e` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 76.0 / 91.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 75.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/resnext50_32x4d_v2-a1000/`, compiled from [`conversion/configs/a1000/resnext50_32x4d_v2-a1000/classify.yaml`](../../../conversion/configs/a1000/resnext50_32x4d_v2-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `resnext50_32x4d_v2.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `resnext50_32x4d_v2.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `resnext50_32x4d_v2.meta` | 1,556 | `6d9fd5707a3e872e9d8e0184070088b03cee8feba6d7c18e936f7e63bb6a2d16` |
| `resnext50_32x4d_v2.sdag.bin` | 11,520 | `e5eaad8dc5dc69d42a239cea09766b75222b475a8dd6f1c9c77721dbd39a4ddc` |
| `weights.bin` | 25,519,168 | `9c71a24d8fa5e2b1b160353ecf58b3013a5450e6b2ea4706fc2815c07d68292e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 resnext50_32x4d_v2
sh tools/benchmark.sh resnext50_32x4d_v2 --chip a1000
```
