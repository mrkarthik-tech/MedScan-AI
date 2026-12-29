"""
MedScan AI - Dynamic Model Router & Region Routing Engine
Intelligently routes radiography images based on body-region classification
and confidence thresholds to specialized deep learning models.
"""

from typing import Dict, Any, Optional
from PIL import Image
from backend.ml.models.yolo_classifier import MedScanModelWrapper

class MedScanModelRouter:
    def __init__(
        self,
        body_region_model: MedScanModelWrapper,
        chest_model: MedScanModelWrapper,
        fracture_model: MedScanModelWrapper,
        confidence_threshold: float = 0.70
    ):
        self.body_region_model = body_region_model
        self.chest_model = chest_model
        self.fracture_model = fracture_model
        self.confidence_threshold = confidence_threshold
        
        # Region to Specialized Model Mapping
        self.supported_routing = {
            "CHEST": {
                "model_key": "chest_model",
                "model": self.chest_model,
                "description": "Chest Radiography Abnormality Model"
            },
            "HAND": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "WRIST": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "ELBOW": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "SHOULDER": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "FOREARM": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "ARM": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "KNEE": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "LEG": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "ANKLE": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "FOOT": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            },
            "HIP": {
                "model_key": "fracture_model",
                "model": self.fracture_model,
                "description": "Musculoskeletal & Fracture Detection Model"
            }
        }
        
        # Unsupported regions for Prototype Version 1
        self.unsupported_regions = ["SPINE", "PELVIS", "OTHER"]

    def detect_body_region(self, pil_image: Image.Image) -> Dict[str, Any]:
        """Runs the Body Region Classification Layer."""
        region_pred = self.body_region_model.predict(pil_image)
        label = region_pred["top_label"]
        conf = region_pred["top_probability"]
        
        requires_confirmation = conf < self.confidence_threshold
        
        return {
            "label": label,
            "confidence": conf,
            "probabilities": region_pred["probabilities"],
            "requires_confirmation": requires_confirmation,
            "model_version": self.body_region_model.version
        }

    def route_and_predict(
        self,
        pil_image: Image.Image,
        manual_region: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Executes complete routing pipeline:
        1. Classifies body region (or accepts manual override)
        2. Routes to specialized model
        3. Returns prediction or unsupported notice
        """
        if manual_region:
            region_label = manual_region.upper()
            region_conf = 1.0
            region_info = {
                "label": region_label,
                "confidence": 1.0,
                "probabilities": {region_label: 1.0},
                "requires_confirmation": False,
                "manual_override": True,
                "model_version": "manual_selection"
            }
        else:
            region_info = self.detect_body_region(pil_image)
            region_label = region_info["label"]
            region_conf = region_info["confidence"]
            region_info["manual_override"] = False

        # Check if region is supported
        if region_label in self.supported_routing:
            route_config = self.supported_routing[region_label]
            target_model = route_config["model"]
            
            # Execute specialized model inference
            pred_results = target_model.predict(pil_image)
            
            return {
                "status": "success",
                "is_supported": True,
                "body_region": region_info,
                "specialized_model": {
                    "name": target_model.model_name,
                    "version": target_model.version,
                    "task": target_model.task,
                    "architecture": target_model.architecture,
                    "multi_label": target_model.multi_label
                },
                "prediction": {
                    "top_label": pred_results["top_label"],
                    "top_probability": pred_results["top_probability"],
                    "probabilities": pred_results["probabilities"]
                },
                "unsupported_message": None
            }
        else:
            # Explicit non-guessing fallback for unsupported regions
            formatted_name = region_label.capitalize()
            message = (
                f"{formatted_name} X-ray detected. A specialized {formatted_name.lower()} "
                f"analysis model is not currently available in this research prototype. "
                f"Please do not interpret this result as a medical diagnosis."
            )
            return {
                "status": "unsupported_region",
                "is_supported": False,
                "body_region": region_info,
                "specialized_model": None,
                "prediction": None,
                "unsupported_message": message
            }
