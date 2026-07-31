"""
🧠 Agent Controller — Điều phối trung tâm.

Đây là "bộ não" của hệ thống. Nhận câu hỏi từ Discord handler,
điều phối qua pipeline: Guardrails → Router → Tool → Validate → Response.

Cách sử dụng:
    controller = AgentController(router, tools, guardrails, model)
    response = await controller.process("Lịch khai giảng khi nào?")
"""

from dataclasses import dataclass
from config.prompts import SEARCH_PROMPT_TEMPLATE, DOCUMENT_PROMPT_TEMPLATE, FALLBACK_MESSAGE, BLOCKED_MESSAGE
from agent.faq import match_faq
from agent.router import ToolType
from utils.logger import setup_logger

logger = setup_logger(__name__)

# Lệnh tìm kiếm tường minh trên mọi kênh (kể cả kênh không chính thức).
TOOL_SEARCH_PREFIX = "/tool_search"


@dataclass
class AgentResponse:
    """Kết quả trả về từ Agent Controller."""

    answer: str  # Câu trả lời
    sources: list[str]  # Danh sách nguồn tài liệu
    confidence: float  # Độ tin cậy (0.0 - 1.0)
    tool_used: str  # Tool nào đã xử lý (search / document / none)
    was_blocked: bool = False  # Có bị guardrails chặn không


