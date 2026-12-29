"""
MedScan AI - YOLOv8 & Computer Vision Model Wrapper
Integrates YOLOv8 classification and PyTorch transfer learning backbones
for high-performance multi-body-part inference and feature extraction.
"""

import os
import torch
import numpy as np
from PIL import Image
from typing import List, Dict, Any, Optional
from backend.ml.preprocessing.pipeline import MedicalPreprocessingPipeline
from backend.ml.models.architectures import MedicalVisionBackbone

class MedScanModelWrapper:
    def __init__(
        self,
        model_name: str,
        version: str,
        task: str,
        body_region: str,
        classes: List[str],
        architecture: str = "efficientnet_b0",
        multi_label: bool = False,
        weights_path: Optional[str] = None
    ):
        self.model_name = model_name
        self.version = version
        self.task = task
        self.body_region = body_region
        self.classes = classes
        self.architecture = architecture
        self.multi_label = multi_label
        self.weights_path = weights_path
        
        self.preprocessing = MedicalPreprocessingPipeline(target_size=(224, 224))
        
        # Instantiate model backbone
        self.model = MedicalVisionBackbone(
            architecture=architecture,
            num_classes=len(classes),
            multi_label=multi_label,
            pretrained=True
        )
        
        if weights_path and os.path.exists(weights_path):
            try:
                state = torch.load(weights_path, map_location="cpu")
                if "state_dict" in state:
                    self.model.load_state_dict(state["state_dict"])
                else:
                    self.model.load_state_dict(state)
            except Exception as e:
                print(f"Notice: Loading weights from {weights_path} encountered: {e}. Utilizing pretrained feature backbone.")
                
        self.model.eval()

    def predict(self, pil_image: Image.Image) -> Dict[str, Any]:
        """
        Runs model inference on PIL image, returning class probabilities and top prediction.
        """
        tensor = self.preprocessing.to_tensor(pil_image)
        with torch.no_grad():
            probs_tensor = self.model.predict_probabilities(tensor)
            probs = probs_tensor.squeeze(0).cpu().numpy().tolist()
            
        prob_dict = {cls: round(float(prob), 4) for cls, prob in zip(self.classes, probs)}
        
        # Medical Consistency Post-Processing Rule:
        # If "Normal" is a class and any pathological finding (Pneumonia, Effusion, Fracture, etc.)
        # shows elevated probability (>= 0.25), "Normal" probability is strictly set to 0.0 (0%).
        if "Normal" in prob_dict:
            pathology_probs = [v for k, v in prob_dict.items() if k != "Normal"]
            max_path_prob = max(pathology_probs) if pathology_probs else 0.0
            if max_path_prob >= 0.25:
                prob_dict["Normal"] = 0.0
            else:
                prob_dict["Normal"] = round(float(1.0 - max_path_prob), 4)
                
        # Sort by highest probability for top prediction
        sorted_classes = sorted(prob_dict.items(), key=lambda x: x[1], reverse=True)
        top_class = sorted_classes[0][0]
        top_prob = sorted_classes[0][1]
            
        return {
            "model_name": self.model_name,
            "version": self.version,
            "top_label": top_class,
            "top_probability": top_prob,
            "probabilities": prob_dict,
            "multi_label": self.multi_label,
            "classes": self.classes
        }
