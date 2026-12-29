"""
MedScan AI - SQLAlchemy ORM Models
Tables: analyses, model_versions, body_regions
"""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, Integer, Boolean, DateTime, JSON, Text
from backend.app.db.session import Base

class AnalysisEntity(Base):
    __tablename__ = "analyses"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    body_region = Column(String(50), nullable=False, index=True)
    body_region_confidence = Column(Float, nullable=False)
    manual_region_override = Column(Boolean, default=False)
    
    model_name = Column(String(100), nullable=True)
    model_version = Column(String(50), nullable=True)
    task = Column(String(100), nullable=True)
    
    prediction = Column(String(100), nullable=True)
    probability = Column(Float, nullable=True)
    probabilities = Column(JSON, nullable=True)
    
    processing_time_ms = Column(Integer, nullable=False, default=0)
    image_reference = Column(String(255), nullable=True)
    explanation_reference = Column(Text, nullable=True)
    
    is_supported = Column(Boolean, default=True)
    status = Column(String(50), default="completed")
    unsupported_message = Column(Text, nullable=True)

class ModelVersionEntity(Base):
    __tablename__ = "model_versions"

    id = Column(String(50), primary_key=True)
    model_name = Column(String(100), nullable=False)
    version = Column(String(50), nullable=False)
    task = Column(String(100), nullable=False)
    body_region = Column(String(50), nullable=False)
    architecture = Column(String(100), nullable=False)
    dataset = Column(String(100), nullable=True)
    metrics = Column(JSON, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class BodyRegionEntity(Base):
    __tablename__ = "body_regions"

    code = Column(String(50), primary_key=True)
    display_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False) # Thoracic, Upper Limb, Lower Limb, Axial, Other
    is_supported = Column(Boolean, default=True)
    specialized_model = Column(String(100), nullable=True)
