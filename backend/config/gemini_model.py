"""
🧬 Gemini Model Adapter — Wrapper tương thích với google-genai SDK mới.

Cung cấp interface giống GenerativeModel cũ (generate_content_async)
nhưng dùng google-genai SDK hiện đại phía dưới.

Cách sử dụng:
    model = GeminiModel(api_key=GEMINI_API_KEY, model_name="gemini-2.5-flash")
    response = await model.generate_content_async("Câu hỏi của bạn")
    print(response.text)
"""

from google import genai
from utils.logger import setup_logger

logger = setup_logger(__name__)


class GeminiResponse:
    """Wrapper cho response từ Gemini, cung cấp thuộc tính .text."""
    def __init__(self, text: str):
        self.text = text


class GeminiModel:
    """
    Adapter cho google-genai SDK mới.
    Cung cấp interface tương thích: generate_content_async(prompt) → .text
    """

    def __init__(self, api_key: str, model_name: str, system_instruction: str = ""):
        """
        Args:
            api_key: Gemini API key.
            model_name: Tên model (vd: "gemini-2.5-flash").
            system_instruction: System prompt / persona.
        """
        self._client = genai.Client(api_key=api_key)
        self._model_name = model_name
        self._system_instruction = system_instruction

    async def generate_content_async(self, prompt: str) -> GeminiResponse:
        """
        Gọi Gemini API để sinh câu trả lời.

        Args:
            prompt: Câu hỏi / prompt đầu vào.

        Returns:
            GeminiResponse với thuộc tính .text chứa câu trả lời.
        """
        try:
            from google.genai import types

            config = None
            if self._system_instruction:
                config = types.GenerateContentConfig(
                    system_instruction=self._system_instruction,
                )

            response = await self._client.aio.models.generate_content(
                model=self._model_name,
                contents=prompt,
                config=config,
            )
            return GeminiResponse(text=response.text or "")
        except Exception as e:
            logger.error(f"Lỗi khi gọi Gemini API: {e}")
            return GeminiResponse(text="")
