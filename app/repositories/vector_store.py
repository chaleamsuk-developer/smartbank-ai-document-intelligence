
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from app.core.config import settings


_store = None


def get_store():
    global _store

    # ตรวจสอบ Google Gemini API Key
    if not settings.google_api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY is missing. Configure .env first."
        )

    # สร้าง ChromaDB เพียงครั้งเดียว
    if _store is None:
        embeddings = GoogleGenerativeAIEmbeddings(
            model=settings.embedding_model,
            google_api_key=settings.google_api_key,
        )

        _store = Chroma(
            collection_name=settings.collection_name,
            embedding_function=embeddings,
            persist_directory=settings.chroma_dir,
        )

    return _store


def add_chunks(chunks):
    """
    สร้าง Embeddings จากเอกสารและบันทึกลง ChromaDB
    """
    return get_store().add_documents(chunks)


def search_chunks(question: str, top_k: int):
    """
    แปลงคำถามเป็น Embedding และค้นหาเอกสารที่เกี่ยวข้อง
    """
    return get_store().similarity_search_with_score(
        question,
        k=top_k,
    )


def list_documents():
    """
    ดึงรายการเอกสารที่ถูกจัดเก็บใน ChromaDB
    โดยไม่แสดงเอกสารซ้ำ
    """
    raw = get_store().get(include=["metadatas"])

    found = {}

    for meta in raw.get("metadatas") or []:
        if meta and meta.get("document_id"):
            document_id = meta["document_id"]

            found[document_id] = {
                "document_id": document_id,
                "filename": meta.get("filename", "unknown"),
            }

    return list(found.values())


def delete_document(document_id: str):
    """
    ลบ Chunks ทั้งหมดของเอกสารที่ระบุ
    """
    get_store().delete(
        where={"document_id": document_id}
    )
