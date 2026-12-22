import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Cấu hình AI
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
AI_MODEL = "gemini-2.5-flash"

# Đường dẫn dữ liệu
TOPICS_FILE = BASE_DIR / "data" / "topics.txt"
PROMPT_FILE = BASE_DIR / "prompts" / "article_prompt.txt"
OUTPUT_DIR = BASE_DIR / "output"

# Cấu hình thông báo Telegram
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
