from pathlib import Path
from google import genai
from config.settings import GEMINI_API_KEY, AI_MODEL


def generate_article(topic: str, prompt_path: Path) -> str:
    """Đọc mẫu prompt, điền chủ đề và gọi Gemini tạo nội dung bài viết."""
    if not GEMINI_API_KEY:
        raise ValueError("Thiếu biến môi trường GEMINI_API_KEY.")

    template = prompt_path.read_text(encoding="utf-8")
    final_prompt = template.replace("{topic}", topic)

    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model=AI_MODEL,
        contents=final_prompt,
    )
    if not response.text:
        raise RuntimeError("Gemini trả về nội dung rỗng.")
    return response.text