class AgentController:
    """
    Điều phối chính: nhận câu hỏi → gọi tool → trả kết quả.

    Pipeline xử lý:
        1. Input Guardrails — kiểm tra câu hỏi có hợp lệ không
        2. Router — phân loại câu hỏi → chọn tool
        3. Tool Execution — gọi tool phù hợp (search / document)
        4. Output Guardrails — kiểm tra câu trả lời
        5. Response — trả kết quả cuối cùng
    """

    def __init__(self, router, tools: dict, input_filter, output_filter, model):
        """
        Args:
            router: QuestionRouter instance — phân loại câu hỏi.
            tools: Dict[str, BaseTool] — mapping tool_name → tool instance.
            input_filter: InputFilter instance — lọc input.
            output_filter: OutputFilter instance — lọc output.
            model: Gemini GenerativeModel instance.
        """
        self.router = router
        self.tools = tools
        self.input_filter = input_filter
        self.output_filter = output_filter
        self.model = model

    async def process(self, question: str, context: dict | None = None) -> AgentResponse:
        """
        Xử lý câu hỏi của học viên qua toàn bộ pipeline.

        Args:
            question: Câu hỏi từ học viên.

        Returns:
            AgentResponse: Kết quả đã qua xử lý và kiểm duyệt.
        """
        logger.info(f"Processing question: {question[:50]}...")
        try:
            # Bước 1: Input Guardrails
            is_safe, reason = self.input_filter.check(question)
            if not is_safe:
                logger.warning(f"Input blocked: {reason}")
                return AgentResponse(
                    answer=BLOCKED_MESSAGE, 
                    sources=[], 
                    confidence=0.0, 
                    tool_used='none', 
                    was_blocked=True
                )
            
            # Bước 1.4: Lệnh /tool_search — tìm tường minh trên MỌI kênh (kể cả
            # kênh không chính thức). Đặt trước FAQ để "/tool_search ping" đi
            # tìm kiếm thật thay vì bị FAQ trả lời "Pong!".
            if question.lower().startswith(TOOL_SEARCH_PREFIX):
                return await self._run_tool_search(question[len(TOOL_SEARCH_PREFIX):].strip())

            # Bước 1.5: FAQ nhanh — chào hỏi/xã giao đơn giản không cần qua
            # Router/Tool/LLM (nhanh hơn, không tốn quota Gemini).
            faq_answer = match_faq(question)
            if faq_answer is not None:
                logger.info("FAQ match — trả lời nhanh không qua pipeline đầy đủ.")
                return AgentResponse(
                    answer=faq_answer,
                    sources=[],
                    confidence=1.0,
                    tool_used='faq',
                    was_blocked=False
                )

            # Bước 2: Router — phân loại câu hỏi
            tool_type = await self.router.classify(question)
            
            # Bước 3: Gọi tool phù hợp
            # Giả sử self.tools map từ ToolType.value hoặc ToolType name,
            # tùy thuộc vào cách initialize, ở đây dùng string mapping.
            # tools dict dùng key uppercase: "SEARCH", "DOCUMENT" (xem main.py)
            tool_name = tool_type.value if hasattr(tool_type, 'value') else str(tool_type)

            # Router có thể không phân loại được câu hỏi ngắn hoặc cách diễn đạt
            # mới. Với bot tra cứu Discord, vẫn thử SEARCH trước khi trả fallback;
            # nếu không có tin phù hợp SearchTool sẽ trả confidence = 0.0.
            if tool_type == ToolType.UNKNOWN:
                logger.info("Router trả về UNKNOWN, thử Discord Search.")
                tool_name = ToolType.SEARCH.value
            tool = self.tools.get(tool_name)
            
            if not tool:
                logger.warning(f"Không tìm thấy tool cho type: {tool_type}")
                return AgentResponse(
                    answer=FALLBACK_MESSAGE, 
                    sources=[], 
                    confidence=0.0, 
                    tool_used='none', 
                    was_blocked=False
                )
                
            result = await tool.execute(question, context=context)
            
            if result.confidence == 0.0:
                logger.warning("Tool trả về confidence 0.0")
                return AgentResponse(
                    answer=FALLBACK_MESSAGE, 
                    sources=[], 
                    confidence=0.0, 
                    tool_used=tool.name, 
                    was_blocked=False
                )
            
            # Bước 4: Tổng hợp câu trả lời với LLM
            answer = await self._generate_answer(question, result, tool_type)
            
            # Bước 5: Output Guardrails
            is_safe_out, filtered = self.output_filter.check(answer)
            
            # Bước 6: Trả kết quả
            return AgentResponse(
                answer=filtered,
                sources=result.sources,
                confidence=result.confidence,
                tool_used=tool.name,
                was_blocked=not is_safe_out
            )
            
        except Exception as e:
            logger.error(f"Lỗi khi process question: {e}")
            return AgentResponse(
                answer=FALLBACK_MESSAGE, 
                sources=[], 
                confidence=0.0, 
                tool_used='none', 
                was_blocked=False
            )

    async def _run_tool_search(self, query: str) -> AgentResponse:
        """
        Xử lý lệnh /tool_search — tìm từ khoá trên MỌI kênh, bỏ qua Router.

        Args:
            query: Nội dung cần tìm (đã bỏ phần prefix "/tool_search").

        Returns:
            AgentResponse: Kết quả tìm được, đã tổng hợp qua LLM.
        """
        tool = self.tools.get('TOOL_SEARCH')
        if not tool:
            logger.warning("Chưa cấu hình tool TOOL_SEARCH.")
            return AgentResponse(
                answer=FALLBACK_MESSAGE,
                sources=[],
                confidence=0.0,
                tool_used='none',
                was_blocked=False
            )

        if not query:
            return AgentResponse(
                answer="Bạn muốn mình tìm gì? Gõ theo dạng: `/tool_search <nội dung cần tìm>` nhé.",
                sources=[],
                confidence=1.0,
                tool_used=tool.name,
                was_blocked=False
            )

        result = await tool.execute(query)
        if result.confidence == 0.0:
            logger.info("/tool_search không tìm thấy kết quả nào.")
            return AgentResponse(
                answer=FALLBACK_MESSAGE,
                sources=[],
                confidence=0.0,
                tool_used=tool.name,
                was_blocked=False
            )

        answer = await self._generate_answer(query, result, ToolType.SEARCH)
        is_safe_out, filtered = self.output_filter.check(answer)
        return AgentResponse(
            answer=filtered,
            sources=result.sources,
            confidence=result.confidence,
            tool_used=tool.name,
            was_blocked=not is_safe_out
        )

    async def _generate_answer(self, question: str, tool_result, tool_type: ToolType) -> str:
        """
        Dùng LLM để tổng hợp câu trả lời từ kết quả tool.

        Args:
            question: Câu hỏi gốc.
            tool_result: Kết quả từ tool (context + sources).
            tool_type: Loại tool đã dùng.

        Returns:
            Câu trả lời đã format.
        """
        try:
            template = DOCUMENT_PROMPT_TEMPLATE if tool_type == ToolType.DOCUMENT else SEARCH_PROMPT_TEMPLATE
            prompt = template.format(question=question, context=tool_result.content)
            response = await self.model.generate_content_async(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Lỗi khi generate answer: {e}")
            return FALLBACK_MESSAGE
