import json
from typing import Dict, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from app.config import settings

class GeminiReasoningAgent:
    """
    Uses Gemini 2.5 Flash to analyze the fused data points
    and make structured reasoning decisions.
    """
    def __init__(self):
        # Fallback to mock behavior if no API key is set
        self.llm = None
        if settings.GEMINI_API_KEY != "mock-key-if-missing":
            self.llm = ChatGoogleGenerativeAI(
                model="gemini-2.5-flash",
                google_api_key=settings.GEMINI_API_KEY,
                temperature=0.1
            )

    def evaluate(self, telemetry: Dict[str, Any], fusion: Dict[str, Any]) -> Dict[str, Any]:
        prompt = f"""
        Analyze these fused data points from Guardian AI safety agents.
        Determine if this situation constitutes an emergency requiring SOS activation.

        Telemetry Data:
        {json.dumps(telemetry, indent=2)}

        Agent Calculations & Threat Fusion Score:
        {json.dumps(fusion, indent=2)}

        Respond ONLY with a valid JSON object matching this schema:
        {{
            "emergency": true/false,
            "confidence": 0-100,
            "reason": "Detailed summary explaining why the triggers combined constitute an emergency or false alarm.",
            "action": "SOS" or "STANDBY"
        }}
        """

        if not self.llm:
            # Deterministic local fallback if API key is not configured
            emergency = fusion["fused_score"] > 60
            return {
                "emergency": emergency,
                "confidence": 95 if emergency else 80,
                "reason": f"Fallback: calculated fused score of {fusion['fused_score']} is above threshold",
                "action": "SOS" if emergency else "STANDBY"
            }

        try:
            response = self.llm.invoke(prompt)
            # Handle potential string wrapping in LLM response
            cleaned_content = response.content.strip().replace("```json", "").replace("```", "")
            return json.loads(cleaned_content)
        except Exception as e:
            # Safe default fallback on API error
            emergency = fusion["fused_score"] > 65
            return {
                "emergency": emergency,
                "confidence": 50,
                "reason": f"Heuristic fallback triggered due to LLM error: {str(e)}",
                "action": "SOS" if emergency else "STANDBY"
            }