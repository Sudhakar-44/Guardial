import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas.payload import TelemetryPayload
from app.orchestrator.graph import guardian_workflow
from app.config import settings

app = FastAPI(
    title="Guardian AI Orchestrator Backend",
    description="Multi-Agent Threat Evaluation Engine driven by LangGraph and Gemini",
    version="2.0.0"
)

# Enable CORS for React Native testing connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/v2/telemetry")
async def receive_telemetry(payload: TelemetryPayload):
    try:
        # Construct state for the LangGraph executor
        initial_state = {
            "telemetry": payload.model_dump(),
            "agent_outputs": {},
            "fused_results": {},
            "reasoning_verdict": {},
            "dispatch_status": {}
        }

        # Execute orchestrator pipeline
        graph_output = guardian_workflow.invoke(initial_state)

        return {
            "session_id": payload.session_id,
            "status": "PROCESSED",
            "threat_fusion": graph_output["fused_results"],
            "reasoning": graph_output["reasoning_verdict"],
            "actions": graph_output["dispatch_status"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Engine Execution Fail: {str(e)}")

@app.get("/health")
def health_check():
    return {"status": "ONLINE", "version": "2.0.0"}

if __name__ == "__main__":
    # Added "app." prefix to the import string
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=True)