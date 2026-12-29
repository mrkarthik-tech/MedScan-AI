"""
MedScan AI - Automated Integration & Unit Test Suite
Tests image validation, body region routing, Grad-CAM generation,
FastAPI endpoints, and database CRUD.
"""

import io
import pytest
from PIL import Image
from fastapi.testclient import TestClient
import numpy as np

from backend.main import app
from backend.ml.preprocessing.validator import ImageQualityValidator
from backend.ml.preprocessing.pipeline import MedicalPreprocessingPipeline
from backend.ml.models.yolo_classifier import MedScanModelWrapper
from backend.ml.routing.model_router import MedScanModelRouter
from backend.ml.explainability.gradcam import GradCAMExplainer
from backend.ml.evaluation.metrics import ModelEvaluator
from backend.app.services.analysis_service import analysis_service

client = TestClient(app)

def create_dummy_xray_image(width=224, height=224, mean_lum=100) -> Image.Image:
    """Helper creating a test synthetic radiography image."""
    arr = np.random.normal(mean_lum, 20, (height, width)).astype(np.uint8)
    return Image.fromarray(arr, mode='L')

def test_image_quality_validator_valid():
    validator = ImageQualityValidator()
    img = create_dummy_xray_image(224, 224, mean_lum=100)
    is_valid, reason, metrics = validator.validate_image(img)
    assert is_valid is True
    assert "sharpness_score" in metrics

def test_image_quality_validator_reject_low_res():
    validator = ImageQualityValidator(min_width=128, min_height=128)
    tiny_img = create_dummy_xray_image(64, 64)
    is_valid, reason, _ = validator.validate_image(tiny_img)
    assert is_valid is False
    assert "resolution too low" in reason

def test_image_quality_validator_reject_black_image():
    validator = ImageQualityValidator(min_mean_luminance=10.0)
    black_img = Image.fromarray(np.zeros((224, 224), dtype=np.uint8), mode='L')
    is_valid, reason, _ = validator.validate_image(black_img)
    assert is_valid is False
    assert "underexposed" in reason

def test_medical_preprocessing_pipeline():
    pipeline = MedicalPreprocessingPipeline(target_size=(224, 224))
    img = create_dummy_xray_image(300, 300)
    tensor = pipeline.to_tensor(img)
    assert tensor.shape == (1, 3, 224, 224)

def test_model_wrapper_inference():
    classes = ["Normal", "Fracture", "Dislocation"]
    wrapper = MedScanModelWrapper(
        model_name="Test-Model",
        version="v1.0",
        task="Testing",
        body_region="KNEE",
        classes=classes,
        architecture="efficientnet_b0"
    )
    img = create_dummy_xray_image(224, 224)
    pred = wrapper.predict(img)
    assert pred["top_label"] in classes
    assert 0.0 <= pred["top_probability"] <= 1.0
    assert len(pred["probabilities"]) == len(classes)

def test_model_router_supported_region():
    img = create_dummy_xray_image(224, 224)
    result = analysis_service.router.route_and_predict(img, manual_region="CHEST")
    assert result["is_supported"] is True
    assert result["body_region"]["label"] == "CHEST"
    assert result["specialized_model"]["name"] == "MedScan-Chest-DenseNet"
    assert "prediction" in result

def test_model_router_unsupported_region_fallback():
    img = create_dummy_xray_image(224, 224)
    result = analysis_service.router.route_and_predict(img, manual_region="SPINE")
    assert result["is_supported"] is False
    assert result["body_region"]["label"] == "SPINE"
    assert result["specialized_model"] is None
    assert "not currently available" in result["unsupported_message"]

def test_gradcam_explainer():
    img = create_dummy_xray_image(224, 224)
    explainer = analysis_service.explainers["chest_model"]
    res = explainer.generate_heatmap(img)
    assert res["available"] is True
    assert "overlay_base64" in res
    assert res["disclaimer"] == "AI explanation visualization — not a clinical localization."

def test_model_evaluator_metrics():
    evaluator = ModelEvaluator(["Normal", "Pneumonia"])
    y_true = np.array([0, 1, 0, 1, 0, 1])
    y_pred = np.array([0, 1, 0, 0, 0, 1])
    metrics = evaluator.compute_metrics(y_true, y_pred)
    assert "macro_sensitivity" in metrics
    assert "macro_specificity" in metrics
    assert "confusion_matrix" in metrics

def test_api_health():
    res = client.get("/api/v1/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert "disclaimer" in data

def test_api_list_models():
    res = client.get("/api/v1/models")
    assert res.status_code == 200
    data = res.json()
    assert isinstance(data, list)
    assert len(data) >= 1

def test_api_analyze_pipeline():
    img = create_dummy_xray_image(224, 224)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    
    res = client.post(
        "/api/v1/analyze",
        files={"file": ("test_chest.png", buf, "image/png")},
        data={"manual_region": "CHEST"}
    )
    assert res.status_code == 200
    data = res.json()
    assert "analysis_id" in data
    assert data["body_region"]["label"] == "CHEST"
    assert data["is_supported"] is True
    assert "prediction" in data
    assert data["prediction"]["top_label"] is not None
    assert "disclaimer" in data

def test_api_analyze_unsupported_region():
    img = create_dummy_xray_image(224, 224)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    
    res = client.post(
        "/api/v1/analyze",
        files={"file": ("test_spine.png", buf, "image/png")},
        data={"manual_region": "SPINE"}
    )
    assert res.status_code == 200
    data = res.json()
    assert data["is_supported"] is False
    assert "not currently available" in data["unsupported_message"]
