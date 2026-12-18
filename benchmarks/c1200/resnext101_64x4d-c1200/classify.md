# ResNeXt · `resnext101_64x4d-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `resnext101_64x4d`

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
| Latency (median) | **6.796 ms** (rounds: 6.796, 6.796, 6.787 ms, 50 inferences per round) |
| Equivalent rate | **147.16 FPS** |
| Probe latency | 6.851 ms |
| NPU memory | 93.8 MiB (weights 80.5 MiB, internal 13.1 MiB, I/O 0.2 MiB) |
| Stability | 734 inferences in 5.00 s, 0 failures |
| Model UID | `0xb1693628` |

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

Directory `model/c1200/resnext101_64x4d-c1200/`, compiled from [`conversion/configs/c1200/resnext101_64x4d-c1200/classify.yaml`](../../../conversion/configs/c1200/resnext101_64x4d-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `resnext101_64x4d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `resnext101_64x4d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `resnext101_64x4d.meta` | 1,555 | `8b4fab5ad0df48bf872fdf259b131d666ce7ffd67b770ce69557facc0f964ca2` |
| `resnext101_64x4d.sdag.bin` | 25,856 | `4930717ac3657496f456750b8f1605919458106bd90a1171c6d5e8143e3f62a6` |
| `weights.bin` | 84,448,512 | `128f4b4039be03b70745a44273f6e2d1b06362767e05dde2a5e489835e2d2d07` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 resnext101_64x4d
sh tools/benchmark.sh resnext101_64x4d --chip c1200
```
