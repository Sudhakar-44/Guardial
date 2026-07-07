export interface TelemetryPayload {
  session_id: string;
  audio_base64?: string;
  camera_frame_base64?: string;
  accelerometer?: { x: number; y: number; z: number };
  gyroscope?: { x: number; y: number; z: number };
  gps?: { latitude: number; longitude: number; speed: number; heading: number };
  digital_messages?: string[];
}

export interface AgentResponse {
  session_id: string;
  status: string;
  threat_fusion: {
    fused_score: number;
    risk_indicators: string[];
    breakdown: Record<string, number>;
  };
  reasoning: {
    emergency: boolean;
    confidence: number;
    reason: string;
    action: string;
  };
  actions: {
    dispatched: boolean;
    channels_notified: string[];
    dispatch_meta?: {
       reason: string;
       confidence_score: number;
    }
  };
}

export class GuardianAPIClient {
  // Use your backend host IP instead of localhost when deploying to a physical device
  private static BASE_URL = 'http://10.0.2.2:8000/api/v2'; // Android emulator route to local loopback

  public static async transmitTelemetry(payload: TelemetryPayload): Promise<AgentResponse> {
    try {
      const response = await fetch(`${this.BASE_URL}/telemetry`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        throw new Error(`API returned unhealthy response code: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('[API Connection Fail] Failed to route data to backend orchestrator:', error);
      throw error;
    }
  }
}