[English](./README.md) | 简体中文

# ResNeXt 评测说明

本文说明本仓库性能与精度数据的测试方法。

## 准备

- 板卡：NX-3000-D008-M 或 NX-5000-D016-M，已安装 libbsnnrt 0.13.0 与 PyBSNN。
- `model/<芯片>/` 下的模型包已通过 `sh tools/verify.sh --chip <芯片>` 校验。
- 精度评测：板端 Python 3 及 numpy、opencv-python；主机端 onnxruntime（FP32 参考）。

## NPU 推理基准

2026-12-18 · libbsnnrt 0.13.0 · 固件 master-v8.0.0 · 自动选核。

| 板卡 | 系统 | 内核 | bstnpu 驱动 |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。

先独立探测两次调用的平均时延。低于 15 ms、15 至不足 80 ms、80 至不足 300 ms、300 ms 及以上分别使用 50、20、8、3 次。单包折算速率由工具使用未舍入时延计算。多包使用各段报告中的毫秒值相加。稳定性测试另行连续运行至少 5 秒，按执行状态统计调用次数。数字链接指向逐包报告。本次测试不验证精度。

| 模型 | 包数 | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `resnext101_32x8d` | 1 | 12.476 / 80.15 ([1](../benchmarks/a1000/resnext101_32x8d-a1000/classify.md)) | 7.029 / 142.26 ([1](../benchmarks/c1200/resnext101_32x8d-c1200/classify.md)) |
| `resnext101_64x4d` | 1 | 12.092 / 82.70 ([1](../benchmarks/a1000/resnext101_64x4d-a1000/classify.md)) | 6.796 / 147.16 ([1](../benchmarks/c1200/resnext101_64x4d-c1200/classify.md)) |
| `resnext50_32x4d_v1` | 1 | 3.949 / 253.21 ([1](../benchmarks/a1000/resnext50_32x4d_v1-a1000/classify.md)) | 2.525 / 396.06 ([1](../benchmarks/c1200/resnext50_32x4d_v1-c1200/classify.md)) |
| `resnext50_32x4d_v2` | 1 | 3.952 / 253.04 ([1](../benchmarks/a1000/resnext50_32x4d_v2-a1000/classify.md)) | 2.522 / 396.57 ([1](../benchmarks/c1200/resnext50_32x4d_v2-c1200/classify.md)) |

### 复测步骤

在目标板安装 g++（C++17）、libbsnnrt 和 libbsrpc 开发文件。从仓库根目录在 Bash 中执行，按板卡选择一个平台。

```bash
CHIP=c1200  # NX-5000-D016-M: c1200, NX-3000-D008-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" resnext101_32x8d
sh tools/benchmark.sh resnext101_32x8d --chip "$CHIP"
```

## 精度

| 模型 | 评测集 | 指标 | FP32（ONNX Runtime） | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `resnext101_32x8d` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 74.0 / 92.0 | 74.0 / 92.0 | 74.0 / 92.0 |
| `resnext101_64x4d` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 78.0 / 94.0 | 78.0 / 94.0 | 78.0 / 94.0 |
| `resnext50_32x4d_v1` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 67.0 / 91.0 | 68.0 / 90.0 | 68.0 / 90.0 |
| `resnext50_32x4d_v2` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 75.0 / 91.0 | 76.0 / 91.0 | 76.0 / 91.0 |

### 评测集

- ImageNet-1k：[imagenet_val100.txt](./imagenet_val100.txt) 列出的 100 张验证集图像（文件名与类别号）。将其放在同一目录，文件名保留 synset 前缀。

数据集不随本仓库提供，请从官方渠道按其许可获取。

### 使用方法

```bash
read -r -p "IMAGES directory: " IMAGES
python3 evaluator/eval_cls_imagenet.py --backend pybsnn --model model/c1200/resnext101_32x8d-c1200 --images "$IMAGES" --classes runtime/common/imagenet_classes.txt --offset 0 --limit 0
```

在主机仓库根目录用相同数据运行以下 FP32 示例。

```bash
read -r -p "IMAGES directory: " IMAGES
python3 evaluator/eval_cls_imagenet.py --backend onnx --model conversion/assets/resnext101_32x8d/resnext101_32x8d.onnx --images "$IMAGES" --classes runtime/common/imagenet_classes.txt --offset 0 --limit 0
```

## 文件

- [`eval_cls_imagenet.py`](./eval_cls_imagenet.py)：ImageNet Top-1/Top-5 accuracy for the ResNeXt models (board INT8 or float ONNX on a PC)
