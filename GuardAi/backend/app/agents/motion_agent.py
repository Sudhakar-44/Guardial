import math
from typing import Dict, Any

class MotionAgent:
    """
    Parses and checks physical kinematics and device motion.
    Runs high-g threshold checks on the incoming data.
    """
    def __init__(self):
        pass

    def analyze(self, accel: Dict[str, float] | None, gyro: Dict[str, float] | None) -> Dict[str, Any]:
        if not accel:
            return {"event": "STILL", "risk": 0, "evidence": "No movement telemetry provided"}

        x, y, z = accel.get("x", 0.0), accel.get("y", 0.0), accel.get("z", 9.8)
        # Calculate total spatial G-Force vector magnitude
        g_force = math.sqrt(x*x + y*y + z*z) / 9.80665

        # Check rotational values if available
        rot = 0.0
        if gyro:
            rx, ry, rz = gyro.get("x", 0.0), gyro.get("y", 0.0), gyro.get("z", 0.0)
            rot = math.sqrt(rx*rx + ry*ry + rz*rz)

        if g_force > 6.0:
            return {
                "event": "PHONE_SNATCHING",
                "risk": 95,
                "evidence": f"Sudden high G-force impulse detected: {g_force:.2f}G"
            }
        elif g_force > 3.0:
            return {
                "event": "RUNNING_VIOLENTLY",
                "risk": 50,
                "evidence": f"Elevated physical telemetry: {g_force:.2f}G with rotational velocity of {rot:.2f} rad/s"
            }
        elif g_force < 0.2:
            return {
                "event": "FREE_FALL",
                "risk": 70,
                "evidence": f"Kinematic freefall detected: {g_force:.2f}G"
            }

        return {"event": "STABILIZED", "risk": 10, "evidence": "Normal movement pattern detected"}