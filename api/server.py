"""
🌐 Web API — Cầu nối giữa discord-buddy-ui (frontend) và AgentController.

Đây là entry point thứ 2 của hệ thống (song song với main.py chạy Discord bot).
API này CHỈ ĐỌC kho tri thức: tin nhắn được nạp vào kho bởi bot Discord
(bot/client.py), còn ở đây chỉ truy xuất lại bằng semantic search.

Cần trỏ cùng MESSAGE_DB_PATH + MESSAGE_COLLECTION_NAME với bot để đọc chung kho.

Cách chạy:
    uvicorn api.server:app --reload --port 8000
"""

from contextlib import asynccontextmanager
from dataclasses import asdict

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent.controller import AgentController
from agent.router import QuestionRouter
from config.gemini_model import GeminiModel
from config.prompts import BOT_PERSONA
from config.settings import GEMINI_API_KEY, GEMINI_MODEL
from guardrails.input_filter import InputFilter
from guardrails.output_filter import OutputFilter
from rag.message_indexer import MessageIndexer
from tools.keyword_search_tool import KeywordSearchTool
from tools.message_search_tool import MessageSearchTool
from utils.logger import setup_logger

logger = setup_logger(__name__)


def build_web_agent() -> AgentController:
    """Lắp AgentController cho web API — truy xuất kho tin nhắn do bot Discord nạp."""
    if not GEMINI_API_KEY:
        raise RuntimeError(
            "Thiếu GEMINI_API_KEY. Tạo file .env từ .env.example và điền key trước khi chạy api/server.py."
        )

    model = GeminiModel(api_key=GEMINI_API_KEY, model_name=GEMINI_MODEL, system_instruction=BOT_PERSONA)
    indexer = MessageIndexer()

    # SEARCH và DOCUMENT trỏ cùng một tool: người dùng không cần nói rõ thông
    # tin nằm ở kênh thông báo hay tài liệu, semantic search nhìn thấy cả hai.
    message_search = MessageSearchTool(indexer)
    tools = {
        "SEARCH": message_search,
        "DOCUMENT": message_search,
        "TOOL_SEARCH": KeywordSearchTool(indexer),
    }

    return AgentController(
        router=QuestionRouter(model=model),
        tools=tools,
        input_filter=InputFilter(),
        output_filter=OutputFilter(),
        model=model,
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Đang khởi tạo Web Agent...")
    app.state.agent = build_web_agent()
    logger.info("✅ Web Agent sẵn sàng!")
    yield


app = FastAPI(title="Chatbot Agent Kute — Web API", lifespan=lifespan)

# Dev-only: cho phép mọi origin để Vite dev server gọi thẳng nếu không đi qua proxy.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    sources: list[str]
    confidence: float
    tool_used: str
    was_blocked: bool


@app.get("/api/health")
async def health():
    return {"status": "ok"}


@app.post("/api/ask", response_model=AskResponse)
async def ask(req: AskRequest):
    question = req.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="question không được để trống")

    response = await app.state.agent.process(question)
    return AskResponse(**asdict(response))
