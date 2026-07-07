from typing import TypedDict, Dict, Any, List
from langgraph.graph import StateGraph, END

# Define Agent State Schema
class AgentState(TypedDict):
    telemetry: Dict[str, Any]
    agent_outputs: Dict[str, Any]
    fused_results: Dict[str, Any]
    reasoning_verdict: Dict[str, Any]
    dispatch_status: Dict[str, Any]

# Node 1: Dynamic Sensor Evaluation Nodes
def evaluate_audio_node(state: AgentState) -> Dict[str, Any]:
    from app.agents.audio_agent import AudioAgent
    agent = AudioAgent()
    res = agent.analyze(state["telemetry"].get("audio_base64"))
    outputs = state.get("agent_outputs", {})
    outputs["audio"] = res
    return {"agent_outputs": outputs}

def evaluate_vision_node(state: AgentState) -> Dict[str, Any]:
    from app.agents.vision_agent import VisionAgent
    agent = VisionAgent()
    res = agent.analyze(state["telemetry"].get("camera_frame_base64"))
    outputs = state.get("agent_outputs", {})
    outputs["vision"] = res
    return {"agent_outputs": outputs}

def evaluate_motion_node(state: AgentState) -> Dict[str, Any]:
    from app.agents.motion_agent import MotionAgent
    agent = MotionAgent()
    res = agent.analyze(
        state["telemetry"].get("accelerometer"),
        state["telemetry"].get("gyroscope")
    )
    outputs = state.get("agent_outputs", {})
    outputs["motion"] = res
    return {"agent_outputs": outputs}

def evaluate_gps_node(state: AgentState) -> Dict[str, Any]:
    from app.agents.gps_agent import GPSAgent
    agent = GPSAgent()
    res = agent.analyze(state["telemetry"].get("gps"))
    outputs = state.get("agent_outputs", {})
    outputs["gps"] = res
    return {"agent_outputs": outputs}

def evaluate_online_node(state: AgentState) -> Dict[str, Any]:
    from app.agents.online_agent import OnlineSafetyAgent
    agent = OnlineSafetyAgent()
    res = agent.analyze(state["telemetry"].get("digital_messages"))
    outputs = state.get("agent_outputs", {})
    outputs["online"] = res
    return {"agent_outputs": outputs}

# Node 2: Threat Fusion Engine Node
def threat_fusion_node(state: AgentState) -> Dict[str, Any]:
    from app.engine.fusion_engine import ThreatFusionEngine
    fused_scores = ThreatFusionEngine.fuse(state["agent_outputs"])
    return {"fused_results": fused_scores}

# Node 3: LLM Decision Evaluation Node
def evaluate_reasoning_node(state: AgentState) -> Dict[str, Any]:
    from app.engine.reasoning_agent import GeminiReasoningAgent
    agent = GeminiReasoningAgent()
    verdict = agent.evaluate(state["telemetry"], state["fused_results"])
    return {"reasoning_verdict": verdict}

# Node 4: Action Dispatcher Node
def execute_emergency_node(state: AgentState) -> Dict[str, Any]:
    from app.engine.emergency_engine import EmergencyEngine
    dispatch_results = EmergencyEngine.dispatch(
        state["reasoning_verdict"],
        state["telemetry"]
    )
    return {"dispatch_status": dispatch_results}

# Build the Graph Workflows
def create_guardian_graph():
    builder = StateGraph(AgentState)

    # 1. Register Nodes
    builder.add_node("evaluate_audio", evaluate_audio_node)
    builder.add_node("evaluate_vision", evaluate_vision_node)
    builder.add_node("evaluate_motion", evaluate_motion_node)
    builder.add_node("evaluate_gps", evaluate_gps_node)
    builder.add_node("evaluate_online", evaluate_online_node)
    builder.add_node("threat_fusion", threat_fusion_node)
    builder.add_node("evaluate_reasoning", evaluate_reasoning_node)
    builder.add_node("execute_emergency", execute_emergency_node)

    # 2. Configure Execution Flow Transitions
    # Run the initial sensor evaluation nodes in parallel
    builder.set_entry_point("evaluate_audio")
    builder.add_edge("evaluate_audio", "evaluate_vision")
    builder.add_edge("evaluate_vision", "evaluate_motion")
    builder.add_edge("evaluate_motion", "evaluate_gps")
    builder.add_edge("evaluate_gps", "evaluate_online")
    
    # Send all outputs to the Fusion Node
    builder.add_edge("evaluate_online", "threat_fusion")
    builder.add_edge("threat_fusion", "evaluate_reasoning")
    builder.add_edge("evaluate_reasoning", "execute_emergency")
    builder.add_edge("execute_emergency", END)

    return builder.compile()

guardian_workflow = create_guardian_graph()