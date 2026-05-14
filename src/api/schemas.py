from pydantic import BaseModel
from typing import List, Optional

class YieldInput(BaseModel):
    soil_moisture: float
    temperature: float
    rainfall: float
    fertilizer_used: float
    ndvi: float

class PestDetectionResult(BaseModel):
    class_id: int
    class_name: str
    confidence: float

class RecommendationInput(BaseModel):
    crop_type: str
    soil_type: str
    current_moisture: float
    nitrogen: float
    phosphorus: float
    potassium: float
