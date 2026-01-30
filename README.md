# AI Resume Screener Pipeline

**Ứng dụng trích xuất và sàng lọc CV tự động** – Xử lý PDF scan/ảnh → OCR → che thông tin nhạy cảm → parse bằng LLM → lưu trữ có cấu trúc vào SQLite.

Dự án này xây dựng một pipeline hoàn chỉnh để tự động hóa việc đọc và phân tích CV (resume) từ file PDF, đặc biệt phù hợp với CV tiếng Việt (có dấu, định dạng phức tạp).

## Tính năng chính

- **OCR giữ cấu trúc** (Line detection → OCR từng vùng) sử dụng PaddleOCR + sửa lỗi bằng ProtonX Text Correction
- **Che thông tin nhạy cảm** (tên, email, số điện thoại) bằng Regex trước khi gửi lên cloud/LLM
- **Trích xuất thông tin bằng LLM** → chuyển văn bản thành JSON chuẩn (Kỹ năng, Kinh nghiệm, Học vấn)
- **Lưu trữ dữ liệu** vào SQLite (bảng chính + bảng normalized cho skills/experience/education)
- **Giao diện web đơn giản** bằng Streamlit để upload PDF → xem từng bước → lưu kết quả

## Công nghệ sử dụng

- **OCR & Layout**: PaddleOCR (PaddlePaddle), pdf2image
- **Text Correction (tiếng Việt)**: ProtonX Text Correction model
- **Che thông tin nhạy cảm**: Regex (Python re)
- **LLM Parsing**: OpenAI / Grok API / local model (ví dụ: Qwen, Llama-3-Vietnamese) – dùng prompt engineering
- **Database**: SQLite + SQLAlchemy
- **Web UI**: Streamlit
- **Khác**: OpenCV, transformers, torch
