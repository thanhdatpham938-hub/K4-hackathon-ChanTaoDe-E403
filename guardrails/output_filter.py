import logging
import re
from typing import Tuple
from guardrails.rules import PERSONAL_DATA_PATTERNS

logger = logging.getLogger(__name__)

class OutputFilter:
    """Filter for outgoing bot responses."""
    
    @classmethod
    def check(cls, response: str) -> Tuple[bool, str]:
        """
        Check and filter the bot response.
        
        Args:
            response: The original bot response.
            
        Returns:
            Tuple[bool, str]: (is_passed, filtered_response)
        """
        try:
            if not isinstance(response, str):
                return False, ""
                
            filtered_response = cls._redact_personal_data(response)
            return True, filtered_response
        except Exception as e:
            logger.error(f"Error in OutputFilter.check: {e}")
            return False, "Lỗi hệ thống khi kiểm tra câu trả lời."
            
    @classmethod
    def _redact_personal_data(cls, text: str) -> str:
        """
        Redact personal data from the text using regex patterns.
        """
        redacted_text = text
        try:
            # PERSONAL_DATA_PATTERNS là list[re.Pattern]
            for pattern in PERSONAL_DATA_PATTERNS:
                redacted_text = pattern.sub('[REDACTED]', redacted_text)
        except Exception as e:
            logger.error(f"Error redacting personal data: {e}")
        return redacted_text
