import cv2
import numpy as np
import base64
from typing import Dict, Any
from ultralytics import YOLO

class VisionAgent:
    """
    Runs computer vision detection on incoming camera frames.
    Uses YOLO11 for on-server threat object classification (weapons, scissors, tools).
    """
    def __init__(self):
        # Fallback to YOLOv8 Nano if custom YOLO11 is still compiling
        self.model = YOLO("yolov8n.pt") 

    def analyze(self, frame_base64: str | None) -> Dict[str, Any]:
        if not frame_base64:
            return {"weapon": False, "confidence": 1.0, "risk": 0, "evidence": "No video telemetry transmitted"}

        try:
            img_bytes = base64.b64decode(frame_base64)
            nparr = np.frombuffer(img_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if img is None:
                return {"weapon": False, "confidence": 0.0, "risk": 0, "evidence": "Failed to decode frame"}

            results = self.model(img, verbose=False)
            detected_threats = []
            max_threat_risk = 0

            # Map YOLO class outputs to threats
            for result in results:
                for box in result.boxes:
                    cls_id = int(box.cls[0])
                    conf = float(box.conf[0])
                    name = self.model.names[cls_id]

                    if name in ["knife", "scissors", "baseball bat", "gun"]:
                        detected_threats.append(f"{name} ({conf:.2f})")
                        max_threat_risk = max(max_threat_risk, int(conf * 100))

            if detected_threats:
                return {
                    "weapon": True,
                    "confidence": float(np.mean([float(box.conf[0]) for box in result.boxes])),
                    "risk": max_threat_risk,
                    "evidence": f"Identified weapons in viewport: {', '.join(detected_threats)}"
                }

            return {"weapon": False, "confidence": 0.95, "risk": 5, "evidence": "No hostile target entities visible"}
        except Exception as e:
            return {"weapon": False, "confidence": 0.0, "risk": 0, "evidence": f"Processing error: {str(e)}"}