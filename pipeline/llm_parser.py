# pipeline/llm_parser.py
import json

def parse_cv_to_json(text: str, llm_call_fn) -> dict:
    prompt = f"""Bạn là chuyên gia phân tích CV tiếng Việt & tiếng Anh. Trích xuất chính xác, giữ nguyên ý nghĩa:

{{
  "skills": ["danh sách kỹ năng ngắn gọn"],
  "experience": [
    {{
      "position": "chức vụ",
      "company": "công ty",
      "start_date": "YYYY-MM hoặc chuỗi",
      "end_date": "YYYY-MM hoặc 'present'",
      "responsibilities": ["danh sách bullet gốc hoặc tóm tắt"]
    }}
  ],
  "education": [
    {{
      "school": "trường",
      "major": "chuyên ngành",
      "start_date": "YYYY-MM",
      "end_date": "YYYY-MM",
      "gpa": "số hoặc chuỗi"
    }}
  ]
}}

Chỉ trả về JSON hợp lệ, không giải thích thêm.

CV text:
{text}
"""
    response = llm_call_fn(prompt)  # ví dụ: openai.ChatCompletion hoặc Grok API
    try:
        return json.loads(response)
    except:
        return {"error": "Parse failed", "raw": response}