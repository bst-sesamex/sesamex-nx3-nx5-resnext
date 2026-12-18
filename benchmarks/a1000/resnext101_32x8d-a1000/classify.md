# ResNeXt · `resnext101_32x8d-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `resnext101_32x8d`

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
| Latency (median) | **12.476 ms** (rounds: 12.476, 12.482, 12.471 ms, 50 inferences per round) |
| Equivalent rate | **80.15 FPS** |
| Probe latency | 12.589 ms |
| NPU memory | 99.2 MiB (weights 85.4 MiB, internal 13.6 MiB, I/O 0.2 MiB) |
| Stability | 399 inferences in 5.01 s, 0 failures |
| Model UID | `0x1e07edbe` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 74.0 / 92.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 74.0 / 92.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x224x224 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/resnext101_32x8d-a1000/`, compiled from [`conversion/configs/a1000/resnext101_32x8d-a1000/classify.yaml`](../../../conversion/configs/a1000/resnext101_32x8d-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `resnext101_32x8d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `resnext101_32x8d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `resnext101_32x8d.meta` | 1,556 | `6452aeff24b510933698bd927e6e2a65b6d20903cc90d275e3cb573ddc144e7b` |
| `resnext101_32x8d.sdag.bin` | 26,112 | `8845dc9cc65a5dcb318df012971702d0dc3c1f81b944d2d08aa078404b606d6d` |
| `weights.bin` | 89,592,896 | `c63c40e6671fc536fbccef0dc1f51c5c5401a8be56583e408bff9a3c706017c2` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 resnext101_32x8d
sh tools/benchmark.sh resnext101_32x8d --chip a1000
```
