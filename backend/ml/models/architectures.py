"""
MedScan AI - Deep Learning & YOLOv8 Computer Vision Architectures
Modular PyTorch & YOLOv8 architectures with transfer learning backbones
and feature extraction layers for multi-body-part X-ray analysis.
"""

import torch
import torch.nn as nn
import torchvision.models as models
from typing import List, Dict, Any, Optional

class MedicalVisionBackbone(nn.Module):
    """
    Modular Convolutional / Deep Learning Backbone with configurable architecture
    (EfficientNet-B0, ResNet-50, DenseNet-121) and custom medical classification head.
    """
    def __init__(
        self,
        architecture: str = "efficientnet_b0",
        num_classes: int = 15,
        multi_label: bool = False,
        pretrained: bool = True
    ):
        super().__init__()
        self.architecture = architecture
        self.num_classes = num_classes
        self.multi_label = multi_label
        
        if architecture == "efficientnet_b0":
            weights = models.EfficientNet_B0_Weights.DEFAULT if pretrained else None
            base = models.efficientnet_b0(weights=weights)
            in_features = base.classifier[1].in_features
            base.classifier = nn.Identity()
            self.backbone = base
            self.head = nn.Sequential(
                nn.Dropout(p=0.25),
                nn.Linear(in_features, 256),
                nn.SiLU(),
                nn.Dropout(p=0.2),
                nn.Linear(256, num_classes)
            )
            self.target_conv_layer = self.backbone.features[-1]
            
        elif architecture == "densenet121":
            weights = models.DenseNet121_Weights.DEFAULT if pretrained else None
            base = models.densenet121(weights=weights)
            in_features = base.classifier.in_features
            base.classifier = nn.Identity()
            self.backbone = base
            self.head = nn.Sequential(
                nn.Dropout(p=0.3),
                nn.Linear(in_features, 256),
                nn.ReLU(),
                nn.Linear(256, num_classes)
            )
            self.target_conv_layer = self.backbone.features[-1]
            
        else: # resnet50 fallback
            weights = models.ResNet50_Weights.DEFAULT if pretrained else None
            base = models.resnet50(weights=weights)
            in_features = base.fc.in_features
            base.fc = nn.Identity()
            self.backbone = base
            self.head = nn.Sequential(
                nn.Dropout(p=0.25),
                nn.Linear(in_features, 256),
                nn.ReLU(),
                nn.Linear(256, num_classes)
            )
            self.target_conv_layer = self.backbone.layer4[-1]

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        features = self.backbone(x)
        if isinstance(features, torch.Tensor) and features.dim() > 2:
            features = torch.flatten(features, 1)
        logits = self.head(features)
        return logits

    def predict_probabilities(self, x: torch.Tensor) -> torch.Tensor:
        logits = self.forward(x)
        if self.multi_label:
            return torch.sigmoid(logits)
        else:
            return torch.softmax(logits, dim=-1)
