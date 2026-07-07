import re
from typing import List, Dict, Any

class OnlineSafetyAgent:
    """
    Inspects digital communications (e.g., chat/SMS logs) to flag predatory patterns, scams, or extortion.
    """
    def __init__(self):
        # Heuristic triggers
        self.patterns = {
            "SEXTORTION": re.compile(r"(send pic|compromise|leak|pay|photo|video)", re.IGNORECASE),
            "OTP_SCAM": re.compile(r"(otp|verification code|bank block|login now)", re.IGNORECASE),
            "PHISHING": re.compile(r"(unusual login|click link|confirm identity)", re.IGNORECASE)
        }

    def analyze(self, messages: List[str] | None) -> Dict[str, Any]:
        if not messages:
            return {"risk": 0, "category": "NONE", "evidence": "No communication streams analyzed"}

        for message in messages:
            for threat_category, pattern in self.patterns.items():
                if pattern.search(message):
                    return {
                        "risk": 85 if threat_category == "SEXTORTION" else 60,
                        "category": threat_category,
                        "evidence": f"Flagged language pattern in message matching the signature: '{message}'"
                    }

        return {"risk": 10, "category": "NONE", "evidence": "No security anomalies detected in conversations"}