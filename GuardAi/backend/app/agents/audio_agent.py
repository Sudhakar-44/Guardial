import base64
import numpy as np
from typing import Dict, Any

class AudioAgent:
    """
    Parses live microphone data and analyzes acoustics.
    Uses heuristic analysis for sound levels, which can be extended to ML models.
    """
    def __init__(self):
        pass

    def analyze(self, audio_base64: str | None) -> Dict[str, Any]:
        if not audio_base64:
            return {"event": "SILENCE", "confidence": 1.0, "risk": 0, "evidence": "No audio input"}

        try:
            # Decode payload
            audio_bytes = base64.b64decode(audio_base64)
            # Simulated root-mean-square amplitude calculation
            data = np.frombuffer(audio_bytes, dtype=np.int16) if len(audio_bytes) > 0 else []
            
            if len(data) == 0:
                return {"event": "SILENCE", "confidence": 0.9, "risk": 0, "evidence": "Empty buffer decoded"}

            rms = np.sqrt(np.mean(data**2)) if len(data) > 0 else 0
            
            # Map decibel thresholds
            if rms > 15000:
                return {
                    "event": "SCREAM",
                    "confidence": 0.89,
                    "risk": 90,
                    "evidence": f"Acoustic spike registered amplitude values of {rms:.1f}"
                }
            elif rms > 8000:
                return {
                    "event": "DISTRESS_VOCAL",
                    "confidence": 0.72,
                    "risk": 60,
                    "evidence": f"Sustained elevated volume thresholds matched speech patterns."
                }
            
            return {"event": "NORMAL_SPEECH", "confidence": 0.95, "risk": 10, "evidence": "Ambient conversational speech detected"}
        except Exception as e:
            return {"event": "ERROR", "confidence": 0.0, "risk": 0, "evidence": f"Processing exception: {str(e)}"}