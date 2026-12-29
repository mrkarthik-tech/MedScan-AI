"""
MedScan AI - Analysis Orchestrator & Business Service Layer
Coordinates image quality validation, model routing, deep learning inference,
Grad-CAM explainability, and database persistence.
"""

import os
import io
import time
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, Optional, List
from PIL import Image
from sqlalchemy.orm import Session
import json

from backend.app.core.config import settings
from backend.app.models.entities import AnalysisEntity, ModelVersionEntity
from backend.ml.preprocessing.validator import ImageQualityValidator
from backend.ml.models.yolo_classifier import MedScanModelWrapper
from backend.ml.routing.model_router import MedScanModelRouter
from backend.ml.explainability.gradcam import GradCAMExplainer

class AnalysisService:
    def __init__(self):
        self.validator = ImageQualityValidator()
        self._init_models()

    def _init_models(self):
        """Initializes and loads all deep learning models from the model registry."""
        models_dir = settings.MODELS_DIR
        
        # 1. Body Region Classifier
        body_classes = [
            "CHEST", "HAND", "WRIST", "ELBOW", "SHOULDER", "FOREARM", "ARM",
            "KNEE", "LEG", "ANKLE", "FOOT", "HIP", "PELVIS", "SPINE", "OTHER"
        ]
        body_weights = os.path.join(models_dir, "body_region", "v1", "model.pt")
        self.body_model = MedScanModelWrapper(
            model_name="MedScan-BodyRegion-YOLOv8-EffNet",
            version="v1.0.0",
            task="Body Region Classification",
            body_region="WHOLE_BODY",
            classes=body_classes,
            architecture="efficientnet_b0",
            weights_path=body_weights if os.path.exists(body_weights) else None
        )
        
        # 2. Chest Model
        chest_classes = ["Normal", "Pneumonia", "Pleural Effusion", "Atelectasis", "Pneumothorax"]
        chest_weights = os.path.join(models_dir, "chest", "v1", "model.pt")
        self.chest_model = MedScanModelWrapper(
            model_name="MedScan-Chest-DenseNet",
            version="v1.0.0",
            task="Thoracic Pathology Detection",
            body_region="CHEST",
            classes=chest_classes,
            architecture="densenet121",
            multi_label=True,
            weights_path=chest_weights if os.path.exists(chest_weights) else None
        )
        
        # 3. Musculoskeletal / Fracture Model
        fracture_classes = ["Normal", "Fracture", "Dislocation", "Degenerative Changes"]
        fracture_weights = os.path.join(models_dir, "fracture", "v1", "model.pt")
        self.fracture_model = MedScanModelWrapper(
            model_name="MedScan-BoneFracture-YOLOv8-EffNet",
            version="v1.0.0",
            task="Bone Fracture & Dislocation Detection",
            body_region="MUSCULOSKELETAL",
            classes=fracture_classes,
            architecture="efficientnet_b0",
            weights_path=fracture_weights if os.path.exists(fracture_weights) else None
        )
        
        # Instantiate Router
        self.router = MedScanModelRouter(
            body_region_model=self.body_model,
            chest_model=self.chest_model,
            fracture_model=self.fracture_model,
            confidence_threshold=settings.BODY_REGION_CONFIDENCE_THRESHOLD
        )
        
        # GradCAM Explainers
        self.explainers = {
            "chest_model": GradCAMExplainer(self.chest_model),
            "fracture_model": GradCAMExplainer(self.fracture_model),
            "body_region_model": GradCAMExplainer(self.body_model)
        }

    def process_analysis(
        self,
        image_bytes: bytes,
        filename: str,
        manual_region: Optional[str],
        db: Session
    ) -> Dict[str, Any]:
        """Runs the complete end-to-end medical image analysis pipeline."""
        start_time = time.time()
        analysis_id = str(uuid.uuid4())
        
        # 1. Decode Image
        try:
            pil_image = Image.open(io.BytesIO(image_bytes))
        except Exception:
            raise ValueError("Invalid or corrupted image format. Please upload a PNG, JPEG, or DICOM-derived format.")
            
        # 2. Image Quality Validation
        is_valid, reason, val_metrics = self.validator.validate_image(pil_image)
        if not is_valid:
            raise ValueError(f"Image quality insufficient for analysis: {reason}")
            
        # 3. Model Routing & Prediction
        route_result = self.router.route_and_predict(pil_image, manual_region=manual_region)
        
        # 4. Explainability (Grad-CAM)
        explainability_data = {"available": False, "disclaimer": "AI explanation visualization — not a clinical localization."}
        if route_result["is_supported"] and route_result["specialized_model"]:
            model_key = "chest_model" if route_result["body_region"]["label"] == "CHEST" else "fracture_model"
            explainer = self.explainers.get(model_key)
            if explainer:
                try:
                    explainability_data = explainer.generate_heatmap(pil_image)
                except Exception as e:
                    print(f"Explainability notice: {e}")
                    explainability_data = {"available": False, "disclaimer": "AI explanation visualization — not a clinical localization."}
                    
        elapsed_ms = int((time.time() - start_time) * 1000)
        
        # 5. Persist image to local storage for retrieval
        image_filename = f"{analysis_id}_orig.png"
        image_save_path = os.path.join(settings.STORAGE_DIR, image_filename)
        pil_image.save(image_save_path, "PNG")
        
        # 6. Save Analysis to Database
        pred_data = route_result.get("prediction")
        entity = AnalysisEntity(
            id=analysis_id,
            created_at=datetime.now(timezone.utc),
            body_region=route_result["body_region"]["label"],
            body_region_confidence=route_result["body_region"]["confidence"],
            manual_region_override=route_result["body_region"].get("manual_override", False),
            model_name=route_result["specialized_model"]["name"] if route_result["specialized_model"] else None,
            model_version=route_result["specialized_model"]["version"] if route_result["specialized_model"] else None,
            task=route_result["specialized_model"]["task"] if route_result["specialized_model"] else None,
            prediction=pred_data["top_label"] if pred_data else None,
            probability=pred_data["top_probability"] if pred_data else None,
            probabilities=pred_data["probabilities"] if pred_data else None,
            processing_time_ms=elapsed_ms,
            image_reference=image_filename,
            explanation_reference=explainability_data.get("overlay_base64"),
            is_supported=route_result["is_supported"],
            status="completed" if route_result["is_supported"] else "unsupported_region",
            unsupported_message=route_result.get("unsupported_message")
        )
        db.add(entity)
        db.commit()
        db.refresh(entity)
        
        return {
            "analysis_id": analysis_id,
            "created_at": entity.created_at,
            "is_supported": route_result["is_supported"],
            "body_region": route_result["body_region"],
            "model": route_result.get("specialized_model"),
            "prediction": {
                "label": pred_data["top_label"],
                "probability": pred_data["top_probability"],
                "top_label": pred_data["top_label"],
                "top_probability": pred_data["top_probability"],
                "probabilities": pred_data["probabilities"]
            } if pred_data else None,
            "explainability": explainability_data,
            "processing_time_ms": elapsed_ms,
            "unsupported_message": route_result.get("unsupported_message"),
            "disclaimer": settings.DISCLAIMER_TEXT
        }

analysis_service = AnalysisService()
