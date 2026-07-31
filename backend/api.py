"""
FastAPI Server — REST API interface cho AgentController.

Chạy server:
    uvicorn api:app --reload --port 8000
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import asyncio
from main import build_rag_pipeline, build_agent

app = FastAPI(title="Chatbot Agent API")

# Enable CORS cho frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Trong production nên giới hạn
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    channel_id: str | None = None
    guild_id: str | None = None

class ChatResponse(BaseModel):
    answer: str
    sources: list[str]
    confidence: float
    tool_used: str
    was_blocked: bool

agent_controller = None

@app.on_event("startup")
async def startup_event():
    """Khởi tạo RAG và Agent khi start server."""
    global agent_controller
    print("Khởi tạo RAG pipeline...")
    # Vì bot=None nên SearchTool sẽ không hoạt động với Discord, nhưng DocumentTool vẫn chạy tốt
    vector_store, embedding_manager = build_rag_pipeline()
    agent_controller = build_agent(None, vector_store, embedding_manager)
    print("Agent Controller đã sẵn sàng API!")

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if not agent_controller:
        raise HTTPException(status_code=500, detail="Agent chưa sẵn sàng")
    
    context = {
        "channel_id": request.channel_id,
        "guild_id": request.guild_id
    }
    
    response = await agent_controller.process(request.message, context)
    
    return ChatResponse(
        answer=response.answer,
        sources=response.sources,
        confidence=response.confidence,
        tool_used=response.tool_used,
        was_blocked=response.was_blocked
    )
