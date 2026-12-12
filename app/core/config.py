
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Google Gemini API
    google_api_key: str = ""

    # AI Models
    chat_model: str = "gemini-3.5-flash-lite"
    embedding_model: str = "gemini-embedding-001"

    # ChromaDB
    chroma_dir: str = "./data/chroma_gemini"
    collection_name: str = "smartbank_documents"

    # Document Chunking
    chunk_size: int = 900
    chunk_overlap: int = 150

    # OCR Configuration
    ocr_enabled: bool = True
    ocr_language: str = "eng"

    # Upload Configuration
    max_upload_mb: int = 15

    # Environment Configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()


# สร้างโฟลเดอร์ที่จำเป็นสำหรับระบบ
Path("data/uploads").mkdir(parents=True, exist_ok=True)
Path(settings.chroma_dir).mkdir(parents=True, exist_ok=True)
