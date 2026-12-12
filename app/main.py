
from fastapi import FastAPI

from app.api.documents import router as documents_router
from app.api.chat import router as chat_router
from app.core.logging_config import setup_logging
from app.middleware.request_logging import RequestLoggingMiddleware


# Initialize JSON Structured Logging
setup_logging()

app = FastAPI(
    title="SmartBank AI Document Intelligence",
    description="Backend-only portfolio: PDF/OCR processing, information extraction and RAG.",
    version="1.0.0",
)

# Register Request Logging Middleware
app.add_middleware(RequestLoggingMiddleware)

# Register API Routers
app.include_router(documents_router, prefix="/api/v1")
app.include_router(chat_router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "ok",
        "service": "smartbank-ai-document-intelligence",
    }
