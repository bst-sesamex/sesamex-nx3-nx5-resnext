# ResNeXt · `resnext101_64x4d-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `resnext101_64x4d`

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
| Latency (median) | **12.092 ms** (rounds: 12.097, 12.092, 12.091 ms, 50 inferences per round) |
| Equivalent rate | **82.70 FPS** |
| Probe latency | 12.120 ms |
| NPU memory | 93.7 MiB (weights 80.5 MiB, internal 13.0 MiB, I/O 0.2 MiB) |
| Stability | 412 inferences in 5.00 s, 0 failures |
| Model UID | `0x79db4526` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 78.0 / 94.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 78.0 / 94.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/resnext101_64x4d-a1000/`, compiled from [`conversion/configs/a1000/resnext101_64x4d-a1000/classify.yaml`](../../../conversion/configs/a1000/resnext101_64x4d-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `resnext101_64x4d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `resnext101_64x4d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `resnext101_64x4d.meta` | 1,557 | `510cdd53520a5b21fc7bf13d43e0246d497902184c541ce93ee3d2e9bbf02aa0` |
| `resnext101_64x4d.sdag.bin` | 25,856 | `d666735e7d82c7ac25e617c50afc4ffa9b14273080b43fa8c0190adbcc927cc9` |
| `weights.bin` | 84,448,320 | `b3479445f0e44962450648922c200f514552101011343b5febefa720b479c13c` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 resnext101_64x4d
sh tools/benchmark.sh resnext101_64x4d --chip a1000
```
