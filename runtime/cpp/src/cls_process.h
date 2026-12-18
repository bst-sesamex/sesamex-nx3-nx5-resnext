/*******************************************************************************
 * Copyright (c) 2026, Black Sesame Technologies Inc.
 *
 * SPDX-License-Identifier: MIT
 ******************************************************************************/
#ifndef CLS_PROCESS_H
#define CLS_PROCESS_H

#include <cstdint>
#include <string>
#include <vector>

#include <opencv2/core.hpp>

#include "bsnn.h"

class BSNN_MODEL;

namespace cls {

constexpr int kInputSize = 224;     // model input W = H
constexpr int kResizeShort = 224;   // short side -> 224, center crop 224x224
constexpr int kNumClasses = 1000;   // ImageNet-1k

struct Prediction {
    int class_id;
    float probability;
};

// OpenCV BGR image -> model input buffer, identical to runtime/python/cls_process.py preprocess():
//   short side -> 224 with floor(x + 0.5) rounding (INTER_LINEAR), center crop 224x224 at
//   offset (size - 224) / 2, BGR planar UINT8 with the row pitch reported by the model (256).
// The model is compiled with source_image_format BGR / target_image_format RGB and scale 1/256;
// ImageNet mean/std are folded into the ONNX (conversion/export_onnx_cls.py).
bool preprocess(const cv::Mat& bgr, const bsnn_tensor_attr& attr,
                std::vector<uint8_t>& buf, std::string& error);

// Dequantize the INT8 logits (scale queried from BSNN) and return Top-K. Ties keep the
// smaller class id first, like np.argsort(kind="stable") in cls_process.py.
std::vector<Prediction> postprocess(const BSNN_MODEL& model, int top_k,
                                    std::string& error);

// datasets/imagenet/imagenet_classes.txt: "<synset>\t<name, ...>" per line.
// Returns the first name of each class, or an empty vector if unreadable.
std::vector<std::string> load_class_names(const std::string& path);

// Draw the Top-1 label and confidence on a copy of the image.
cv::Mat draw_result(const cv::Mat& bgr, const Prediction& top1,
                    const std::string& name);

}  // namespace cls

#endif
