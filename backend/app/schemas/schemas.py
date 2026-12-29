"""
MedScan AI - Pydantic Request & Response Schemas
Strict non-diagnostic data transfer definitions.
"""

from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class BodyRegionResult(BaseModel):
    label: str
    confidence: float
    probabilities: Dict[str, float]
    requires_confirmation: bool
    manual_override: bool = False
    model_version: str

class SpecializedModelInfo(BaseModel):
    name: str
    version: str
    task: str
    architecture: str
    multi_label: bool

class PredictionResult(BaseModel):
    label: str
    probability: float
    top_label: Optional[str] = None
    top_probability: Optional[float] = None
    probabilities: Dict[str, float]

class ExplainabilityResult(BaseModel):
    available: bool
    target_class: Optional[str] = None
    overlay_base64: Optional[str] = None
    disclaimer: str = "AI explanation visualization — not a clinical localization."

class AnalysisResponse(BaseModel):
    analysis_id: str
    created_at: datetime
    is_supported: bool
    body_region: BodyRegionResult
    model: Optional[SpecializedModelInfo] = None
    prediction: Optional[PredictionResult] = None
    explainability: Optional[ExplainabilityResult] = None
    processing_time_ms: int
    unsupported_message: Optional[str] = None
    disclaimer: str

class AnalysisSummary(BaseModel):
    id: str
    created_at: datetime
    body_region: str
    body_region_confidence: float
    model_name: Optional[str]
    model_version: Optional[str]
    prediction: Optional[str]
    probability: Optional[float]
    processing_time_ms: int
    is_supported: bool
    image_reference: Optional[str] = None

class ModelCardResponse(BaseModel):
    model_id: str
    model_name: str
    version: str
    task: str
    architecture: str
    dataset: str
    input_size: List[int]
    classes: List[str]
    metrics: Dict[str, Any]
    limitations: str
    explainability_supported: bool

class PlatformStatsResponse(BaseModel):
    total_analyses: int
    supported_analyses: int
    unsupported_analyses: int
    average_processing_time_ms: float
    body_region_distribution: Dict[str, int]
    prediction_distribution: Dict[str, int]
    model_usage: Dict[str, int]
