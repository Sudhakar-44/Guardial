from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class TelemetryPayload(BaseModel):
    session_id: str = Field(..., description="Unique tracking identifier")
    audio_base64: Optional[str] = Field(None, description="Raw audio chunk (Optional)")
    camera_frame_base64: Optional[str] = Field(None, description="Raw base64 JPG camera frame (Optional)")
    accelerometer: Optional[Dict[str, float]] = Field(None, description="x, y, z sensor parameters")
    gyroscope: Optional[Dict[str, float]] = Field(None, description="x, y, z rotational parameters")
    gps: Optional[Dict[str, float]] = Field(None, description="lat, lon, speed, heading")
    digital_messages: Optional[List[str]] = Field(None, description="Array of incoming SMS / Chat texts to classify")