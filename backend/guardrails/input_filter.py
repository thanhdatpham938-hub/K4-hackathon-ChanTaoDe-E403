import logging
from typing import Tuple
from guardrails.rules import BLOCKED_TOPICS, MAX_QUESTION_LENGTH, MIN_QUESTION_LENGTH

logger = logging.getLogger(__name__)

class InputFilter:
    """Filter for incoming user questions."""
    
    @classmethod
    def check(cls, question: str) -> Tuple[bool, str]:
        """
        Check if the input question passes all guardrails.
        
        Args:
            question: The user's input question.
            
        Returns:
            Tuple[bool, str]: (is_passed, reason_if_failed)
        """
        try:
            if not isinstance(question, str):
                return False, "Câu hỏi không hợp lệ."
            
            q_len = len(question.strip())
            if q_len < MIN_QUESTION_LENGTH:
                return False, f"Câu hỏi quá ngắn (tối thiểu {MIN_QUESTION_LENGTH} ký tự)."
            if q_len > MAX_QUESTION_LENGTH:
                return False, f"Câu hỏi quá dài (tối đa {MAX_QUESTION_LENGTH} ký tự)."
                
            q_lower = question.lower()
            for topic in BLOCKED_TOPICS:
                if topic.lower() in q_lower:
                    logger.warning(f"Blocked topic detected: {topic}")
                    return False, "Xin lỗi, tôi không thể thảo luận về chủ đề này."
                    
            personal_keywords = ['số điện thoại', 'email', 'địa chỉ', 'cmnd', 'cccd', 'thông tin cá nhân', 'mật khẩu', 'password']
            for kw in personal_keywords:
                if kw in q_lower:
                    logger.warning(f"Personal data request detected: {kw}")
                    return False, "Xin lỗi, tôi không thể yêu cầu hoặc chia sẻ thông tin cá nhân."
                    
            return True, ""
        except Exception as e:
            logger.error(f"Error in InputFilter.check: {e}")
            return False, "Lỗi hệ thống khi kiểm tra câu hỏi."
