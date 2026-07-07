from typing import Dict, Any

class GPSAgent:
    """
    Analyzes spatial coordinates, speeds, and surrounding safe zones.
    """
    def __init__(self):
        pass

    def analyze(self, gps_data: Dict[str, float] | None) -> Dict[str, Any]:
        if not gps_data:
            return {"risk": 10, "nearestPolice": "UNKNOWN", "evidence": "No positioning updates received"}

        lat = gps_data.get("latitude", 0.0)
        lon = gps_data.get("longitude", 0.0)
        speed = gps_data.get("speed", 0.0)

        # Basic spatial zoning (can be integrated with the Google Maps API)
        risk = 15
        evidence = f"User location established at coordinates: {lat:.5f}, {lon:.5f} moving at {speed:.1f} m/s."

        # Simulating unsafe zones
        if speed > 12.0: # Vehicle speed
            risk = 30
            evidence += " Rapid transit speed indicates vehicle movement."

        return {
            "risk": risk,
            "nearestPolice": "1.4 km",
            "evidence": evidence
        }