from typing import Dict, Any, List

class ThreatFusionEngine:
    """
    Merges outputs from all agents into a unified threat metric.
    """
    @staticmethod
    def fuse(agent_outputs: Dict[str, Any]) -> Dict[str, Any]:
        # Weighted scoring model
        weights = {
            "audio": 0.30,
            "vision": 0.35,
            "motion": 0.15,
            "gps": 0.10,
            "online": 0.10
        }

        audio_res = agent_outputs.get("audio", {})
        vision_res = agent_outputs.get("vision", {})
        motion_res = agent_outputs.get("motion", {})
        gps_res = agent_outputs.get("gps", {})
        online_res = agent_outputs.get("online", {})

        # Extract risk scores
        r_audio = audio_res.get("risk", 0)
        r_vision = vision_res.get("risk", 0)
        r_motion = motion_res.get("risk", 0)
        r_gps = gps_res.get("risk", 0)
        r_online = online_res.get("risk", 0)

        # Apply weights
        fused_score = int(
            (r_audio * weights["audio"]) +
            (r_vision * weights["vision"]) +
            (r_motion * weights["motion"]) +
            (r_gps * weights["gps"]) +
            (r_online * weights["online"])
        )

        # Highlight primary indicators
        indicators = []
        if r_audio > 50: indicators.append(f"Acoustic Alarm: {audio_res.get('event')}")
        if r_vision > 50: indicators.append("Visual Threat Detected")
        if r_motion > 50: indicators.append(f"Kinematic Event: {motion_res.get('event')}")
        if r_online > 50: indicators.append(f"Digital Exploit Flagged: {online_res.get('category')}")

        return {
            "fused_score": min(100, max(0, fused_score)),
            "risk_indicators": indicators,
            "breakdown": {
                "audio": r_audio,
                "vision": r_vision,
                "motion": r_motion,
                "gps": r_gps,
                "online": r_online
            }
        }