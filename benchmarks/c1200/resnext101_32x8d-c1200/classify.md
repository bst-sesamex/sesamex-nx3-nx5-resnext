# ResNeXt · `resnext101_32x8d-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `resnext101_32x8d`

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
| Latency (median) | **7.029 ms** (rounds: 7.029, 7.028, 7.034 ms, 50 inferences per round) |
| Equivalent rate | **142.26 FPS** |
| Probe latency | 7.018 ms |
| NPU memory | 99.3 MiB (weights 85.4 MiB, internal 13.7 MiB, I/O 0.2 MiB) |
| Stability | 709 inferences in 5.00 s, 0 failures |
| Model UID | `0x68d88d52` |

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

Directory `model/c1200/resnext101_32x8d-c1200/`, compiled from [`conversion/configs/c1200/resnext101_32x8d-c1200/classify.yaml`](../../../conversion/configs/c1200/resnext101_32x8d-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `resnext101_32x8d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `resnext101_32x8d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `resnext101_32x8d.meta` | 1,555 | `1be685f00b026ec18860650c32c38566ecc85d0726449acc496b8c14276e7a8b` |
| `resnext101_32x8d.sdag.bin` | 26,112 | `9041cc61e549d54554d5b1414e5afa5366e2b3721aff70bfa65a1ffcc1ce124c` |
| `weights.bin` | 89,593,088 | `083adca49c3d3911c7802a4ab6f196e65de7753200dcf4d1ba71d237f5da6d00` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 resnext101_32x8d
sh tools/benchmark.sh resnext101_32x8d --chip c1200
```
