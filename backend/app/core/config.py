"""
MedScan AI - Configuration & Global Constants
"""

import os
try:
    from pydantic_settings import BaseSettings
except ImportError:
    from pydantic import BaseModel as BaseSettings


class Settings:
    PROJECT_NAME: str = "MedScan AI"
    TAGLINE: str = "AI-assisted medical imaging analysis for research and education."
    API_V1_STR: str = "/api/v1"
    
    # Medical Safety Statement
    DISCLAIMER_TEXT: str = (
        "This AI-generated result is for research and educational purposes only "
        "and is not a medical diagnosis. Always consult a qualified healthcare "
        "professional for medical interpretation."
    )
    
    # Base Directories
    BASE_DIR: str = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    DATA_DIR: str = os.path.join(BASE_DIR, "data")
    MODELS_DIR: str = os.path.join(BASE_DIR, "models")
    STORAGE_DIR: str = os.path.join(BASE_DIR, "storage")
    
    # Database URL - Defaults to SQLite for immediate local plug-and-play, supports PostgreSQL
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{os.path.join(BASE_DIR, 'medscan.db')}")
    
    # Confidence Thresholds
    BODY_REGION_CONFIDENCE_THRESHOLD: float = 0.70
    
    # CORS (override via comma-separated CORS_ORIGINS env var)
    ALLOWED_ORIGINS: list = [
        origin.strip()
        for origin in os.getenv(
            "CORS_ORIGINS",
            "http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173,http://127.0.0.1:3000",
        ).split(",")
        if origin.strip()
    ]

settings = Settings()
os.makedirs(settings.STORAGE_DIR, exist_ok=True)
