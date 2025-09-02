from fastapi import FastAPI, WebSocket, APIRouter, Request
from pydantic import BaseModel
from typing import Any, Dict
import orjson

from .communication.jsonrpc_server import JSONRPCServer
from .agents.lead_triage_agent import LeadTriageAgent
from .agents.engagement_agent import EngagementAgent
from .agents.campaign_optimization_agent import CampaignOptimizationAgent
from .memory.short_term_memory import ShortTermMemory
from .memory.long_term_memory import LongTermMemory
from .memory.episodic_memory import EpisodicMemory
from .memory.semantic_memory import SemanticMemory

app = FastAPI(title="Marketing Multi-Agent System", version="0.1.0")
router = APIRouter()

# Initialize agents and shared components
stm = ShortTermMemory()
ltm = LongTermMemory()
epi = EpisodicMemory()
sem = SemanticMemory()

lead_agent = LeadTriageAgent(stm, ltm, epi, sem)
engage_agent = EngagementAgent(stm, ltm, epi, sem)
opt_agent = CampaignOptimizationAgent(stm, ltm, epi, sem)

rpc = JSONRPCServer()
rpc.register_method("lead.classify", lead_agent.classify)
rpc.register_method("engage.sequence", engage_agent.build_sequence)
rpc.register_method("engage.outreach", engage_agent.execute_outreach)
rpc.register_method("campaign.optimize", opt_agent.optimize)
rpc.register_method("handoff", lambda payload: engage_agent.handoff_to_opt(payload))

class RPCRequest(BaseModel):
    jsonrpc: str = "2.0"
    method: str
    params: Dict[str, Any] = {}
    id: Any = 1

@router.post("/rpc")
async def rpc_handler(req: Request):
    body = await req.body()
    try:
        payload = orjson.loads(body)
    except Exception:
        return {"jsonrpc":"2.0","error":{"code":-32700,"message":"Parse error"},"id":None}
    response = await rpc.handle(payload)
    return response

@router.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    await ws.send_text(orjson.dumps({"status":"connected"}).decode())
    try:
        while True:
            data = await ws.receive_text()
            try:
                payload = orjson.loads(data)
            except Exception:
                await ws.send_text(orjson.dumps({"jsonrpc":"2.0","error":{"code":-32700,"message":"Parse error"},"id":None}).decode())
                continue
            resp = await rpc.handle(payload)
            await ws.send_text(orjson.dumps(resp).decode())
    except Exception:
        await ws.close()

app.include_router(router)
