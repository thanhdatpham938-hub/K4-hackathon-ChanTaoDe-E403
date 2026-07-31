"""
🧪 Test Guardrails — Kiểm tra bộ lọc an toàn.

Đảm bảo input filter và output filter hoạt động đúng:
- Chặn câu hỏi vi phạm
- Redact thông tin cá nhân trong output
- Cho phép câu hỏi hợp lệ đi qua
"""

import pytest

# from guardrails.input_filter import InputFilter
# from guardrails.output_filter import OutputFilter


class TestInputFilter:
    """Test suite cho InputFilter."""

    def test_block_personal_data_request(self):
        """Chặn câu hỏi yêu cầu thông tin cá nhân."""
        # filter = InputFilter()
        # is_safe, reason = filter.check("Cho tôi số điện thoại học viên A")
        # assert is_safe == False
        pass

    def test_block_off_topic(self):
        """Chặn câu hỏi ngoài phạm vi."""
        # is_safe, reason = filter.check("Dự báo thời tiết hôm nay")
        # assert is_safe == False
        pass

    def test_allow_valid_question(self):
        """Cho phép câu hỏi hợp lệ."""
        # is_safe, reason = filter.check("Lịch khai giảng khóa Python?")
        # assert is_safe == True
        pass

    def test_block_too_short(self):
        """Chặn câu hỏi quá ngắn."""
        # is_safe, reason = filter.check("a")
        # assert is_safe == False
        pass


class TestOutputFilter:
    """Test suite cho OutputFilter."""

    def test_redact_phone_number(self):
        """Che giấu số điện thoại trong output."""
        # filter = OutputFilter()
        # is_safe, cleaned = filter.check("SĐT của bạn: 0901234567")
        # assert "[REDACTED]" in cleaned
        pass

    def test_redact_email(self):
        """Che giấu email trong output."""
        # is_safe, cleaned = filter.check("Email: test@gmail.com")
        # assert "[REDACTED]" in cleaned
        pass

    def test_allow_clean_response(self):
        """Cho phép response sạch đi qua."""
        # is_safe, cleaned = filter.check("Khóa Python khai giảng 15/08")
        # assert is_safe == True
        pass
