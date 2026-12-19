[English](./README.md) | 简体中文

# ResNeXt 模型转换

`model/` 下的模型包由 `configs/` 中的配置经 BSTNNX 8.3.1 工具链（`bstnnx_run`，编译器版本 `8.3.1-de1720ad`）编译得到。训练代码不包含在本仓库中。

## 上游预训练权重下载

- PyTorch `torchvision` 官方权重：`resnext50_32x4d` V1（https://download.pytorch.org/models/resnext50_32x4d-7cdf4587.pth ）、V2（https://download.pytorch.org/models/resnext50_32x4d-1a0047aa.pth ）、`resnext101_32x8d`（https://download.pytorch.org/models/resnext101_32x8d-110c445d.pth ）、`resnext101_64x4d`（https://download.pytorch.org/models/resnext101_64x4d-173b62eb.pth ）。

## 步骤

1. **浮点模型**：每个发布模型包所用的浮点 ONNX 都在 `assets/` 下，配置中的 `model_path` 指向它。需要时可用下列脚本从上游权重重新导出。
2. **校准数据**：校准数据不随仓库提供，请自行准备，放到配置中 `input_data_set_path` 指定的目录（见下表“校准输入”列）：`image_folder_data_reader` 用图像，`npy_folder_data_reader` 用 `.npy` 文件。标为“随机”的配置使用 `random_data_reader`，不需要数据。分段模型的后续段，校准数据是前一段对同一批输入的量化输出。
3. **编译**　在已安装 BSTNNX 8.3.1 的主机环境中，从仓库根目录执行以下命令。

```bash
cd conversion
bstnnx_run --config configs/a1000/resnext101_32x8d-a1000/classify.yaml
bstnnx_run --config configs/c1200/resnext101_32x8d-c1200/classify.yaml
```

4. **验证产物**　将新生成的模型包保存在独立目录中验证，保留发布包及原始校验值。维护者发布新版本时再一起更新模型、配置、校验清单和测试报告。

脚本与配置中的路径均相对于 `conversion/`；导出脚本默认上游代码、权重与中间文件位于 `./work/`，请按实际环境调整。

## 脚本

- [`calibration_list.txt`](./calibration_list.txt)
- [`export_onnx_cls.py`](./export_onnx_cls.py)：Export torchvision (googlenet, resnet18/34, resnext*) and timm (repvit*) ImageNet models to static ONNX。
- [`prep_calib_images.py`](./prep_calib_images.py)：Build the calibration image folder that bstnnx_run reads without resizing。

## 编译配置

| 平台 | 包目录 | 配置 | 浮点模型（`model_path`） | 随附 | 校准输入 |
|-|-|-|-|-|-|
| NX-3000-D008-M | `resnext101_32x8d-a1000` | [configs/a1000/resnext101_32x8d-a1000/classify.yaml](configs/a1000/resnext101_32x8d-a1000/classify.yaml) | `./assets/resnext101_32x8d/resnext101_32x8d.onnx` | 是 | 图像 `./calibration_images/resnext101_32x8d` |
| NX-5000-D016-M | `resnext101_32x8d-c1200` | [configs/c1200/resnext101_32x8d-c1200/classify.yaml](configs/c1200/resnext101_32x8d-c1200/classify.yaml) | `./assets/resnext101_32x8d/resnext101_32x8d.onnx` | 是 | 图像 `./calibration_images/resnext101_32x8d` |
| NX-3000-D008-M | `resnext101_64x4d-a1000` | [configs/a1000/resnext101_64x4d-a1000/classify.yaml](configs/a1000/resnext101_64x4d-a1000/classify.yaml) | `./assets/resnext101_64x4d/resnext101_64x4d.onnx` | 是 | 图像 `./calibration_images/resnext101_64x4d` |
| NX-5000-D016-M | `resnext101_64x4d-c1200` | [configs/c1200/resnext101_64x4d-c1200/classify.yaml](configs/c1200/resnext101_64x4d-c1200/classify.yaml) | `./assets/resnext101_64x4d/resnext101_64x4d.onnx` | 是 | 图像 `./calibration_images/resnext101_64x4d` |
| NX-3000-D008-M | `resnext50_32x4d_v1-a1000` | [configs/a1000/resnext50_32x4d_v1-a1000/classify.yaml](configs/a1000/resnext50_32x4d_v1-a1000/classify.yaml) | `./assets/resnext50_32x4d_v1/resnext50_32x4d_v1.onnx` | 是 | 图像 `./calibration_images/resnext50_32x4d_v1` |
| NX-5000-D016-M | `resnext50_32x4d_v1-c1200` | [configs/c1200/resnext50_32x4d_v1-c1200/classify.yaml](configs/c1200/resnext50_32x4d_v1-c1200/classify.yaml) | `./assets/resnext50_32x4d_v1/resnext50_32x4d_v1.onnx` | 是 | 图像 `./calibration_images/resnext50_32x4d_v1` |
| NX-3000-D008-M | `resnext50_32x4d_v2-a1000` | [configs/a1000/resnext50_32x4d_v2-a1000/classify.yaml](configs/a1000/resnext50_32x4d_v2-a1000/classify.yaml) | `./assets/resnext50_32x4d_v2/resnext50_32x4d_v2.onnx` | 是 | 图像 `./calibration_images/resnext50_32x4d_v2` |
| NX-5000-D016-M | `resnext50_32x4d_v2-c1200` | [configs/c1200/resnext50_32x4d_v2-c1200/classify.yaml](configs/c1200/resnext50_32x4d_v2-c1200/classify.yaml) | `./assets/resnext50_32x4d_v2/resnext50_32x4d_v2.onnx` | 是 | 图像 `./calibration_images/resnext50_32x4d_v2` |

## 输入格式

各配置中的 `Quant.inputs[].image_process_config` 定义了编译后模型在 NPU 上执行的颜色转换、均值与缩放。运行时按包内 `.meta` 描述送入原始的平面 uint8 图像，不能重复这些步骤。
