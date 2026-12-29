"""
MedScan AI - FastAPI v1 Router & API Endpoints
Comprehensive REST API for medical imaging inference, explainability,
history management, and PDF research reports.
"""

import os
from typing import List, Optional
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, Response
from fastapi.responses import Response, FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import desc, func

from backend.app.core.config import settings
from backend.app.db.session import get_db
from backend.app.models.entities import AnalysisEntity
from backend.app.schemas.schemas import (
    AnalysisResponse,
    AnalysisSummary,
    ModelCardResponse,
    PlatformStatsResponse,
    BodyRegionResult
)
from backend.app.services.analysis_service import analysis_service
from backend.app.services.pdf_report import generate_analysis_pdf

router = APIRouter()

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_xray(
    file: UploadFile = File(...),
    manual_region: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """
    Executes the complete MedScan AI pipeline:
    Image Validation -> Body Region Detection -> Model Routing -> Inference -> Grad-CAM -> Persistence.
    """
    filename_lower = (file.filename or "").lower()
    is_valid_mime = file.content_type and (file.content_type.startswith("image/") or file.content_type == "application/octet-stream")
    is_valid_ext = any(filename_lower.endswith(ext) for ext in [".png", ".jpg", ".jpeg", ".webp", ".bmp", ".dcm", ".dicom"])
    if not (is_valid_mime or is_valid_ext):
        raise HTTPException(status_code=400, detail="Uploaded file must be a valid image (PNG, JPEG, DICOM-converted).")
        
    contents = await file.read()
    if len(contents) > 25 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Image file exceeds maximum allowable size of 25MB.")
        
    try:
        result = analysis_service.process_analysis(
            image_bytes=contents,
            filename=file.filename,
            manual_region=manual_region,
            db=db
        )
        return result
    except ValueError as ve:
        raise HTTPException(status_code=422, detail=str(ve))
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")

@router.post("/body-region")
async def detect_body_region_only(
    file: UploadFile = File(...)
):
    """Classifies the body region of an uploaded X-ray without invoking specialized models."""
    filename_lower = (file.filename or "").lower()
    is_valid_mime = file.content_type and (file.content_type.startswith("image/") or file.content_type == "application/octet-stream")
    is_valid_ext = any(filename_lower.endswith(ext) for ext in [".png", ".jpg", ".jpeg", ".webp", ".bmp", ".dcm", ".dicom"])
    if not (is_valid_mime or is_valid_ext):
        raise HTTPException(status_code=400, detail="Uploaded file must be an image.")
    contents = await file.read()
    
    try:
        from PIL import Image
        import io
        pil_img = Image.open(io.BytesIO(contents))
        is_valid, reason, _ = analysis_service.validator.validate_image(pil_img)
        if not is_valid:
            raise HTTPException(status_code=422, detail=reason)
            
        region_info = analysis_service.router.detect_body_region(pil_img)
        return region_info
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/models", response_model=List[ModelCardResponse])
def list_models():
    """Returns documentation and offline benchmark metrics for all registered AI models."""
    import json
    models_dir = settings.MODELS_DIR
    model_cards = []
    
    for sub in ["body_region", "chest", "fracture", "knee"]:
        meta_path = os.path.join(models_dir, sub, "v1", "metadata.json")
        if os.path.exists(meta_path):
            with open(meta_path, "r") as f:
                card_data = json.load(f)
                model_cards.append(ModelCardResponse(
                    model_id=card_data.get("model_id", sub),
                    model_name=card_data.get("model_name", sub),
                    version=card_data.get("version", "v1.0.0"),
                    task=card_data.get("task", ""),
                    architecture=card_data.get("architecture", "efficientnet_b0"),
                    dataset=card_data.get("dataset", ""),
                    input_size=card_data.get("input_size", [224, 224]),
                    classes=card_data.get("classes", []),
                    metrics=card_data.get("metrics", {}),
                    limitations=card_data.get("limitations", ""),
                    explainability_supported=card_data.get("explainability_supported", True)
                ))
    return model_cards

@router.get("/history", response_model=List[AnalysisSummary])
def get_analysis_history(
    limit: int = 50,
    offset: int = 0,
    region: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Retrieves chronological analysis history."""
    query = db.query(AnalysisEntity)
    if region:
        query = query.filter(AnalysisEntity.body_region == region.upper())
    records = query.order_by(desc(AnalysisEntity.created_at)).offset(offset).limit(limit).all()
    
    return [
        AnalysisSummary(
            id=r.id,
            created_at=r.created_at,
            body_region=r.body_region,
            body_region_confidence=r.body_region_confidence,
            model_name=r.model_name,
            model_version=r.model_version,
            prediction=r.prediction,
            probability=r.probability,
            processing_time_ms=r.processing_time_ms,
            is_supported=r.is_supported,
            image_reference=r.image_reference
        ) for r in records
    ]

@router.get("/history/{analysis_id}")
def get_analysis_detail(analysis_id: str, db: Session = Depends(get_db)):
    """Retrieves full analysis records including probabilities and Grad-CAM data."""
    record = db.query(AnalysisEntity).filter(AnalysisEntity.id == analysis_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Analysis record not found.")
    return {
        "id": record.id,
        "created_at": record.created_at,
        "body_region": record.body_region,
        "body_region_confidence": record.body_region_confidence,
        "manual_region_override": record.manual_region_override,
        "model_name": record.model_name,
        "model_version": record.model_version,
        "task": record.task,
        "prediction": record.prediction,
        "probability": record.probability,
        "probabilities": record.probabilities,
        "processing_time_ms": record.processing_time_ms,
        "image_reference": record.image_reference,
        "explanation_reference": record.explanation_reference,
        "is_supported": record.is_supported,
        "unsupported_message": record.unsupported_message,
        "disclaimer": settings.DISCLAIMER_TEXT
    }

@router.delete("/history/{analysis_id}")
def delete_analysis(analysis_id: str, db: Session = Depends(get_db)):
    """Deletes an analysis record and associated stored image to support data minimization."""
    record = db.query(AnalysisEntity).filter(AnalysisEntity.id == analysis_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Analysis record not found.")
        
    if record.image_reference:
        img_path = os.path.join(settings.STORAGE_DIR, record.image_reference)
        if os.path.exists(img_path):
            try:
                os.remove(img_path)
            except Exception:
                pass
                
    db.delete(record)
    db.commit()
    return {"status": "deleted", "id": analysis_id}

@router.get("/reports/{analysis_id}/pdf")
def export_research_pdf(analysis_id: str, db: Session = Depends(get_db)):
    """Generates and downloads a standardized research analysis PDF report."""
    record = db.query(AnalysisEntity).filter(AnalysisEntity.id == analysis_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Analysis not found.")
        
    img_bytes = b""
    if record.image_reference:
        img_path = os.path.join(settings.STORAGE_DIR, record.image_reference)
        if os.path.exists(img_path):
            with open(img_path, "rb") as f:
                img_bytes = f.read()
                
    pdf_bytes = generate_analysis_pdf(
        analysis_dict={
            "id": record.id,
            "created_at": record.created_at.strftime("%Y-%m-%d %H:%M:%S UTC"),
            "body_region": record.body_region,
            "body_region_confidence": record.body_region_confidence,
            "model_name": record.model_name,
            "model_version": record.model_version,
            "prediction": record.prediction,
            "probability": record.probability,
            "probabilities": record.probabilities,
            "processing_time_ms": record.processing_time_ms
        },
        original_image_bytes=img_bytes,
        overlay_b64=record.explanation_reference
    )
    
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=MedScan_Analysis_{analysis_id[:8]}.pdf"}
    )

@router.get("/stats", response_model=PlatformStatsResponse)
def get_platform_stats(db: Session = Depends(get_db)):
    """Provides application usage statistics and inference turnaround metrics."""
    total = db.query(AnalysisEntity).count()
    supported = db.query(AnalysisEntity).filter(AnalysisEntity.is_supported == True).count()
    unsupported = total - supported
    
    avg_time = db.query(func.avg(AnalysisEntity.processing_time_ms)).scalar() or 0.0
    
    # Region distribution
    region_counts = db.query(AnalysisEntity.body_region, func.count(AnalysisEntity.id)).group_by(AnalysisEntity.body_region).all()
    region_dist = {r[0]: r[1] for r in region_counts}
    
    # Prediction distribution
    pred_counts = db.query(AnalysisEntity.prediction, func.count(AnalysisEntity.id)).filter(AnalysisEntity.prediction != None).group_by(AnalysisEntity.prediction).all()
    pred_dist = {p[0]: p[1] for p in pred_counts}
    
    # Model usage
    model_counts = db.query(AnalysisEntity.model_name, func.count(AnalysisEntity.id)).filter(AnalysisEntity.model_name != None).group_by(AnalysisEntity.model_name).all()
    model_dist = {m[0]: m[1] for m in model_counts}
    
    return PlatformStatsResponse(
        total_analyses=total,
        supported_analyses=supported,
        unsupported_analyses=unsupported,
        average_processing_time_ms=round(float(avg_time), 2),
        body_region_distribution=region_dist,
        prediction_distribution=pred_dist,
        model_usage=model_dist
    )

@router.get("/health")
def health_check():
    """System health & readiness check."""
    return {
        "status": "healthy",
        "service": "MedScan AI Platform API",
        "version": "1.0.0",
        "supported_body_regions": list(analysis_service.router.supported_routing.keys()),
        "disclaimer": settings.DISCLAIMER_TEXT
    }
